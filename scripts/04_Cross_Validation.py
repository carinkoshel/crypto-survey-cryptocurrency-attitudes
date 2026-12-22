"""
Second-method cross-validation of H2-H5, independent of the primary test in
01_Clean_and_Analyze.py / 02_Extended_Analysis.py.

Both of those files are loaded directly by path below (not via a plain `import`):
their filenames start with digits, which Python doesn't allow as module names in an
`import` statement, and "clean_and_analyze" / "extend_v2" were never real files in
this repo; that mismatch previously made this script crash on every run (see
docs/CHANGELOG.md v16).
"""
import sys
import os
import importlib.util
import numpy as np
from scipy import stats
import json


def _load_module(name, filename):
    """Load one of this repo's numbered scripts as an importable module, by its path
    relative to this file (so it works regardless of the caller's working directory)."""
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, filename)
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


clean_and_analyze = _load_module("clean_and_analyze", "01_Clean_and_Analyze.py")
extend_v2 = _load_module("extend_v2", "02_Extended_Analysis.py")

pd = clean_and_analyze.pd
load_questionnaire = clean_and_analyze.load_questionnaire
q10_source_table = clean_and_analyze.q10_source_table
h2_social_vs_media = clean_and_analyze.h2_social_vs_media
load_v2 = extend_v2.load
validv2 = extend_v2.valid
valid_binary = extend_v2.valid_binary

results = {}

# ---- H2: paired t-test per respondent, cross-checked with Wilcoxon signed-rank ----
d1 = load_questionnaire("dotaznik1"); d2 = load_questionnaire("dotaznik2")
combined = pd.concat([d1, d2], ignore_index=True)
n, total, table, valid_geny = q10_source_table(combined)
h2 = h2_social_vs_media(table, valid_geny)
# Rates, not counts: the question offered 6 social and 5 media options
social_rate = valid_geny[[f"src_{s}" for s in sorted(clean_and_analyze.SOCIAL_ENV)]].mean(axis=1)
media_rate = valid_geny[[f"src_{s}" for s in sorted(clean_and_analyze.MEDIA_SRC)]].mean(axis=1)
w_h2, p_h2 = stats.wilcoxon(social_rate, media_rate)
print(f"H2 cross-check (Wilcoxon signed-rank, per respondent): W={w_h2:.1f}, p={p_h2:.4f} "
      f"(primary paired t-test p was {h2['paired_p_two_sided']})")
results["h2_wilcoxon_crosscheck"] = {"W": round(w_h2, 1), "p": round(p_h2, 4)}

# ---- H3: paired t-test, cross-checked with Wilcoxon signed-rank (non-parametric) ----
dfv2 = load_v2()
cols_g = [f"risk_general_{i}" for i in range(7)]
cols_c = [f"risk_crypto_ctx_{i}" for i in range(7)]
subp, npaired = validv2(dfv2, cols_g + cols_c)
g_all = subp[cols_g].values.flatten().astype(float)
c_all = subp[cols_c].values.flatten().astype(float)
tstat, p_t = stats.ttest_rel(g_all, c_all)
wstat, p_w = stats.wilcoxon(g_all, c_all)
print(f"H3 cross-check (Wilcoxon signed-rank): W={wstat:.1f}, p={p_w:.6f} (primary paired t-test p was {p_t:.6f})")
results["h3_wilcoxon_crosscheck"] = {"W": round(wstat, 1), "p": round(p_w, 8)}

# ---- H4: two-proportion z-test, cross-checked with chi-square test of independence ----
sub, n2 = valid_binary(dfv2, [f"asset_{i}" for i in range(11)])
sub = sub.assign(any_crypto=(sub[["asset_2", "asset_3", "asset_5"]].sum(axis=1) > 0).astype(int))
y, z = sub[sub.generation == "Y"]["any_crypto"], sub[sub.generation == "Z"]["any_crypto"]
cont = [[int(y.sum()), len(y) - int(y.sum())], [int(z.sum()), len(z) - int(z.sum())]]
chi2, p_chi2, dof, exp = stats.chi2_contingency(cont, correction=False)
print(f"H4 cross-check (chi-square test of independence, 2x2): chi2={chi2:.4f}, p={p_chi2:.6f} (primary z-test p was 0.000212)")
results["h4_chi2_crosscheck"] = {"chi2": round(chi2, 4), "p": round(p_chi2, 6)}

# ---- H5: Spearman correlation, cross-checked with Pearson + permutation test ----
sub9, n9 = validv2(dfv2, ["experience", "cbelief_2"])
sub9 = sub9[sub9.experience.isin(range(1, 8))]
r_spear, p_spear = stats.spearmanr(sub9["experience"], sub9["cbelief_2"])
r_pear, p_pear = stats.pearsonr(sub9["experience"], sub9["cbelief_2"])
rng = np.random.default_rng(42)
obs = r_spear
perm_rs = []
x = sub9["experience"].values.astype(float)
yv = sub9["cbelief_2"].values.astype(float)
for _ in range(5000):
    perm_rs.append(stats.spearmanr(x, rng.permutation(yv))[0])
perm_rs = np.array(perm_rs)
p_perm = (np.sum(np.abs(perm_rs) >= abs(obs)) + 1) / (len(perm_rs) + 1)
print(f"H5 cross-check: Pearson r={r_pear:.4f} (p={p_pear:.6f}); permutation test (5000 shuffles) p={p_perm:.6f} "
      f"(primary Spearman p was {p_spear:.8f})")
results["h5_crosscheck"] = {"pearson_r": round(r_pear, 4), "pearson_p": round(p_pear, 8),
                             "permutation_p": round(p_perm, 6)}

with open("results/cross_validation.json", "w") as f:
    json.dump(results, f, indent=2, default=str)
print("\nWritten results/cross_validation.json")
