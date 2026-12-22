"""
Cross-validation of the k-means segmentation (segmentation.py):
1. Agglomerative (hierarchical) clustering on the same features, compared to k-means
   via the Adjusted Rand Index (ARI).
2. Bootstrap stability check: resample respondents with replacement, re-run k-means
   each time, and measure how often each original cluster's "signature" respondents
   land together, via mean pairwise ARI against the original labeling.
"""
import pandas as pd
import numpy as np
from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import adjusted_rand_score
import json

RAW_DIR = "raw_data"  # dotaznik1.csv, local copy, not in the repository
RISK_ITEMS = list(range(7, 14))
RISK_SEEKING_DIRECT = [10, 12]
RISK_AVERSE_DIRECT = [7, 8, 9, 11, 13]


def generation(birth_year):
    if pd.isna(birth_year):
        return None
    y = int(birth_year)
    if 1977 <= y <= 1995:
        return "Y"
    if y >= 1996:
        return "Z"
    return "Other"


df = pd.read_csv(f"{RAW_DIR}/dotaznik1.csv", header=None, skiprows=2)
out = pd.DataFrame({
    "sex": df[0], "birth_year": df[1], "income": df[6], "experience": df[14],
})
out["generation"] = out["birth_year"].apply(generation)
for i in RISK_ITEMS:
    out[f"risk_{i}"] = df[i]
for i, lab in enumerate(["asset_zlato", "asset_stamps", "asset_bitcoin", "asset_ethereum", "asset_buildings",
                          "asset_other_crypto", "asset_stocks", "asset_bonds", "asset_bankfunds", "asset_land", "asset_other"]):
    out[lab] = df[26 + i]

risk_cols = [f"risk_{i}" for i in RISK_ITEMS]
asset_cols = [c for c in out.columns if c.startswith("asset_")]
mask = (
    out[risk_cols].apply(lambda s: s.between(1, 9)).all(axis=1)
    & out["income"].between(1, 7)
    & out["experience"].between(1, 7)
    & out[asset_cols].apply(lambda s: s.isin([0, 1])).all(axis=1)
)
d = out[mask].copy().reset_index(drop=True)
n = len(d)
print("Valid respondents:", n)

d["risk_seeking_score"] = (
    d[[f"risk_{i}" for i in RISK_SEEKING_DIRECT]].mean(axis=1)
    + (10 - d[[f"risk_{i}" for i in RISK_AVERSE_DIRECT]]).mean(axis=1)
) / 2
d["any_crypto"] = (d["asset_bitcoin"] + d["asset_ethereum"] + d["asset_other_crypto"] > 0).astype(int)

features = d[["risk_seeking_score", "experience", "income"]].values
scaled = StandardScaler().fit_transform(features)

# --- Original k-means (same as segmentation.py) ---
km = KMeans(n_clusters=3, random_state=42, n_init=10)
km_labels = km.fit_predict(scaled)
d["cluster_km"] = km_labels

# --- 1. Second method: agglomerative (hierarchical, Ward linkage) clustering ---
agg = AgglomerativeClustering(n_clusters=3, linkage="ward")
agg_labels = agg.fit_predict(scaled)
d["cluster_agg"] = agg_labels
ari_km_agg = adjusted_rand_score(km_labels, agg_labels)

# Profile the agglomerative clusters the same way, to check the same qualitative story holds
profile_agg = d.groupby("cluster_agg").agg(
    n=("cluster_agg", "size"),
    risk_seeking=("risk_seeking_score", "mean"),
    experience=("experience", "mean"),
    income=("income", "mean"),
    pct_crypto_asset=("any_crypto", "mean"),
    pct_gen_y=("generation", lambda s: (s == "Y").mean()),
).round(2)
profile_agg["pct_crypto_asset"] = (profile_agg["pct_crypto_asset"] * 100).round(1)
profile_agg["pct_gen_y"] = (profile_agg["pct_gen_y"] * 100).round(1)
profile_agg = profile_agg.sort_values("pct_crypto_asset", ascending=False)

# --- 2. Bootstrap stability check ---
# Resample respondents with replacement, re-run k-means (same k, same scaling fit on the resample),
# then compare the resample's labels (mapped back onto the original n respondents using which rows
# were drawn) against the original k-means labeling via ARI. A respondent can be drawn 0+ times;
# we score agreement only on rows actually included in the resample.
rng = np.random.RandomState(42)
n_boot = 500
aris = []
for b in range(n_boot):
    idx = rng.randint(0, n, size=n)
    boot_scaled = StandardScaler().fit_transform(features[idx])
    boot_km = KMeans(n_clusters=3, random_state=b, n_init=5)
    boot_labels = boot_km.fit_predict(boot_scaled)
    orig_labels_for_idx = km_labels[idx]
    aris.append(adjusted_rand_score(orig_labels_for_idx, boot_labels))
aris = np.array(aris)

results = {
    "n_total": n,
    "hierarchical_vs_kmeans": {
        "ari": round(float(ari_km_agg), 4),
        "agg_cluster_profile": profile_agg.reset_index().to_dict("records"),
    },
    "bootstrap_stability": {
        "n_bootstrap": n_boot,
        "mean_ari": round(float(aris.mean()), 4),
        "median_ari": round(float(np.median(aris)), 4),
        "sd_ari": round(float(aris.std()), 4),
        "pct_ari_above_0.5": round(float((aris > 0.5).mean() * 100, ), 1),
    },
}
with open("results/segmentation_crossval.json", "w") as f:
    json.dump(results, f, indent=2, default=str)

print(f"\nARI (k-means vs. hierarchical): {ari_km_agg:.4f}")
print("\nHierarchical cluster profile:")
print(profile_agg)
print(f"\nBootstrap ({n_boot} resamples) ARI: mean={aris.mean():.4f}, median={np.median(aris):.4f}, sd={aris.std():.4f}")
print(f"% of resamples with ARI > 0.5: {(aris > 0.5).mean()*100:.1f}%")
print("\nWritten results/segmentation_crossval.json")
