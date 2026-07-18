"""Exploration: preview model probabilities for the season's final week.

Trains on everything before the last 7 days of data, then prints the
model's H/D/A percentages for the final Süper Lig matches next to what
actually happened. Not production code — exploration only.
"""
import pandas as pd

from src.modeling.prepare import FEATURE_COLS, load_feature_set, prepare_matrix
from src.modeling.train import build_model
from src.utils.config import load_config

config = load_config()
df = load_feature_set(config)

X, y = prepare_matrix(df)
meta = df.loc[X.index, ["Date", "league", "HomeTeam", "AwayTeam", "FTR"]]

cutoff = meta["Date"].max() - pd.Timedelta(days=7)
train_mask = meta["Date"] < cutoff
test_mask = (meta["Date"] >= cutoff) & (meta["league"] == "super_lig")

model = build_model("logistic_regression", config["model"]["random_state"])
model.fit(X[train_mask], y[train_mask])
proba = model.predict_proba(X[test_mask])

for (_, row), p in zip(meta[test_mask].iterrows(), proba):
    probs = dict(zip(model.classes_, p))
    print(
        f"{row['Date'].date()}  {row['HomeTeam']} - {row['AwayTeam']}:  "
        f"H {probs['H']:.1%} / D {probs['D']:.1%} / A {probs['A']:.1%}"
        f"   (actual: {row['FTR']})"
    )
