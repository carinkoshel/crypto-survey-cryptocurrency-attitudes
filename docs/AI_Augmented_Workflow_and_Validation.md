# AI-augmented workflow and validation

**Purpose** How AI assistance was used, what kept the output reliable, and which results were reproduced independently of the original paper's Excel workbook.

## 1. Roles

| Area | Analyst | AI assistance |
|---|---|---|
| Problem framing, scope (rebuild as a reproducible pipeline, keep original hypotheses, then extend) | Set and approved; redirected the framing twice (recruiter-facing README separated from internal notes; business/marketing framing over academic framing); scoped the statistical methods to match the original paper's level rather than going further | Proposed the approach |
| Reading the raw 1KA export, missing-value codes | Approved the -2/-3 interpretation | Inspected the workbook, proposed the coding |
| Code (Python/pandas/scipy) | Reviewed | Drafted; treated as unverified until checked against the original paper's published figures |
| Statistical methodology (t-test, chi-square, correlation) | Approved | Computed, flagged the chi-square discrepancy in the original workbook for review |
| Documentation | Set the standard (impersonal, one terminology file, stated N everywhere, business vs. technical docs kept separate) | Drafted to that standard |
| Pre-delivery QA pass (section 5) | Reviewed and approved the fixes made | Ran a dataviz-caveat checklist and a pre-delivery QA pass against the methodology docs |

## 2. Principles
A generated result counts only once reproduced independently; every published number has a script behind it; a failed check is logged with its cause, not silently fixed; anything unverified is marked Pending or, if out of this phase's scope, moved to the proposed-extension note (section 6).

## 3. Cross-validation matrix (reproduced figure vs. the original paper / workbook)

| Result | Original paper / workbook | This pipeline | Outcome |
|---|---|---|---|
| Combined respondent count | 1,360 (1,362 minus 2 excluded) | 653 (dotaznik1) + 707 (dotaznik2) = 1,360 | Exact match |
| Gender split | 850 men / 510 women | 850 / 510 | Exact match |
| Education levels | 95 / 25 / 685 / 31 / 524 | 95 / 25 / 685 / 31 / 524 | Exact match |
| Age bands | 694 (≤23) / 579 (24–42) / 87 (43+) | 694 / 579 / 87 | Exact match |
| Q10 info sources, Gen Y, valid N | 545 | 545 | Exact match |
| Q10 source counts (11 sources) | 242, 160, 69, 107, 338, 285, 164, 215, 251, 119, 197 | identical | Exact match |
| H1 sample size | Y=249, Z=305 | Y=249, Z=305 | Exact match |
| H1 means (4 statements) | 3.03, 3.17, 2.81, 3.11 (Y) | 2.99, 3.10, 2.75, 3.14 (Y) | Close, not exact; see section 6 of `README_Findings.md` |
| H1 conclusion | Not significant on any statement, H1 not supported | Same, on this pipeline's own t-tests | Same conclusion |
| H2 (social environment vs. media) | χ²≈0.0036 (on % shares), p=0.952, H2 not supported | χ²=2.06, p=0.15 against the 6:5 option baseline; paired t-test per respondent p=0.06 | Calculation corrected, **same conclusion; see section 4** |
| H3 (Gen Y vs Z asset interest) | n/a (not in original paper) | χ²=13.72, p=0.00021 | New finding, correctly computed from the start |
| H4 (experience vs. belief correlation) | n/a | ρ=−0.45, p<0.00001 | New finding, correctly computed from the start |

## 4. Defect found: H2's chi-square test

