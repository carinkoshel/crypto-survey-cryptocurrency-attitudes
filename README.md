# Who Should a Crypto Platform Target First? A Survey Analysis

**A 2019 survey of 1,360 people, re-analysed in Excel as a business question.** The original study tested two hypotheses. This project checked them, corrected one calculation, and added two hypotheses and five topics the study did not analyse.

![Excel dashboard: the answer, four hypotheses and what to do](images/dashboard.png)

**Start here:** open [`Crypto_Survey_Analysis.xlsx`](Crypto_Survey_Analysis.xlsx). The first sheet is the dashboard above. The sheets behind it hold all tables, tests, checks and the method.

## The answer

**Do not choose the audience by age. To win new people, start with clear information and safety.**

| Hypothesis | From | Result | Main number |
|---|---|---|---|
| **H1.** Other people influence Generation Y more than Generation Z | Original study | Not confirmed | None of 4 statements differs clearly (p>0.05) |
| **H2.** Generation Y learns about crypto more from people than from media | Original study | Not confirmed; the original calculation was wrong and is corrected here | Average source ticked by 34.8% (people) and 37.0% (media), p=0.06 |
| **H3.** Generation Y picks crypto more often than Generation Z | Added | Confirmed, but experience explains most of the gap | 45.6% against 29.2%, p<0.001 |
| **H4.** Experienced people agree more often that crypto pays off | Added | Confirmed | 79.8% against 39.4%, p<0.001 |

- **Behind H3:** more of Generation Y is experienced with crypto (43.5% against 20.2%). With equal experience in both generations, the gap falls from 16 to 3 points.
- **What holds the less experienced back:** little information puts off 79.1% of them, against 39.3% of the experienced. Fear of a system collapse puts off 79.4%, against 46.0%. Other points are close behind, so the order is not firm.
- **Also added, on the `Results` sheet:** where people would invest (Bitcoin is fourth with 33.7%, behind buildings, land and stocks), what makes crypto attractive, beliefs about crypto, and blockchain for proving the origin of goods.

"Experienced" means levels 5 to 7 on a scale of 7.

## What to do

| # | Action | Measure of success |
|---|---|---|
| 1 | Do not choose the audience by age; ask about crypto experience instead | Cost per new user, by experience and by age |
| 2 | To win new people, start with plain information, then explain how safe the system is | Share of new users who become active |
| 3 | Before setting a budget, repeat the key questions and note where each person came from | The gap by experience is confirmed or not |

## Limits

- **Age of the data:** the answers are from November and December 2019. They show past attitudes, not the market today.
- **Who was invited:** the survey was shared in about 20 student groups and 3 crypto groups on Facebook, and the data does not show who came from which. The shares are not market figures, and part of the gaps between groups may come from who was invited.
- **Different numbers of people:** 1,049 of the 1,360 finished, and some questions were in only one half of the survey. H4 and the concerns rest on 498 people, H3 on the 480 of them who belong to Generation Y or Z. Every table states its own number.
- **Experience scale:** the wording of the seven levels was not saved. People on levels 5 to 7 pay online with crypto far more often (36.6% against 3.9%), which supports the split. The order of the lower four levels is not confirmed.
- **Links, not causes:** experience and interest go together. The survey does not show which comes first.
- **Not analysed:** several blocks of the second questionnaire, such as morality, environment and the role of the state.

## Data and method

The data comes from a 2019 seminar paper co-authored by this project's author and a fellow VŠE student. Individual answers and the paper are not included, to protect the respondents and the co-author, so the counts in the workbook are fixed values. Shares and most tests are live formulas.

The tests are a t-test, a chi-square test and a correlation, the level of the original study.

## How the results were checked

- **Numbers:** 25 match the original study and 62 match a separate calculation in Python (`Checks` sheet).
- **Answers:** no duplicate rows and no invalid codes. Without 34 careless respondents, or without implausible birth years, H3 and H4 lead to the same conclusions.
- **Mistakes found and corrected:** the H2 calculation in the original study, one answer scale read upside down in an earlier version, and an early recommendation to target Generation Y, dropped once crypto experience was taken into account.
