# Who Should a Crypto Platform Actually Target? A Market Research Study

**Consumer research on cryptocurrency adoption, reframed from a university survey into a go-to-market analysis: who to target, which channels to use, and what messaging to lead with.**

## The business question
A crypto exchange, fintech app, or investment platform deciding where to spend its marketing budget needs answers to three questions: which audience is actually worth targeting, where does that audience get its information, and which benefits or objections should the messaging lead with? This project answers all three from a 1,360-person consumer survey, cleaning and re-analyzing the original data in Python, including a check of the original study's own hypothesis tests.

**On the source data:** the underlying survey is a 2019 university seminar paper co-authored by this project's author and a fellow VŠE student. This project revisits that research independently years later: rebuilding the analysis from raw data in Python, auditing the original study's own statistical tests (see finding 1), and extending it into previously unanalyzed survey sections, rather than presenting the original results as-is.

## What the data says

**1. Social contacts do not outweigh media as an information source: the original test was calculated wrongly, but its conclusion holds.**
The original study tested whether Generation Y gets more crypto information from its social environment than from media, but ran the test on rounded percentages (53% vs. 50%) instead of response counts, which makes any difference invisible. Counts alone are not enough either: the survey offered 6 social options and only 5 media options, so an even spread of answers would already give the social side 54.5%. The actual share is 53.0% (1,138 of 2,147 answers), which is not a significant difference (χ²=2.06, p=0.15). Comparing each respondent's own answers gives the same picture: the average social option was picked by 34.8% and the average media option by 37.0% (paired t-test, p=0.06, n=545). Neither side clearly leads.

**2. Generation Y is a meaningfully better target than Generation Z for crypto-asset interest.**
45.6% of Generation Y respondents would consider cryptocurrency an investment asset, against 29.2% of Generation Z (χ²=13.7, p<0.001), a clear, actionable gap in the data, not a borderline one.

**3. Bitcoin already competes with mainstream investments.**
33.7% of respondents would consider Bitcoin an investment asset, ahead of gold (26.3%), bank investment funds (20.5%) and bonds (17.3%), and behind stocks (42.6%). Among these respondents, Bitcoin is already in the same consideration set as traditional investment products.

**4. Crypto experience and the belief that "it pays off" move together.**
Respondents who report more experience with cryptocurrency are also more likely to agree that investing in it pays off (Spearman's ρ=−0.45, p<0.001; on this survey's 1=strongly agree scale, a negative correlation means agreement rises with experience). This is an association, not proof that one causes the other; it could easily run the other way, with belief driving people to gain experience. Either way, it suggests repeat/experienced users are worth designing retention and referral programs around, alongside new-user acquisition.

**5. Anonymity and inflation protection rate highest among valued benefits, but the field is close.**
Asked what they value most about crypto, respondents rated anonymity (2.86) and protection against hyperinflation (2.84) highest, just ahead of censorship resistance (2.81) and fast price growth (2.80), with fast/cheap transactions close behind (2.73). This is a descriptive ranking, not a statistically tested one: the top four items are separated by only 0.06 on the scale. Read it as "practical, non-speed benefits resonate at least as much as speed or price claims," not as a precise order of priority.

**6. Exchange-rate volatility and regulation rate highest among perceived risks, again a close field.**
The top-rated perceived risks are exchange-rate instability (2.59) and regulatory threat (2.45), ahead of poor wallet security (2.39) and hack-driven drops (2.37). As with finding 5, this ranking wasn't hypothesis-tested and the gaps between the top few items are modest; useful for broad FAQ prioritization, not as a precise ordering of concerns.

## Recommended actions

| # | Recommended action | Evidence | Target metric | Priority |
|---|---|---|---|---|
| 1 | Prioritize Generation Y (24–42 at the time of the survey) in acquisition targeting over Generation Z | 45.6% of Gen Y vs. 29.2% of Gen Z would consider crypto as an investment asset (p<0.001) | Share of new users from Gen Y age band | High |
| 2 | Position crypto as a mainstream portfolio option alongside stocks and gold, not a speculative niche | Bitcoin considered by 33.7% of respondents, behind stocks (42.6%), ahead of gold and bonds | Share of ad copy framing crypto next to traditional assets | Medium |
| 3 | Build onboarding content for newcomers and retention/referral programs for experienced users | Belief that "crypto pays off" rises with self-reported experience (ρ=−0.45, p<0.001), an association, not proven causation | New-user activation rate; referral rate among experienced users | Medium |
| 4 | Test referral or community programs on a small scale before giving them a fixed budget share | Colleagues (46.1%) and friends or family (30.1%) are common information sources, but the social side does not outweigh media (finding 1) | Cost per acquisition, referral vs. paid channels | Low |
| 5 | Weight marketing copy toward anonymity and inflation protection alongside speed/price claims | Respondents rated anonymity (2.86) and hyperinflation protection (2.84) highest among benefits, narrowly ahead of fast price growth (2.80), a descriptive ranking, not statistically tested; top 4 items span only 0.06 | Click-through rate by messaging variant (A/B test) | Low-medium |
| 6 | Cover exchange-rate volatility and regulatory risk early in FAQ/objection-handling content, alongside hacking concerns | Exchange-rate instability (2.59) and regulatory threat (2.45) rate highest among perceived risks, ahead of wallet security (2.39), a descriptive ranking, not statistically tested | FAQ engagement; drop-off rate at the objection-handling step | Low-medium |

