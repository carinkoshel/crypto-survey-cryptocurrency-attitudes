# Who Should a Crypto Platform Target First? A Survey Analysis

> **Recommendation: do not segment the audience by age. To attract new users, prioritise clear information and safety.**

A crypto platform might expect Generation Y to be the better audience. The survey shows why age alone is not a sufficient basis:

- **The generation gap is mostly an experience gap.** 46% of Generation Y would choose crypto as an investment, compared with 29% of Generation Z. With equal experience, the gap narrows from **16 to 3 points**.
- **Experienced respondents view crypto more positively.** **80%** consider it a worthwhile investment, compared with **39%** of less experienced respondents.
- **Lack of information is a key barrier.** It is a barrier for **79%** of less experienced respondents.

These are associations and do not prove that experience is the cause.

The analysis is based on a 2019 survey of 1,360 respondents and was carried out in Excel. The original study tested two hypotheses. This project verified them, corrected one calculation, and added two hypotheses and five topics.

![Excel dashboard: recommendation, key findings, hypotheses, actions and limitations](images/dashboard.png)

**Start here:** open [`Crypto_Survey_Analysis.xlsx`](Crypto_Survey_Analysis.xlsx). The first sheet is the dashboard above. The other sheets contain all tables, tests, checks and the method.

## Results

| Hypothesis | Source | Result | Comparison | Difference (95% CI) | p-value |
|---|---|---|---|---|---|
| **H1.** Generation Y is more influenced by other people than Generation Z | Original | **Not supported** | Average answers to 4 statements | Not significant; at most 0.15 on a scale of 1 to 5 | above 0.05 for all 4 |
| **H2.** Generation Y uses social sources more than media to learn about crypto | Original | **Not supported**; an error in the original calculation is corrected here | Media 37.0%, social 34.8% | **2 points** (0 to 5) | 0.06 |
| **H3.** Generation Y chooses crypto as an investment more often than Generation Z | Added | **Supported**, but experience accounts for most of the gap | Y 45.6%, Z 29.2% | **16 points** (8 to 25) | below 0.001 |
| **H4.** Experienced respondents consider crypto worthwhile more often | Added | **Supported** | Experienced 79.8%, less experienced 39.4% | **40 points** (32 to 48) | below 0.001 |

**Definitions**

- **Points** are percentage points, calculated before rounding.
- **95% CI** is the 95% confidence interval: the values of the difference compatible with the data at the 95% confidence level.
- **Experienced** means levels 5 to 7 on a 7-point scale.
- **Worthwhile** in H4 means answer 1 or 2 on a scale from 1 = yes to 5 = no.
- **Not supported** means that no significant difference in the expected direction was found, not that the groups are equal.

### Details

- **Experience is more relevant than age (H3).** 43.5% of Generation Y is experienced with crypto, compared with 20.2% of Generation Z. With equal experience, the remaining gap is 3 points. Its approximate confidence interval is -5 to 10, so the data is compatible with no gap.
- **Barriers for less experienced respondents.** Lack of information is a barrier for 79.1% of them, compared with 39.3% of experienced respondents. Concern about a system collapse affects 79.4%, compared with 46.0%. Market instability is equally common, but a platform cannot control it.
- **Additional topics on the `Results` sheet:** investment preferences (Bitcoin ranks fourth with 33.7%, behind buildings, land and stocks), benefits, concerns, opinions about crypto, and blockchain for verifying product origin.

## Recommendations

| # | Action | Rationale | First step | Success measure |
|---|---|---|---|---|
| 1 | **Segment the audience by crypto experience**, not by age | With equal experience, the generation gap narrows from 16 to 3 points | Add one question about crypto experience to the registration form | Acquisition cost by experience and age |
| 2 | **Lead with clear information**, then address safety | Lack of information is a barrier for 79% of less experienced respondents, as is concern about a system collapse | Publish a short beginner guide covering how crypto works, its risks and how funds are protected | Share of new users who become active |
| 3 | **Validate the findings before allocating a budget** | The data is from 2019, and the survey was also distributed in crypto groups | Run a short survey that records how each respondent was recruited | Experience gap confirmed in new data |

## Limitations

**Main limitations**

- **Association, not causation:** experience and interest in crypto are associated. The survey does not show which came first, or that experience causes the generation gap.
- **Recruitment:** the survey was distributed in about 20 student groups and 3 crypto groups on Facebook, and the data does not show which group each respondent came from. The results are not representative of the market, and recruitment may explain part of the gaps between groups.
- **Age of the data:** the answers were collected in November and December 2019. They reflect past attitudes, not the current market.

**Further limitations**

- **Different sample sizes:** 1,049 of the 1,360 respondents completed the questionnaire, and some questions appeared in only one version of it. H4 and the barriers are based on 498 respondents, and H3 on the 480 of them who belong to Generation Y or Z. Each table states its own sample size.
- **Experience scale:** the wording of the seven levels is not available. Respondents on levels 5 to 7 pay online with crypto far more often (36.6% compared with 3.9%), which supports the split. The order of the lower four levels is not confirmed.
- **Remaining difference among experienced respondents:** in this group, Generation Y still chooses crypto more often than Generation Z (84.5% compared with 67.3%), but only 49 respondents belong to Generation Z.
- **Hypotheses added after data collection:** H3 and H4 were added when the answers were already known, so they should be tested on new data. Both remain supported under a stricter threshold for four hypotheses (p below 0.0125).
- **Scope:** the project focuses on choosing a target audience. Other sections of the second questionnaire, such as morality, environment and the role of the state, were not analysed.

## Data and method

The data comes from a 2019 seminar paper co-authored by this project's author and a fellow VŠE student. Following the principle of data minimisation, only totals and averages are published, not individual answers, so the counts in the workbook are fixed values. The paper is not included, to protect the co-author. Shares and most tests are live formulas.

The tests match the type of data: a t-test for averages, a chi-square test for shares and a correlation for ranked answers. Confidence intervals reflect sampling variation only, not how respondents were recruited. For equal experience, the interval treats the share of experienced respondents as fixed. A second formula on the `Tests` sheet includes the uncertainty of that share, and the interval stays at about -5 to 10 points.

## Validation

- **Calculations:** 25 values match the original study and 72 match an independent recalculation outside Excel (`Checks` sheet).
- **Data quality:** there are no duplicate rows or invalid codes. H3 and H4 lead to the same conclusions without the 34 respondents who gave uniform answers in several sections, and without implausible birth years.
- **Corrections made:** the H2 calculation in the original study, one answer scale that an earlier version interpreted in the wrong direction, and an early recommendation to target Generation Y, withdrawn once crypto experience was taken into account.
