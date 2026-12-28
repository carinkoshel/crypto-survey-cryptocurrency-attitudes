
# Technical findings: cryptocurrency attitudes survey

**Purpose** Full test statistics, sample sizes and limits behind the results in `README.md`.

## 0. Background

The data comes from a 2019 university seminar paper (two linked 1KA questionnaires, n=1,360, November–December 2019) co-authored by this project's author and a fellow VŠE student. This project rebuilds the analysis in Excel from the raw export, checks the paper's own tests and extends them to survey sections the paper did not analyse. The methods stay at the level of the original paper: t-test, chi-square and correlation.

## 1. Data
Raw 1KA exports, two questionnaires sharing a demographics + risk-attitude + info-sources block (1,360 respondents combined). dotaznik1 alone also carries investment-preference, risk/benefit, belief and blockchain-provenance blocks used in section 3. See `Terminology.md` for the coding and the `Method` sheet of `analysis/Crypto_Survey_Analysis.xlsx` for the steps. The raw export is not in this repository, because it holds individual survey responses. Of the 1,360 respondents, 1,051 completed the whole questionnaire, so the valid N differs by question.

**Who isn't in this data.** Both questionnaires were self-selected online respondents (1KA platform, distributed for a 2019 university seminar paper), not a random sample of the general population, or even of the Czech public with an opinion on crypto. People willing to complete a survey about cryptocurrency are plausibly more online, more financially engaged, and more opinionated about crypto than a true population cross-section. This doesn't invalidate the within-sample comparisons (Gen Y vs Gen Z, by experience, etc. are still comparisons within the same self-selected pool) but it does mean the *levels* (45.6% of Gen Y open to crypto as an asset, 33.7% considering Bitcoin) should not be read as "45.6% of all Czech Gen Y adults." See `README.md`'s Method section for the business-facing version of this caveat.

**Raw-data quality.** Completeness, duplicate-respondent, range/logic-validity, straightlining, and cross-questionnaire consistency checks were run directly against the raw export, clean except for one gap: a handful of implausible birth years (e.g. `2010`, age 9 at survey time) were silently classified as Generation Z, a flaw inherited from the original paper's own published N. Quantified and documented in `AI_Augmented_Workflow_and_Validation.md` section 5, finding 5; the effect on every figure below is negligible (≤0.3 points) and changes no conclusion.

## 2. Hypotheses reproduced from the original paper

**Demographics** (combined sample, n=1,360), exact match to the original paper: 850 men / 510 women (62/38%); education 95/25/685/31/524 across 5 levels; age bands 694 (≤23) / 579 (24–42) / 87 (43+).

**Information sources, Generation Y** (valid n=545), exact match to the original paper:

| Source | Responses | % of respondents |
|---|---|---|
| Social media | 338 | 62.0% |
| Online platforms | 285 | 52.3% |
| Colleagues | 251 | 46.1% |
| Online news | 242 | 44.4% |
| Classical media | 215 | 39.4% |
| Discussion forums | 197 | 36.1% |
| Friends & family | 164 | 30.1% |
| Blogs | 160 | 29.4% |
| University | 119 | 21.8% |
| Podcasts | 107 | 19.6% |
| Chats | 69 | 12.7% |

**H1**: Generation Y's opinion on cryptocurrencies is more influenced by its social environment than Generation Z's.
H1,0: mean(Y) = mean(Z) per statement. H1,1: mean(Y) < mean(Z) (lower score = more agreement), one-sided, α=0.05.
4 Likert statements, t-test, Y n=249 / Z n=305 (exact match to the original N). Means reproduce within 0.02–0.07 of the published values. No statement reaches p<0.05. **H1 not supported**, same conclusion as the original paper.

**H2**: Generation Y gets more crypto information from its social environment than from media.
H2,0: the social share equals the share of social options offered (6 of 11, 54.5%). H2,1: it is higher, α=0.05.
**Method finding, in two steps.** (1) The original test ran chi-square on percentage shares (0.53 vs 0.50), which shrinks the statistic to near zero (χ²=0.0036, p=0.952); the test needs response counts. (2) Counts against a 50/50 split (1,138 vs 1,009) give χ²=7.75, p=0.005 two-sided, but that split is the wrong baseline, because respondents could tick 6 social and only 5 media options. Against the 6:5 baseline, the social share of 53.0% is slightly *below* the expected 54.5%: χ²=2.06, p=0.15 two-sided. Chi-square also treats the 2,147 answers as independent although they come from 545 people, so the main check compares each respondent's own rates: average social option 34.8%, average media option 37.0%, paired t-test p=0.06. **H2 not supported**, the same conclusion as the original paper. Note that the original grouping counts social media as social environment; without it, the media side leads clearly (29.4% vs 37.0% per option, p<0.001).

## 3. New hypotheses: from survey blocks the original paper never analyzed, dotaznik1 only, n=498 unless stated

**H3**: Generation Y is more likely than Generation Z to pick cryptocurrency as an investment (question: "If you had a million crowns to invest, what would you most likely invest it in?").
H3,0: p(Y)=p(Z). H3,1: p(Y)≠p(Z), chi-square test of independence, α=0.05.
Y: 108/237 = 45.6%; Z: 71/243 = 29.2%. χ²=13.72, **p=0.00021**. **H3 supported**, and this is the clearest, most actionable gap in the project: Gen Y is a meaningfully better target than Gen Z for crypto-asset interest. (The 43+ "Other" group is higher still, at 55.6%, worth flagging as a pattern to investigate further, though not pursued here; see section 7.)