The workbook sheet `1 hypoteza` runs `CHISQ.TEST`-equivalent arithmetic on rounded percentage shares instead of the 1,138/1,009 response counts. A statistic computed that way is necessarily tiny (0.0036) and ignores the sample size. The first correction in this project replaced the shares with counts but kept the 50/50 baseline, which gave χ²=7.75 and appeared to reverse the conclusion. That correction was itself wrong: the question offered 6 social and 5 media options, so an even spread of answers already gives the social side 54.5%. Against that baseline the observed 53.0% is not significantly different (χ²=2.06, p=0.15), and a paired comparison per respondent agrees (p=0.06). **H2 is not supported, as originally published.** Lesson: a second method that shares the same wrong baseline confirms the error instead of finding it (the earlier Fisher's exact check used the same 50/50 split).

## 5. Pre-delivery QA pass

A pre-delivery QA pass (methodology, calculation spot-checks, presentation) was run against this project's docs.

**Findings:**
1. **Self-selection / non-response bias (gap, now documented).** Both questionnaires are self-selected online respondents, not a random population sample; this wasn't stated as a limitation anywhere in the project. **Fixed**: added to `README_Findings.md` section 1 ("Who isn't in this data") and tempered in `README.md`'s Method section.
2. **Calculation spot-checks (verified, no error).** H2's arithmetic (1,138/1,009) reproduces, although its baseline was later found to be wrong (section 4); H3's 45.6%/29.2% reproduce from 108/237 and 71/243. No discrepancy found.
3. **Causal framing not supported by the test, fixed.** `README.md`'s experience/belief finding had at one point described experience as "driving" the belief that crypto pays off, based solely on a correlation (H4). A correlation between two things measured once, on the same respondents, at the same time, doesn't establish which (if either) causes the other. **Fixed**: reworded to "go together," with a correlation-not-causation note in `README_Findings.md`.
4. **Dataviz checklist on `Dashboard_Demo.html`**: all charts are simple horizontal bar charts, no maps, dual axes, pies or 3D effects. Bar widths checked arithmetically against their labelled values; each chart is a consistent linear scale starting at zero. The two charts that invert the 1–5 scale (`5 − mean`, so a longer bar reads as "more important") now state that transform in their captions, matching the raw numbers in `README_Findings.md`.
5. **Raw-data quality checks (gap found, quantified, not silently fixed).** A separate pass was run directly against the raw 1KA export (dotaznik1/dotaznik2), independently of the hypothesis-level checks above: completeness, exact-duplicate respondents, range/logic validity, response straightlining, and cross-questionnaire coding consistency. Clean: 0 duplicate rows in either sheet; demographic coding (sex, education, region, city size, children, income) is identical across both questionnaires; no out-of-range values in the source/risk/benefit flags; missing-code rates on skip-logic fields (6–10%) match what the existing pipeline already filters for. One assumption corrected during the check itself: the 7 risk-attitude items first looked out-of-range against a 1–5 assumption; the real scale is 1–9, confirmed against the value distribution, not a data defect. Two real findings:
   - **`generation()` (`01_Clean_and_Analyze.py`, `02_Extended_Analysis.py`) has no birth-year plausibility guard.** Any `birth_year ≥ 1996` is classified "Z" regardless of whether it is realistic. 7 respondents across both questionnaires have `birth_year = 2010` (age 9 at survey time) and are silently included as Generation Z in every Y-vs-Z comparison. This flaw is already present in the original paper's own published N (305 for H1, matched above); kept as-is in the headline reproduction for that reason, with a separate `generation_strict()` / robustness check added (not a silent fix) to quantify the effect: H1's four statement means shift by ≤0.012 (n_z 305→302); H3's Gen-Z crypto-asset interest shifts from 29.2% to 28.9% (n 243→242). No conclusion changes in either case. Separately, 5 respondents have `birth_year` of 1920/1921, implausible, but already correctly excluded from Y/Z as "Other"; the repeated exact value of 1920 across both questionnaires looks like a birth-year dropdown's minimum-selectable default rather than a real answer.
   - **2.6% (dotaznik1) and 2.7% (dotaznik2) of respondents gave an identical answer to all 7 risk-attitude items** (straightlining). Too small a share to bias any result, but worth disclosing as the kind of check a low-engagement response pattern should get.
   - Incidentally found while re-running `02_Extended_Analysis.py` for this check: the file crashed with `NameError: name 'sys' is not defined` on every standalone run (the `h3fix` branch uses `sys.argv` without importing `sys`); it still wrote its results first, but exited with a traceback. Fixed (`import json, sys`).

## 6. Proposed advanced extension (not implemented in this phase)

`README_Findings.md` section 7 lists what a further phase could add: effect sizes and confidence intervals, a second independent test per hypothesis plus a multiple-comparisons correction, a properly paired analysis of the repeated-measures risk-framing question, and a customer-segmentation model with a stability check. Prototype code for some of these exists (`03_Segmentation.py`: k-means clustering on risk attitude, experience and income; `04_Cross_Validation.py`: a second test per hypothesis; `05_Segmentation_Crossval.py`: a stability check for the clustering) as a proof of concept, but none of it is relied on in `README.md`, `README_Findings.md`'s core sections, or the dashboard. It's kept in the repository to show the direction a next phase could take, not presented as completed, validated work.

## 7. Pending
- The exact filter the original paper used to reach N=249/305 for H1 (this pipeline requires all 4 statements answered; same N, means within 0.02–0.07). Not fully reconciled; flagged rather than silently matched.
- Remaining unused survey blocks (morality/crime concern, environmental attitudes, FIAT-replacement willingness, 18-item crypto-feature ranking, wallet/banking usage, trust in (de)centralized systems, decentralized-information attitudes, state-intervention attitudes) are not yet analysed; deliberately out of scope for this phase.
- The general-vs-crypto risk-framing descriptive result (`README_Findings.md` §3) is reported as a plain comparison of means, not a formal hypothesis test, because doing that test properly needs the repeated-measures care described in section 6.

## 8. Limits of the method
AI-drafted code is a draft, not a result; every number here was checked against the original paper's own published figures before being trusted. The project's scope was also deliberately kept narrow: the statistical methods used (t-test, chi-square, correlation) match what the original university paper itself used, rather than reaching for more advanced techniques that would be harder to explain and defend at a junior level. Section 6 names what a more advanced pass would add, without claiming that work as done.
