# Terminology

One standard for all documents in this project.

## Generations
- **Generation Y**: born 1977–1995 (ages 24–42 at the time of the survey, Nov–Dec 2019). Source: Andrade & Westover (2018), as used in the original paper.
- **Generation Z**: born 1996 or later (23 and under at survey time).
- **Other**: born 1976 or earlier (87 respondents, 6% of the combined sample). Excluded from the Y/Z comparison, as in the original paper.

## Questionnaires
- **dotaznik1 / dotaznik2**: the two halves of the 1KA online survey (24 Nov – 21 Dec 2019). Each respondent saw only one half; the two share a common demographics + risk-attitude + crypto-info-sources block, and then diverge (dotaznik1 continues into investment-preference and blockchain questions; dotaznik2 continues into the four Likert statements used for H1, plus additional attitude blocks not used in the original paper).
- **Combined sample**: dotaznik1 + dotaznik2 respondent-level rows stacked on the shared columns. 653 + 707 = 1,360 respondents (the paper's "1,362 minus 2 excluded").

## 1KA missing-value codes (raw export)
- `-2`: question was shown, respondent selected nothing.
- `-3`: question was not reached (survey branching / respondent stopped earlier).
- A row is **valid** for a given question block only if every column in that block holds a real answer (not -2/-3). This project always states the valid N next to a result, the same discipline the original paper used inconsistently.

## Information sources (Q10)
Respondents could select any number of 11 sources. For H2, sources are split as in the original paper:
- **Social environment**: friends & family, colleagues (work/school), university, discussion forums, social media, chats.
- **Media sources**: classical media (TV/radio/press), online news, online platforms, blogs, podcasts.

## Likert coding (H1 statements, dotaznik2)
1 = Naprosto souhlasím (strongly agree) … 5 = Naprosto nesouhlasím (strongly disagree). A **lower** mean therefore means *more* agreement with social/media influence, not less; this project keeps the original paper's coding direction rather than reversing it, to stay comparable.

## Other answer scales (dotaznik1)
- **Benefits** (what motivates people to invest in crypto): 1 = motivates a lot … 4 = does not motivate.
- **Concerns and obstacles** (what puts people off): 1 = does not put me off … 4 = puts me off a lot.
- **Beliefs and blockchain questions**: 1 = yes … 5 = no.
- **Experience with crypto**: seven levels, read as 1 = least … 7 = most. Their wording was not saved; other answers support the direction, but not the exact order of levels 1–4 (see `Technical_Findings.md`, H4).

## Hypotheses (as stated in the original paper)
- **H1**: Generation Y's opinion on cryptocurrencies is more influenced by their social environment than Generation Z's (tested per-statement with a two-sample t-test, α = 0.05, one-sided).
- **H2**: Generation Y gets more information about cryptocurrencies from its social environment than from media sources (tested in the original with a chi-square test; re-tested here against the share of options offered, 6 social and 5 media, and per respondent with a paired t-test, α = 0.05).
