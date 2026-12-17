"""
v2 extension: analysis of survey blocks collected but not used in the original paper.
Reads dotaznik1 only (these blocks are not in dotaznik2).

Two things can be run from the command line:
  python 02_Extended_Analysis.py          -> the full v2 extension analysis (default)
  python 02_Extended_Analysis.py h3fix    -> just the H3 pseudo-replication fix (see
                                              h3_corrected() docstring)
"""
import sys
import json
import pandas as pd
import numpy as np
from scipy import stats

RAW_DIR = "raw_data"

ASSET_LABELS = ["Zlato (gold)", "Postovni znamky (stamps)", "Bitcoin", "Ethereum", "Budovy (buildings)",
                "Ostatni kryptomeny (other crypto)", "Akcie (stocks)", "Dluhopisy (bonds)",
                "Investicni produkty bank (bank funds)", "Pozemky (land)", "Jine (other)"]
RISK_LABELS = ["Nizka navratnost (low return)", "Nestabilita trhu (market instability)",
               "Malo informaci (little info)", "Malo zkusenosti (little experience)",
               "Negativni zkusenosti (negative experience)", "Bezpecnost (safety)",
               "Nizky prijem (low income)"]
CRYPTO_RISK_LABELS = ["Nestabilita kurzu (exchange-rate instability)", "Pokles hodnoty - hacker (hack-driven drop)",
                       "Kolaps systemu (system collapse)", "Ztrata duvery (loss of trust)",
                       "Spatne zabezpeceni penezenky (poor wallet security)", "Hrozba legislativy (regulatory threat)"]
CRYPTO_BENEFIT_LABELS = ["Dlouhodoby uchovatel hodnoty (store of value)", "Rychly rust ceny (fast price growth)",
                          "Vysoke vykyvy - spekulace (volatility for speculation)", "Rychle a levne transakce (fast/cheap tx)",
                          "Ochrana pred hyperinflaci (hyperinflation protection)", "Anonymita (anonymity)",
                          "Necenzurovatelnost (censorship resistance)"]
CRYPTO_BELIEF_LABELS = ["Pouzivaji zlocinci (used by criminals)", "Podpora nezavislych webu (supports independent sites)",
                         "Investice se vyplati (investment pays off)", "Nezavislost na statni moci (independent of state power)",
                         "Znemoznuje zabaveni (prevents confiscation)", "Pomaha mezinarodnimu obchodu (helps intl trade)"]
BLOCKCHAIN_LABELS = ["Overuje puvod potravin (checks food origin today)", "Zajem o blockchain overeni puvodu (interested in blockchain provenance)",
                      "Blockchain proti nelegalnimu obchodu (blockchain vs illegal trade)", "Preference zbozi s blockchain evidenci (prefers blockchain-tracked goods)",
                      "Evidence stavu auta (car-condition registry)", "Pouzil by pro drahy dar (would use for expensive gift)"]

# Raw column layout (0-indexed, dotaznik1 only — these blocks are not in dotaznik2).
# Each constant marks where a consecutive run of columns starts; the run's length is
# len(...LABELS) for the matching list above.
COL_BIRTH_YEAR, COL_EXPERIENCE = 1, 14
COL_ASSET_START = 26
COL_RISK_GENERAL_START, COL_RISK_CRYPTO_CTX_START = 37, 44
COL_CRYPTO_RISK_START = 51
COL_CRYPTO_BENEFIT_START = 57
COL_CRYPTO_BELIEF_START = 64
COL_BLOCKCHAIN_START = 70

# Positions within ASSET_LABELS / CRYPTO_BELIEF_LABELS used by specific downstream checks.
IDX_BITCOIN, IDX_ETHEREUM, IDX_OTHER_CRYPTO = 2, 3, 5
IDX_PAYS_OFF_BELIEF = 2

# Data-quality check (see AI_Augmented_Workflow_and_Validation.md section 5, finding 5):
# generation() has no plausibility guard, so an implausible birth_year (e.g. 2010, 9 years
# old at survey time) is still classified "Z". Kept unchanged here so headline figures stay
# reproducible against the original paper; generation_strict() + the robustness block in
# run_main_analysis() quantify the (negligible) effect of excluding those respondents instead.
BIRTH_YEAR_MIN, BIRTH_YEAR_MAX = 1930, 2007


