"""
Customer segmentation: cluster respondents by risk attitude, crypto experience and
income, then profile each cluster's openness to crypto as an investment asset.
Uses dotaznik1 (has both the risk-attitude battery and the asset-preference question).
"""
import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import json

RAW_DIR = "raw_data"  # dotaznik1.csv, local copy, not in the repository
RISK_ITEMS = list(range(7, 14))  # 7 Likert items, 1-9 scale, mixed direction
# Items 8 (avoid risk), 9 (no health risk), 11 (dislike uncertainty), 13 (sees self as risk-averse)
# point toward risk-AVERSION; items 7? (safety first is ambiguous), 10 (risk regularly), 12 (risk as challenge)
# point toward risk-SEEKING. Reverse-code the risk-averse items so a higher composite = more risk-seeking.
RISK_SEEKING_DIRECT = [10, 12]  # 0-indexed cols: "Riskuji pravidelne", "Obvykle povazuji rizika za vyzvu"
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

# valid respondents: all risk items in 1-9, income/experience answered, asset block answered
risk_cols = [f"risk_{i}" for i in RISK_ITEMS]
asset_cols = [c for c in out.columns if c.startswith("asset_")]
mask = (
    out[risk_cols].apply(lambda s: s.between(1, 9)).all(axis=1)
    & out["income"].between(1, 7)
    & out["experience"].between(1, 7)
    & out[asset_cols].apply(lambda s: s.isin([0, 1])).all(axis=1)
)
d = out[mask].copy()
print("Valid respondents for segmentation:", len(d))

# risk-seeking composite: direct items as-is, averse items reverse-coded (10 - x on a 1-9 scale -> 1-9 reversed)
d["risk_seeking_score"] = (
    d[[f"risk_{i}" for i in RISK_SEEKING_DIRECT]].mean(axis=1)
    + (10 - d[[f"risk_{i}" for i in RISK_AVERSE_DIRECT]]).mean(axis=1)
) / 2
d["any_crypto"] = (d["asset_bitcoin"] + d["asset_ethereum"] + d["asset_other_crypto"] > 0).astype(int)

features = d[["risk_seeking_score", "experience", "income"]]
scaled = StandardScaler().fit_transform(features)
km = KMeans(n_clusters=3, random_state=42, n_init=10)
d["cluster"] = km.fit_predict(scaled)

profile = d.groupby("cluster").agg(
    n=("cluster", "size"),
    risk_seeking=("risk_seeking_score", "mean"),
    experience=("experience", "mean"),
    income=("income", "mean"),
    pct_crypto_asset=("any_crypto", "mean"),
    pct_gen_y=("generation", lambda s: (s == "Y").mean()),
).round(2)
profile["pct_crypto_asset"] = (profile["pct_crypto_asset"] * 100).round(1)
profile["pct_gen_y"] = (profile["pct_gen_y"] * 100).round(1)
print(profile.sort_values("pct_crypto_asset", ascending=False))

with open("results/segmentation.json", "w") as f:
    json.dump({"n_total": len(d), "clusters": profile.reset_index().to_dict("records")}, f, indent=2, default=str)
print("\nWritten results/segmentation.json")
