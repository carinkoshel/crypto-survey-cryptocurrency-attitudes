# Who Should a Crypto Platform Target First? A Survey Analysis

**A 2019 survey of 1,360 people, re-analysed as a business question: which audience to test first, where it gets its information, and which benefits and concerns to address.**

![Dashboard: main figures and the first findings](dashboard/images/dashboard_overview.png)

**Start here:** the answer below, or the [dashboard](dashboard/Dashboard_Demo.html) (download the file and open it in a browser).

## The answer

1. **Generation Y was more open to crypto than Generation Z.** 45.6% of Generation Y (n=237) would consider a cryptocurrency as an investment, against 29.2% of Generation Z (n=243). The difference is statistically clear (χ²=13.7, p<0.001).
2. **Neither social contacts nor media clearly lead as an information source.** Among Generation Y (n=545), the average social option was picked by 34.8% and the average media option by 37.0% (paired t-test, p=0.06). The original study reached the same conclusion with a wrong calculation, which is corrected here.
3. **Bitcoin was already compared with ordinary investments.** 33.7% would consider it (n=498). Buildings (50.0%), land (47.0%) and stocks (42.6%) rank higher; gold (26.3%), bank funds (20.5%) and bonds (17.3%) rank lower.
4. **Experience and the belief that crypto pays off go together** (Spearman's ρ=−0.45, p<0.001, n=498; 1 means strongly agree, so a negative value means agreement rises with experience). This does not show which one leads to the other.
5. **Anonymity and protection against inflation rate highest among the benefits,** at 2.86 and 2.84 (n=498). The top four are only 0.06 apart, so the order is not firm.
6. **Exchange-rate swings and regulation rate highest among the concerns,** at 2.59 and 2.45 (n=498).

Findings 5 and 6 are rankings without a statistical test. Scores are 5 minus the average answer, so a higher score means more important.

**Recommendation:** test Generation Y first, with a message that places crypto next to traditional investments and answers the questions about price swings and regulation early. Repeat the key questions with current data before setting a budget.

## Recommended actions

| # | Action | Evidence | Measure of success | Priority |
|---|---|---|---|---|
| 1 | Repeat the key questions with current respondents | The answers are from 2019 | The gap between generations is confirmed or not | High |
| 2 | Test Generation Y as the first audience | 45.6% against 29.2% (p<0.001) | Cost per new user, Y against Z | High |
| 3 | Test a message that compares crypto with traditional investments | Bitcoin ranks between stocks and gold | Click-through rate by message | Medium |
| 4 | Give newcomers and experienced users different content | Belief rises with experience (ρ=−0.45) | Activation rate of new users | Medium |
| 5 | Test referrals on a small scale before giving them a budget | Colleagues are a common source (46.1%), but social sources do not lead | Cost per new user, referral against paid channels | Low |

## Data checked before it was trusted

- **The original figures were reproduced first.** Respondent counts, demographics and all 11 information sources match the paper exactly.
- **An error in the original study was found.** One test used rounded percentages instead of answer counts. It also ignored that people could tick 6 social but only 5 media options. After correction, the conclusion stays the same.
- **Implausible birth years were measured, not hidden.** Seven respondents gave 2010 as their birth year. Leaving out implausible years changes the Generation Z result from 29.2% to 28.9%.
- **Key results were repeated with a second test:** the comparison of information sources, and the link between experience and belief.

## Limits

- **Age of the data:** the answers are from November and December 2019. The project shows a method and past attitudes, not the market today.
- **Not a random sample:** people chose to take part online. Comparisons between groups are safer than the percentages themselves.
- **Different sample sizes:** 1,051 of the 1,360 people finished the questionnaire, and some question blocks were shown to only one half. The number of answers is given with each finding.
- **Older respondents:** the group aged 43 and over is too small to draw a conclusion from.
- **Associations, not causes.**

## How it was made

The data comes from a 2019 seminar paper co-authored by this project's author and a fellow VŠE student. The analyst set the questions, scope and wording rules and reviewed the results, using an AI assistant for the code and documentation drafts. Details: [`docs/AI_Augmented_Workflow_and_Validation.md`](docs/AI_Augmented_Workflow_and_Validation.md).

## What is in this folder

| Folder | Contents |
|---|---|
| `dashboard` | `Dashboard_Demo.html`: the main results as six charts |
| `docs` | `Technical_Findings.md` (full test results), `AI_Augmented_Workflow_and_Validation.md`, `Terminology.md`, `CHANGELOG.md` |
| `scripts` | `01` original tests, `02` new survey sections, `03` cross-checks |

The individual answers and the original paper are not included, to protect the respondents and the co-author. The scripts therefore run only with a local copy of the survey export in `raw_data/`:

```
pip install pandas numpy scipy
mkdir results
python scripts/01_Clean_and_Analyze.py
python scripts/02_Extended_Analysis.py
python scripts/03_Cross_Validation.py
```