def generation(birth_year):
    """Bucket a birth year into the original paper's three age groups — see the
    identical function in 01_Clean_and_Analyze.py for the full explanation of the
    known birth-year-plausibility gap this reproduces on purpose."""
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
    BIRTH_YEAR_MIN..BIRTH_YEAR_MAX instead of classifying it. Used only for the
    robustness check in run_main_analysis(), never for the headline figures."""
    if pd.isna(birth_year):
        return None
    y = int(birth_year)
    if y < BIRTH_YEAR_MIN or y > BIRTH_YEAR_MAX:
        return None
    return generation(birth_year)


def load():
    """Load dotaznik1's extended blocks (asset preference, risk framing, crypto-specific
    risks/benefits/beliefs, blockchain-provenance attitudes) into one row per respondent."""
    df = pd.read_csv(f"{RAW_DIR}/dotaznik1.csv", header=None, skiprows=2)
    out = pd.DataFrame({
        "sex": df[0],
        "birth_year": df[COL_BIRTH_YEAR],
        "experience": df[COL_EXPERIENCE],
    })
    out["generation"] = out["birth_year"].apply(generation)
    for i, lab in enumerate(ASSET_LABELS):
        out[f"asset_{i}"] = df[COL_ASSET_START + i]
    for i, lab in enumerate(RISK_LABELS):
        out[f"risk_general_{i}"] = df[COL_RISK_GENERAL_START + i]
        out[f"risk_crypto_ctx_{i}"] = df[COL_RISK_CRYPTO_CTX_START + i]
    for i, lab in enumerate(CRYPTO_RISK_LABELS):
        out[f"crisk_{i}"] = df[COL_CRYPTO_RISK_START + i]
    for i, lab in enumerate(CRYPTO_BENEFIT_LABELS):
        out[f"cbenefit_{i}"] = df[COL_CRYPTO_BENEFIT_START + i]
    for i, lab in enumerate(CRYPTO_BELIEF_LABELS):
        out[f"cbelief_{i}"] = df[COL_CRYPTO_BELIEF_START + i]
    for i, lab in enumerate(BLOCKCHAIN_LABELS):
        out[f"blockchain_{i}"] = df[COL_BLOCKCHAIN_START + i]
    return out


def valid(df, cols):
    """Rows where every column in cols is a real 1-9 Likert answer (not a 1KA
    missing/skip code). Returns (filtered_df, n_valid)."""
    mask = df[cols].apply(lambda s: s.isin(range(1, 10))).all(axis=1)
    return df[mask], mask.sum()


def valid_binary(df, cols):
    """Rows where every column in cols is a real 0/1 multi-select flag (not a 1KA
    missing/skip code). Returns (filtered_df, n_valid)."""
    mask = df[cols].apply(lambda s: s.isin([0, 1])).all(axis=1)
    return df[mask], mask.sum()


def pct_block(df, prefix, labels):
    """Percentage of valid respondents selecting each item in a multi-select block
    (columns named f'{prefix}_0' .. f'{prefix}_{len(labels)-1}')."""
    cols = [f"{prefix}_{i}" for i in range(len(labels))]
    sub, n = valid_binary(df, cols)
    rows = []
    for i, lab in enumerate(labels):
        c = int(sub[f"{prefix}_{i}"].sum())
        rows.append({"item": lab, "n_selected": c, "pct": round(100 * c / n, 1) if n else None})
    return n, pd.DataFrame(rows).sort_values("n_selected", ascending=False)


def mean_block(df, prefix, labels, by_generation=False):
    """Mean 1-9 Likert score per item in a rating block (columns named
    f'{prefix}_0' .. f'{prefix}_{len(labels)-1}'), optionally split by generation."""
    cols = [f"{prefix}_{i}" for i in range(len(labels))]
    sub, n = valid(df, cols)
    rows = []
    for i, lab in enumerate(labels):
        row = {"item": lab, "n": n, "mean": round(sub[f"{prefix}_{i}"].mean(), 2)}
        if by_generation:
            for g in ["Y", "Z"]:
                gsub = sub[sub.generation == g]
                row[f"mean_{g}"] = round(gsub[f"{prefix}_{i}"].mean(), 2) if len(gsub) else None
        rows.append(row)
    return n, pd.DataFrame(rows).sort_values("mean")


def h3_corrected():
    """Fix for the pseudo-replication flaw found in version 7: collapse each respondent's
    7 risk-factor ratings to one mean difference (general - crypto context) per person
    before testing, instead of treating 498*7=3,486 correlated ratings as independent."""
    df = load()
    cols_g = [f"risk_general_{i}" for i in range(7)]
    cols_c = [f"risk_crypto_ctx_{i}" for i in range(7)]
    subp, npaired = valid(df, cols_g + cols_c)
    per_resp_diff = subp[cols_g].mean(axis=1) - subp[cols_c].mean(axis=1)
    t_stat, p = stats.ttest_1samp(per_resp_diff, 0)
    d = per_resp_diff.mean() / per_resp_diff.std(ddof=1)
    w_stat, p_w = stats.wilcoxon(per_resp_diff)
    se = per_resp_diff.std(ddof=1) / (len(per_resp_diff) ** 0.5)
    ci = (per_resp_diff.mean() - 1.96 * se, per_resp_diff.mean() + 1.96 * se)
    return {
        "n": int(npaired), "mean_diff": round(per_resp_diff.mean(), 4),
        "ci_95": [round(ci[0], 4), round(ci[1], 4)],
        "t": round(t_stat, 4), "p": round(p, 8), "cohens_d": round(d, 4),
        "wilcoxon_W": round(w_stat, 2), "wilcoxon_p": round(p_w, 8),
    }


def run_main_analysis():
    """Run every v2-extension result (asset preference, H4 z-test, risk-framing
    comparison, crypto risks/benefits/beliefs, blockchain attitudes, the experience-vs-
    belief correlation, and the birth-year-guard robustness check) and write
    results/v2_extension.json. This is the script's default entry point."""
    df = load()
    results = {}

    n, t = pct_block(df, "asset", ASSET_LABELS)
    print(f"\n=== Investment preference, n={n} (multi-select) ===")
    print(t.to_string(index=False))
    results["asset_preference"] = {"n": n, "table": t.to_dict("records")}

    # Bitcoin/Ethereum/other-crypto preference by generation and by crypto experience
    cols_crypto = [f"asset_{IDX_BITCOIN}", f"asset_{IDX_ETHEREUM}", f"asset_{IDX_OTHER_CRYPTO}"]
    sub, n2 = valid_binary(df, [f"asset_{i}" for i in range(len(ASSET_LABELS))])
    sub = sub.assign(any_crypto=(sub[cols_crypto].sum(axis=1) > 0).astype(int))
    by_gen = sub.groupby("generation")["any_crypto"].mean().round(3) * 100
    print("\n% selecting at least one crypto asset, by generation:\n", by_gen)
    results["crypto_asset_pref_by_generation"] = by_gen.to_dict()

    # H4: two-proportion z-test, Y vs Z, "selected at least one crypto asset"
    y, z = sub[sub.generation == "Y"]["any_crypto"], sub[sub.generation == "Z"]["any_crypto"]
    p_pool = (y.sum() + z.sum()) / (len(y) + len(z))
    se = (p_pool * (1 - p_pool) * (1 / len(y) + 1 / len(z))) ** 0.5
    z_stat = (y.mean() - z.mean()) / se
    p_h4 = 2 * (1 - stats.norm.cdf(abs(z_stat)))
    print(f"\nH4 two-proportion z-test (crypto-asset preference, Y vs Z): "
          f"Y {y.sum()}/{len(y)}={y.mean():.3f}, Z {z.sum()}/{len(z)}={z.mean():.3f}, z={z_stat:.3f}, p={p_h4:.6f}")
    results["h4_crypto_asset_pref_ztest"] = {
        "n_y": int(len(y)), "n_z": int(len(z)), "share_y": round(y.mean(), 4), "share_z": round(z.mean(), 4),
        "z": round(z_stat, 4), "p_two_sided": round(p_h4, 6),
    }

    n3, t3 = mean_block(df, "risk_general", RISK_LABELS)
    n4, t4 = mean_block(df, "risk_crypto_ctx", RISK_LABELS)
    print(f"\n=== Investment-risk importance: general (n={n3}) vs crypto-specific context (n={n4}) ===")
    merged = t3[["item", "mean"]].merge(t4[["item", "mean"]], on="item", suffixes=("_general", "_crypto_ctx"))
    merged["diff"] = (merged["mean_crypto_ctx"] - merged["mean_general"]).round(2)
    print(merged.sort_values("diff").to_string(index=False))
    results["risk_general_vs_crypto_context"] = merged.to_dict("records")

    # paired t-test: does the importance rating of each risk factor shift between contexts?
    cols_g = [f"risk_general_{i}" for i in range(7)]
    cols_c = [f"risk_crypto_ctx_{i}" for i in range(7)]
    subp, npaired = valid(df, cols_g + cols_c)
    g_all = subp[cols_g].values.flatten().astype(float)
    c_all = subp[cols_c].values.flatten().astype(float)
    tstat, p = stats.ttest_rel(g_all, c_all)
    print(f"\nPaired t-test (all 7 factors pooled, general vs crypto-specific context), n_respondents={npaired}: t={tstat:.3f}, p={p:.5f}")
    results["risk_context_paired_ttest"] = {"n_respondents": int(npaired), "t": round(tstat, 4), "p": round(p, 6)}

    n5, t5 = mean_block(df, "crisk", CRYPTO_RISK_LABELS)
    print(f"\n=== Crypto-specific perceived risks, ranked by mean importance (n={n5}) ===")
    print(t5.to_string(index=False))
    results["crypto_risks"] = {"n": n5, "table": t5.to_dict("records")}

    n6, t6 = mean_block(df, "cbenefit", CRYPTO_BENEFIT_LABELS)
    print(f"\n=== Crypto-specific perceived benefits, ranked by mean importance (n={n6}) ===")
    print(t6.to_string(index=False))
    results["crypto_benefits"] = {"n": n6, "table": t6.to_dict("records")}

    n7, t7 = mean_block(df, "cbelief", CRYPTO_BELIEF_LABELS, by_generation=True)
    print(f"\n=== Crypto beliefs, by generation (1=strongly agree...5=strongly disagree) (n={n7}) ===")
    print(t7.to_string(index=False))
    results["crypto_beliefs"] = {"n": n7, "table": t7.to_dict("records")}

    n8, t8 = mean_block(df, "blockchain", BLOCKCHAIN_LABELS, by_generation=True)
    print(f"\n=== Blockchain-for-provenance attitudes, by generation (n={n8}) ===")
    print(t8.to_string(index=False))
    results["blockchain_provenance"] = {"n": n8, "table": t8.to_dict("records")}

    # correlation: crypto experience level vs belief "investment in crypto pays off"
    belief_col = f"cbelief_{IDX_PAYS_OFF_BELIEF}"
    sub9, n9 = valid(df, ["experience", belief_col])
    sub9 = sub9[sub9.experience.isin(range(1, 8))]
    r, p9 = stats.spearmanr(sub9["experience"], sub9[belief_col])
    print(f"\nSpearman correlation, crypto experience level vs agreement that 'investing in crypto pays off', n={len(sub9)}: rho={r:.3f}, p={p9:.5f}")
    results["experience_vs_belief_pays_off"] = {"n": len(sub9), "rho": round(r, 4), "p": round(p9, 6)}

    # Robustness check (AI_Augmented_Workflow_and_Validation.md section 5, finding 5):
    # same crypto-asset-preference-by-generation split, with implausible birth years
    # excluded from Y/Z instead of silently kept as "Z".
    df_strict = df.copy()
    df_strict["generation"] = df_strict["birth_year"].apply(generation_strict)
    sub_strict, _ = valid_binary(df_strict, [f"asset_{i}" for i in range(len(ASSET_LABELS))])
    sub_strict = sub_strict.assign(any_crypto=(sub_strict[cols_crypto].sum(axis=1) > 0).astype(int))
    by_gen_strict = sub_strict.groupby("generation")["any_crypto"].agg(["sum", "count", "mean"])
    print("\n=== Robustness check: crypto-asset preference by generation, implausible birth years excluded ===")
    print(by_gen_strict)
    results["crypto_asset_pref_by_generation_robustness_birth_year_guard"] = {
        g: {"sum": int(r["sum"]), "count": int(r["count"]), "pct": round(100 * r["mean"], 1)}
        for g, r in by_gen_strict.iterrows()
    }

    with open("results/v2_extension.json", "w") as f:
        json.dump(results, f, indent=2, default=str)
    print("\nWritten results/v2_extension.json")
    return results


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "h3fix":
        print(json.dumps(h3_corrected(), indent=2))
    else:
        run_main_analysis()
