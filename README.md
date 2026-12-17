# Who Should a Crypto Platform Actually Target? A Market Research Study

**Consumer research on cryptocurrency adoption, reframed from a university survey into a go-to-market analysis: who to target, which channels to use, and what messaging to lead with.**

## The business question
A crypto exchange, fintech app, or investment platform deciding where to spend its marketing budget needs answers to three questions: which audience is actually worth targeting, where does that audience get its information, and which benefits or objections should the messaging lead with? This project answers all three from a 1,360-person consumer survey, cleaning and re-analyzing the original data in Python — including a data-quality check that caught and corrected an error in how the original study's own test was run.

**On the source data:** the underlying survey is a 2019 university seminar paper co-authored by this project's author and Aleksandra Aleinikova (VŠE). This project revisits that research independently years later — rebuilding the analysis from raw data in Python, auditing the original study's own statistical tests (see finding 1), and extending it into previously unanalyzed survey sections — rather than presenting the original results as-is.

## What the data says

**1. A data-quality catch: the original study's own test had a calculation error — and the real result is the opposite of what was published.**
Re-analyzing the original study's test of "social environment vs. media" as an information source found that it had been run on rounded percentage shares (53% vs. 50%) instead of the underlying response counts (1,138 vs. 1,009) — a mistake that makes the test statistic artificially tiny and unable to detect anything. Run correctly on the actual counts, the result flips from "not significant" to "significant" (χ²=7.75, p=0.003). The gap itself is modest (53% vs. 47% of responses), so the finding is real but shouldn't be oversold as a dramatic shift in behavior — but it's a clear example of why checking a prior analysis's methodology matters before trusting its conclusion.

**2. Generation Y is a meaningfully better target than Generation Z for crypto-asset interest.**
45.6% of Generation Y respondents would consider cryptocurrency an investment asset, against 29.2% of Generation Z (χ²=13.7, p<0.001) — a clear, actionable gap in the data, not a borderline one.

**3. Bitcoin already competes with mainstream investments.**
33.7% of respondents would consider Bitcoin an investment asset — ahead of gold (26.3%), bank investment funds (20.5%) and bonds (17.3%), and only just behind stocks (42.6%). Crypto platforms aren't fighting for a niche audience; they're already in the same consideration set as traditional investment products.

**4. Crypto experience and the belief that "it pays off" move together.**
Respondents who report more experience with cryptocurrency are also more likely to agree that investing in it pays off (Spearman's ρ=−0.45, p<0.001 — on this survey's 1=strongly agree scale, a negative correlation means agreement rises with experience). This is an association, not proof that one causes the other — it could easily run the other way, with belief driving people to gain experience. Either way, it suggests repeat/experienced users are worth designing retention and referral programs around, alongside new-user acquisition.

**5. Anonymity and inflation protection rate highest among valued benefits — but the field is close.**
Asked what they value most about crypto, respondents rated anonymity (2.86) and protection against hyperinflation (2.84) highest, just ahead of censorship resistance (2.81) and fast price growth (2.80), with fast/cheap transactions close behind (2.73). This is a descriptive ranking, not a statistically tested one — the top four items are separated by only 0.06 on the scale. Read it as "practical, non-speed benefits resonate at least as much as speed or price claims," not as a precise order of priority.

**6. Exchange-rate volatility and regulation rate highest among perceived risks — again, a close field.**
The top-rated perceived risks are exchange-rate instability (2.59) and regulatory threat (2.45), ahead of poor wallet security (2.39) and hack-driven drops (2.37). As with finding 5, this ranking wasn't hypothesis-tested and the gaps between the top few items are modest — useful for broad FAQ prioritization, not as a precise ordering of concerns.

## Recommended actions

| # | Recommended action | Evidence | Target metric | Priority |
|---|---|---|---|---|
| 1 | Prioritize Generation Y (25–42) in acquisition targeting over Generation Z | 45.6% of Gen Y vs. 29.2% of Gen Z would consider crypto as an investment asset (p<0.001) | Share of new users from Gen Y age band | High |
| 2 | Position crypto as a mainstream portfolio option alongside stocks and gold, not a speculative niche | Bitcoin preferred by 33.7% of respondents — close behind stocks (42.6%), ahead of gold and bonds | Share of ad copy framing crypto next to traditional assets | Medium |
| 3 | Build onboarding content for newcomers and retention/referral programs for experienced users | Belief that "crypto pays off" rises with self-reported experience (ρ=−0.45, p<0.001) — an association, not proven causation | New-user activation rate; referral rate among experienced users | Medium |
| 4 | Fund referral/community programs alongside paid media, not as a replacement for it | Word-of-mouth statistically outweighs media as an influence (p=0.003, once computed correctly — see finding 1), but the margin is small (53% vs. 47%) | Referral-program budget share; cost per acquisition by channel | Low-medium |
| 5 | Weight marketing copy toward anonymity and inflation protection alongside speed/price claims | Respondents rated anonymity (2.86) and hyperinflation protection (2.84) highest among benefits, narrowly ahead of fast price growth (2.80) — a descriptive ranking, not statistically tested; top 4 items span only 0.06 | Click-through rate by messaging variant (A/B test) | Low-medium |
| 6 | Cover exchange-rate volatility and regulatory risk early in FAQ/objection-handling content, alongside hacking concerns | Exchange-rate instability (2.59) and regulatory threat (2.45) rate highest among perceived risks, ahead of wallet security (2.39) — a descriptive ranking, not statistically tested | FAQ engagement; drop-off rate at the objection-handling step | Low-medium |

