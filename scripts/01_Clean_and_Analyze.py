"""
Cryptocurrency Attitudes Survey: Social & Media Influence on Generation Y/Z
Script  : clean_and_analyze.py
Purpose : Rebuild the paper's published results directly from the raw
          questionnaire exports (dotaznik1, dotaznik2), independently of the
          ad-hoc Excel formulas used to write the original seminar paper.
Input   : raw_data/dotaznik1.csv, raw_data/dotaznik2.csv
          (raw 1KA exports; two header rows, data from row 3; not in
          the repository, to be supplied locally)
Output  : printed tables + results/*.csv
Method  : pandas + scipy.stats (Welch/pooled t-test, chi-square)
"""
import pandas as pd
import numpy as np
from scipy import stats
import json, os

RAW_DIR = "raw_data"  # dotaznik1.csv / dotaznik2.csv, local copy, not in the repository
OUT = "results"
os.makedirs(OUT, exist_ok=True)

SOURCE_LABELS = [
    "Online zpravy", "Blogy", "Chaty", "Podcasty", "Socialni media",
    "Online platformy", "Pratele a rodina", "Klasicka media",
    "Kolegove", "Vysoka skola", "Diskusni fora",
]
SOCIAL_ENV = {"Pratele a rodina", "Kolegove", "Vysoka skola", "Diskusni fora", "Socialni media", "Chaty"}
MEDIA_SRC = {"Klasicka media", "Online zpravy", "Online platformy", "Blogy", "Podcasty"}

# Raw column layout (0-indexed, after the 2 header rows are skipped). Named here once so
# every reader of this file sees the mapping in one place instead of a scattered "+i" offset
# wherever a block is read; see the 1KA export's own header row for the question text.
COL_SEX, COL_BIRTH_YEAR, COL_EDUCATION = 0, 1, 2
COL_REGION, COL_CITY_SIZE, COL_CHILDREN, COL_INCOME = 3, 4, 5, 6
COL_EXPERIENCE = 14                 # Q9: self-reported crypto experience
COL_SOURCES_START = 15              # Q10: 11 consecutive 0/1 "info source" flag columns
COL_H1_STATEMENTS_START = 33        # dotaznik2 only: 4 consecutive H1 Likert statement columns

H1_STATEMENTS = [
    "pouzil_blizci_aktivni",   # Used if close ones actively use it
    "pouzil_dulezite_osoby",   # Used if people important to me thought I should
    "nepouzil_negativni_zkusenost",  # Would NOT use if close ones had bad experience
    "nazor_odbornika",         # My stance could change an expert's opinion
]

# Data-quality check (see docs/AI_Augmented_Workflow_and_Validation.md section 5, finding 5):
# generation() below has no plausibility guard, so a respondent with an impossible
# birth_year (e.g. 2010, 9 years old at survey time) is still classified "Z" and enters
# every Y-vs-Z test. The original paper's own published N (305) already includes this,
# kept below unchanged so the reproduction still matches it exactly, and a separate
# robustness check (generation_strict + h1_robustness_check) quantifies the effect of
# excluding those respondents instead of silently "fixing" the headline numbers.
BIRTH_YEAR_MIN, BIRTH_YEAR_MAX = 1930, 2007


def generation(birth_year):
    """Bucket a birth year into the original paper's three age groups.

    Reproduces the original paper's own logic exactly, including its one gap: no
    plausibility check on the birth year itself (see generation_strict() below, and
    docs/AI_Augmented_Workflow_and_Validation.md section 5, finding 5, for why that gap is
    kept here rather than silently patched).

    Returns "Y" (1977-1995), "Z" (1996+), "Other" (1976 and earlier, excluded by the
    paper from every Y-vs-Z comparison), or None if birth_year is missing.
    """
    if pd.isna(birth_year):
        return None
    y = int(birth_year)
    if 1977 <= y <= 1995:
        return "Y"
    if y >= 1996:
        return "Z"
    return "Other"


def generation_strict(birth_year):
    """Same bucketing as generation(), but returns None for a birth year outside
    BIRTH_YEAR_MIN..BIRTH_YEAR_MAX instead of classifying it. Used only by the
    robustness check (h1_robustness_check), never for the headline reproduction,
    which must match the original paper's own N exactly."""
    if pd.isna(birth_year):
        return None
    y = int(birth_year)
    if y < BIRTH_YEAR_MIN or y > BIRTH_YEAR_MAX:
        return None
    return generation(birth_year)