**H4**: Self-reported cryptocurrency experience is associated with the belief that investing in cryptocurrency pays off.
H4,0: ρ=0. H4,1: ρ≠0, Spearman rank correlation, α=0.05.
n=498: ρ=−0.45, **p<0.00001**. On this survey's 1=strongly agree…5=strongly disagree coding, a negative correlation means agreement with "it pays off" rises as experience rises. **H4 supported.**

**What the experience scale rests on.** The wording of the seven levels was not saved, so their direction was checked against other answers. Levels 5–7 are clearly the experienced end: 79.8% picked crypto as an investment, against 17.6% on levels 1–4 (dotaznik1, n=498), and 36.6% pay online with crypto, against 3.9% (dotaznik2, n=606). The order within levels 1–4 is not confirmed, because level 4 answers more like levels 1 and 2 than level 3. H4 does not depend on it: 79.8% on levels 5–7 agree that crypto pays off, against 39.4% on levels 1–4. Table: end of the `Tests` sheet.

**Correlation, not causation**: this is an association, not evidence that gaining experience *causes* the belief. Reverse causation is at least as plausible; people who already believe crypto investment pays off are more likely to seek out experience with it. `README.md`'s business framing describes this as "experience and belief go together," not as experience "driving" belief.

### Descriptive results (not hypothesis-tested; ranked/exploratory)
- **Where people would most likely invest a million crowns** (multi-select): buildings 50.0%, land 47.0%, stocks 42.6%, **Bitcoin 33.7%**, gold 26.3%, bank funds 20.5%, bonds 17.3%, other crypto 13.1%, Ethereum 10.2%.
- **What puts people off investing in crypto**, strongest to weakest: system collapse (2.91) > loss of trust (2.76) > hacker attack (2.63) > poor wallet security (2.61) > regulation (2.55) > exchange-rate swings (2.41). *(Scale 1 = does not put me off … 4 = puts me off a lot. An earlier version read this scale the wrong way round and listed the ranking in reverse; see `AI_Augmented_Workflow_and_Validation.md` section 4.)*
- **Which benefits motivate people to invest in crypto**, most to least: anonymity (2.14) > hyperinflation protection (2.16) > censorship resistance (2.19) > fast price growth (2.20) > fast/cheap transactions (2.27) > volatility-for-speculation (2.50) > store of value (2.51). *(Scale 1 = motivates a lot … 4 = does not motivate. The dashboard and the README show `5 − average`, so a higher score means more motivating.)*
- **Crypto beliefs** (1=strongly agree…5=strongly disagree, by generation): strongest agreement with "independent of state power" (2.26) and "prevents confiscation" (2.26); strongest disagreement with "used mainly by criminals" (3.88; Gen Y disagrees more strongly, 4.11, than Gen Z, 3.65).
- **Blockchain-for-provenance attitudes** (n=487): mild agreement across all 6 items (2.27–2.71), little generational difference.
- **The same obstacles, for investing in general and for crypto** (7 obstacles, each respondent rated both; 1 = does not put me off … 4 = puts me off a lot): five of the seven put people off slightly more when investing in general, most of all low return (2.71 against 2.22). Market instability puts them off more for crypto (2.81 against 2.66), and safety is about equal. Described only, not tested; a test would have to treat the ratings of one person as related.

Full tables for every item: `Results` sheet of `analysis/Crypto_Survey_Analysis.xlsx`.

## 4. Takeaway for the business write-up
Lead with H3 (the clearest, most actionable result) and H4. Keep H2 as a method check: the original calculation was wrong, its conclusion was not. Do not claim that social contacts outweigh media. Don't oversell a statistically significant result as a large one; that distinction is simple to state in plain language without a formal effect-size framework (see section 7 for what that framework would add).

## 5. Scope not yet covered
dotaznik2 carries further unused blocks: morality/crime concern (4 items), environmental attitudes (3 items), FIAT-replacement willingness (1 item), an 18-item crypto-feature ranking, wallet/banking usage (4 items), trust in (de)centralized systems (5 items), decentralized-information attitudes (3 items), state-intervention attitudes (5 items). Not analyzed; explicitly out of scope for now.

## 6. Known gaps
- H1 means are close but not identical to the published values; the exact per-statement filtering rule behind the original N=249/305 could not be fully reverse-engineered from the paper's own workbook.
- Self-selection: see section 1 ("Who isn't in this data"). Within-sample comparisons (Y vs Z, by experience) are unaffected, but the headline percentages are not population estimates.
- Remaining `dotaznik2` blocks (section 5) are still unanalyzed, deliberately out of scope rather than overlooked.

## 7. Proposed advanced extension (not implemented in this phase)
A more advanced pass over this same data could add real value, but goes beyond the scope of this phase and isn't claimed as part of the core findings above:
- **Effect sizes and confidence intervals** alongside every p-value, to separate "statistically significant" from "large enough to act on" more formally than the plain-language caveats in section 4.
- **A multiple-comparisons correction** (e.g. Bonferroni) across the full set of hypotheses tested.
- **A properly paired analysis of the general-vs-crypto risk-framing question** (section 3's last descriptive result): each respondent rated the same 7 factors twice, so a naive test would need to account for those ratings being correlated within a person rather than independent, a repeated-measures consideration worth doing carefully rather than skipping or doing quickly.