## Method
Two linked questionnaires (1,360 respondents, 1KA platform) cleaned and merged in Python (pandas). The original study's published figures and its two hypothesis tests were reproduced from raw data as a validation step; one of the two had a calculation error, and correcting it properly leaves its conclusion unchanged (finding 1). Two further hypotheses and several descriptive results were drawn from survey sections the original study collected but never analyzed, using the same test types as the original study (chi-square, correlation). Not everyone finished: 1,051 of the 1,360 respondents completed the whole questionnaire, so each result uses the valid answers to its own question (for example 545 or 498). The answers are from late 2019 and describe attitudes at that time. One caveat on reading the percentages as population figures: respondents opted into an online survey rather than being randomly sampled, so treat the levels (45.6%, 33.7%, etc.) as directional, not as a precise read on the general population. The *comparisons* between groups (Gen Y vs. Z, by experience) are the more robust part of the findings.

## Tools & skills demonstrated
Hypothesis testing, survey data cleaning and validation, checking and correcting the method of a prior analysis, reproducible analysis scripts, translating statistical results into business recommendations.

## Status
Finding 1 re-tests a hypothesis of the original study. Findings 2–6 are new, drawn from previously unanalyzed survey sections. A number of survey sections the original study collected (trust in decentralized systems, an 18-item crypto-feature ranking, and others) are deliberately out of scope for this phase.

## Project structure

The respondent-level survey data and the original seminar paper are not included, to protect the respondents and the co-author. This repository holds the code and the aggregated results:

```
crypto-survey-project/
├── README.md                - this file: business findings & recommendations
├── docs/
│   ├── README_Findings.md                     - technical findings, full test statistics
│   ├── AI_Augmented_Workflow_and_Validation.md - methodology notes & AI-assisted QA log
│   ├── CHANGELOG.md                            - version history
│   └── Terminology.md                          - glossary / source-column mapping
├── dashboard/
│   └── Dashboard_Demo.html  - published business-insights dashboard (6 findings)
├── diagrams/
│   └── pipeline_diagram.svg - the pipeline diagram below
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

The analysis scripts (`01`–`05`) read `raw_data/dotaznik1.csv` and `raw_data/dotaznik2.csv`, which are not part of this repository. They run only with a local copy of the survey export: `pip install pandas numpy scipy scikit-learn`, create a `results/` folder, then `python scripts/01_Clean_and_Analyze.py` from the project root.

![Pipeline diagram](diagrams/pipeline_diagram.svg)

**Pipeline order:** `01` → `02` & `03` (run independently of each other) → `04` cross-checks `02`'s hypotheses, `05` cross-checks `03`'s clusters. **Note on `06_Dashboard_Build.py`:** this is the project's *previous* dashboard design (7 charts, led with segmentation) from before the v12 rescoping (see `docs/CHANGELOG.md`) that moved segmentation out of the core deliverable. It's kept in the repo to show that design history, but it isn't runnable as-is: it expects a `results/h5_dashboard_bins.json` file that no script in this repo produces, and its output was never meant to match the actually-published `dashboard/Dashboard_Demo.html`, which is the current 6-finding version, built by hand to match `README.md`/`docs/README_Findings.md`. Treat `06` as an archived draft, not a build step. Scripts assume they're run from the project root (`results/` and raw-data paths resolve from there).

## Proposed next phase (not part of the current analysis)
With more time, this analysis could be extended with: effect-size and confidence-interval reporting alongside every p-value, to separate "statistically significant" from "large enough to act on"; a second, independently-constructed test for each hypothesis as a cross-check; and a customer-segmentation model (e.g. clustering respondents by income, experience and risk tolerance) to test whether a finer-grained target audience outperforms the generation-based one used above. These are listed here as a roadmap, not implemented in this phase: the kind of extension a more experienced analyst or a dedicated data-science pass could add on top of this analysis.