def load_raw(sheet):
    """Read one questionnaire's raw CSV as-is: no header row, data starting after the
    export's 2 header rows (question code row + question text row). sheet is
    "dotaznik1" or "dotaznik2", matching the local raw_data/<sheet>.csv file."""
    return pd.read_csv(f"{RAW_DIR}/{sheet}.csv", header=None, skiprows=2)


def load_questionnaire(sheet):
    """Load the columns common to both questionnaires: demographics, Q9 experience,
    and the 11 Q10 info-source flags. Returns one row per respondent."""
    df = load_raw(sheet)
    out = pd.DataFrame({
        "sex": df[COL_SEX],
        "birth_year": df[COL_BIRTH_YEAR],
        "education": df[COL_EDUCATION],
        "region": df[COL_REGION],
        "city_size": df[COL_CITY_SIZE],
        "children": df[COL_CHILDREN],
        "income": df[COL_INCOME],
    })
    for i, label in enumerate(SOURCE_LABELS):
        out[f"src_{label}"] = df[COL_SOURCES_START + i]
    out["experience"] = df[COL_EXPERIENCE]
    out["generation"] = out["birth_year"].apply(generation)
    out["questionnaire"] = sheet
    return out


def q10_source_table(combined):
    """Reproduce Table 6 / H2: distribution of crypto info sources among Generation Y."""
    geny = combined[combined["generation"] == "Y"].copy()
    src_cols = [f"src_{l}" for l in SOURCE_LABELS]
    # A respondent is valid for this question only if every source flag is a real 0/1 answer
    # (1KA encodes "question not reached" as -3 and "shown, nothing selected" as -2).
    valid_mask = geny[src_cols].apply(lambda s: s.isin([0, 1])).all(axis=1)
    valid = geny[valid_mask]
    n = len(valid)
    rows = []
    total_answers = 0
    for label in SOURCE_LABELS:
        count = int(valid[f"src_{label}"].sum())
        total_answers += count
        rows.append({"source": label, "responses": count, "pct_of_respondents": round(100 * count / n, 1)})
    for r in rows:
        r["pct_of_all_answers"] = round(100 * r["responses"] / total_answers, 2)
    table = pd.DataFrame(rows).sort_values("responses", ascending=False)
    return n, total_answers, table, valid


def h2_social_vs_media(table, valid):
    """H2: does Generation Y use social-environment sources more than media sources?

    The question offered 6 social and 5 media options, so an even spread of answers
    already gives the social side 6/11 of all answers. Two tests use that baseline:
    1. chi-square goodness of fit on the answer counts (two-sided);
    2. a paired t-test per respondent (share of social options ticked vs. share of media
       options ticked). This is the main check, because the answers of one person are
       not independent of each other, which chi-square assumes.
    See docs/AI_Augmented_Workflow_and_Validation.md section 4."""
    social = int(table[table["source"].isin(SOCIAL_ENV)]["responses"].sum())
    media = int(table[table["source"].isin(MEDIA_SRC)]["responses"].sum())
    total = social + media
    expected_share = len(SOCIAL_ENV) / (len(SOCIAL_ENV) + len(MEDIA_SRC))
    chi2, p_chi2 = stats.chisquare([social, media], [total * expected_share, total * (1 - expected_share)])
    social_rate = valid[[f"src_{s}" for s in sorted(SOCIAL_ENV)]].mean(axis=1)
    media_rate = valid[[f"src_{s}" for s in sorted(MEDIA_SRC)]].mean(axis=1)
    t_stat, p_paired = stats.ttest_rel(social_rate, media_rate)
    return {
        "social_environment_responses": social,
        "media_responses": media,
        "social_share": round(social / total, 4),
        "expected_social_share": round(expected_share, 4),
        "chi2": round(chi2, 4),
        "chi2_p_two_sided": round(p_chi2, 4),
        "mean_social_option_rate": round(social_rate.mean(), 4),
        "mean_media_option_rate": round(media_rate.mean(), 4),
        "paired_t": round(t_stat, 4),
        "paired_p_two_sided": round(p_paired, 4),
    }


def _load_h1_statements(sheet, generation_fn):
    """Shared loader for load_h1() and h1_robustness_check(): read the 4 H1 Likert
    statement columns plus birth year, classify generation with whichever function is
    passed in, and keep only rows where all 4 statements are valid Likert answers (1-5).
    Factored out so the headline test and its robustness check can never drift apart
    on anything except which generation() variant they use."""
    df = load_raw(sheet)
    out = pd.DataFrame({"birth_year": df[COL_BIRTH_YEAR]})
    for i, name in enumerate(H1_STATEMENTS):
        out[name] = df[COL_H1_STATEMENTS_START + i]
    out["generation"] = out["birth_year"].apply(generation_fn)
    valid_mask = out[H1_STATEMENTS].apply(lambda s: (s >= 1) & (s <= 5)).all(axis=1)
    return out[valid_mask]