## Method
Two linked questionnaires (1,360 respondents, 1KA platform) cleaned and merged in Python (pandas). The original study's published figures and its two hypothesis tests were reproduced from raw data as a validation step — one of the two had a calculation error that reversed its conclusion (finding 1). A further hypothesis and two descriptive extensions were drawn from survey sections the original study collected but never analyzed, using the same test types as the original study (chi-square, correlation). One caveat on reading the percentages as population figures: respondents opted into an online survey rather than being randomly sampled, so treat the levels (45.6%, 33.7%, etc.) as directional, not as a precise read on the general population — the *comparisons* between groups (Gen Y vs. Z, by experience) are the more robust part of the findings.

## Tools & skills demonstrated
Python (pandas, scipy.stats), hypothesis testing (t-test, chi-square, Spearman correlation), survey data cleaning and validation, catching and correcting a methodological error in prior analysis, reproducible analysis scripts, translating statistical results into business recommendations.

## Status
Findings 1 and 2 reproduced and corrected against the original study's own workbook. Findings 3–6 are new, drawn from previously unanalyzed survey sections. A number of survey sections the original study collected (trust in decentralized systems, an 18-item crypto-feature ranking, and others) are deliberately out of scope for this phase.

## Project structure

Raw data and the original seminar paper (Koshel & Aleinikova, 2019 — this project's author is one of the two original researchers) are included for full transparency and reproducibility, alongside the independent rebuild:

```
crypto-survey-project/
├── README.md                — this file: business findings & recommendations
├── docs/
│   ├── README_Findings.md                     — technical findings, full test statistics
│   ├── AI_Augmented_Workflow_and_Validation.md — methodology notes & AI-assisted QA log
│   ├── CHANGELOG.md                            — version history
│   ├── Terminology.md                          — glossary / source-column mapping
│   └── Original_Seminar_Paper.md               — the original paper this project reproduces (Czech)
├── raw_data/
│   ├── dotaznik1.csv         — raw 1KA export, questionnaire 1 (653 respondents, unedited)
│   └── dotaznik2.csv         — raw 1KA export, questionnaire 2 (707 respondents, unedited)
├── dashboard/
│   └── Dashboard_Demo.html  — published business-insights dashboard (6 findings)
├── diagrams/
│   └── pipeline_diagram.svg — the pipeline diagram below
├── scripts/
│   ├── 01_Clean_and_Analyze.py      ─┐ reproduces & corrects the original study's H1, H2
│   ├── 02_Extended_Analysis.py       │ new hypotheses H3-H5 from unused survey sections
│   ├── 03_Segmentation.py            │ k-means segmentation (prototype, not in the dashboard)
│   ├── 04_Cross_Validation.py        │ independent statistical cross-checks of H2-H5
│   ├── 05_Segmentation_Crossval.py   │ hierarchical clustering + bootstrap check (prototype)
│   └── 06_Dashboard_Build.py        ─┘ earlier dashboard design, superseded (see note below)
└── results/ (generated at run time, not checked in)
    ├── h1_h2_results.json
    ├── v2_extension.json
    ├── segmentation.json
    ├── segmentation_crossval.json
    └── cross_validation.json
```

All five numbered analysis scripts (`01`–`05`) read directly from `raw_data/*.csv` (not an external upload path) and run end-to-end from what's checked into the repo — `python scripts/01_Clean_and_Analyze.py` from the project root reproduces the headline numbers with no setup beyond `pip install pandas numpy scipy scikit-learn`.

![Pipeline diagram](diagrams/pipeline_diagram.svg)

**Pipeline order:** `01` → `02` & `03` (run independently of each other) → `04` cross-checks `02`'s hypotheses, `05` cross-checks `03`'s clusters. **Note on `06_Dashboard_Build.py`:** this is the project's *previous* dashboard design (7 charts, led with segmentation) from before the v12 rescoping (see `docs/CHANGELOG.md`) that moved segmentation out of the core deliverable. It's kept in the repo to show that design history, but it isn't runnable as-is — it expects a `results/h5_dashboard_bins.json` file that no script in this repo produces — and its output was never meant to match the actually-published `dashboard/Dashboard_Demo.html`, which is the current 6-finding version, built by hand to match `README.md`/`docs/README_Findings.md`. Treat `06` as an archived draft, not a build step. Scripts assume they're run from the project root (`results/` and raw-data paths resolve from there). The methodology slide deck (linked from the findings above) documents the catch made in `01` and isn't generated by any script — it's a write-up, not a pipeline output.

## Proposed next phase (not part of the current analysis)
With more time, this analysis could be extended with: effect-size and confidence-interval reporting alongside every p-value, to separate "statistically significant" from "large enough to act on"; a second, independently-constructed test for each hypothesis as a cross-check; and a customer-segmentation model (e.g. clustering respondents by income, experience and risk tolerance) to test whether a finer-grained target audience outperforms the generation-based one used above. These are listed here as a roadmap, not implemented in this phase — the kind of extension a more experienced analyst or a dedicated data-science pass could add on top of this analysis.