def load_h1(sheet="dotaznik2"):
    """H1's headline sample: generation() (unguarded), matching the original paper's N."""
    return _load_h1_statements(sheet, generation)


def h1_robustness_check(sheet="dotaznik2"):
    """Robustness check for the data-quality finding in section 5 of
    docs/AI_Augmented_Workflow_and_Validation.md: re-run H1 with generation_strict() instead
    of generation(), dropping respondents with an implausible birth year from the Y/Z
    groups, and report how much (if at all) the means move. Never used to replace the
    headline h1_ttests() result, only to show the effect of the gap is negligible."""
    h1_strict = _load_h1_statements(sheet, generation_strict)
    results = {}
    for name in H1_STATEMENTS:
        y = h1_strict[h1_strict["generation"] == "Y"][name].astype(float)
        z = h1_strict[h1_strict["generation"] == "Z"][name].astype(float)
        results[name] = {"n_y": len(y), "n_z": len(z),
                          "mean_y": round(y.mean(), 3), "mean_z": round(z.mean(), 3)}
    return results


def h1_ttests(h1):
    """H1: per-statement Welch/pooled t-test (chosen by an F-test for equal variances),
    one-sided (H1,1: mean(Z) > mean(Y), i.e. Y is more influenced by its social
    environment, a lower disagreement score). Expects the output of load_h1()."""
    results = {}
    for name in H1_STATEMENTS:
        y = h1[h1["generation"] == "Y"][name].astype(float)
        z = h1[h1["generation"] == "Z"][name].astype(float)
        f_stat = y.var(ddof=1) / z.var(ddof=1)
        f_p = stats.f.cdf(f_stat, len(y) - 1, len(z) - 1)
        f_p_two_sided = 2 * min(f_p, 1 - f_p)
        equal_var = f_p_two_sided >= 0.05
        t_stat, t_p_two = stats.ttest_ind(y, z, equal_var=equal_var)
        # H1,1 one-sided: mean(Z) > mean(Y)  <=>  Y is MORE influenced (lower disagreement score)
        t_p_one = t_p_two / 2 if t_stat < 0 else 1 - t_p_two / 2
        results[name] = {
            "n_y": len(y), "n_z": len(z),
            "mean_y": round(y.mean(), 2), "mean_z": round(z.mean(), 2),
            "median_y": y.median(), "median_z": z.median(),
            "sd_y": round(y.std(ddof=1), 2), "sd_z": round(z.std(ddof=1), 2),
            "f_test_p": round(f_p_two_sided, 6), "equal_var_assumed": equal_var,
            "t_stat": round(t_stat, 4), "p_one_sided": round(t_p_one, 6),
        }
    return results


if __name__ == "__main__":
    d1 = load_questionnaire("dotaznik1")
    d2 = load_questionnaire("dotaznik2")
    combined = pd.concat([d1, d2], ignore_index=True)
    combined.to_csv(f"{OUT}/combined_demographics_sources.csv", index=False)

    print("=== Respondent counts ===")
    print("dotaznik1:", len(d1), " dotaznik2:", len(d2), " combined:", len(combined))
    print(combined["generation"].value_counts(dropna=False))

    n, total_answers, table, valid_geny = q10_source_table(combined)
    print(f"\n=== Q10 info sources, Generation Y (valid N={n}, total answers={total_answers}) ===")
    print(table.to_string(index=False))
    table.to_csv(f"{OUT}/q10_sources_gen_y.csv", index=False)

    h2 = h2_social_vs_media(table, valid_geny)
    print("\n=== H2: social environment vs media ===")
    print(json.dumps(h2, indent=2))

    h1 = load_h1()
    print(f"\n=== H1 sample sizes: Y={len(h1[h1.generation=='Y'])} Z={len(h1[h1.generation=='Z'])} ===")
    t = h1_ttests(h1)
    print("\n=== H1 t-tests (per statement, Y vs Z) ===")
    print(json.dumps(t, indent=2, default=str))

    robustness = h1_robustness_check()
    print("\n=== Robustness check: H1 with implausible birth years excluded from Y/Z ===")
    print(json.dumps(robustness, indent=2))

    with open(f"{OUT}/h1_h2_results.json", "w") as f:
        json.dump({"h1": t, "h2": h2, "q10_n_geny": n, "q10_total_answers": total_answers,
                    "h1_robustness_birth_year_guard": robustness}, f, indent=2, default=str)
