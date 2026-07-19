# Random vs Time-Aware Split Comparison (Phase 3)

**Setup.** Same feature set (`features_v1`), same four models, same 80/20 test share.
The only difference is how the test set was chosen:

- `random`: stratified random sample across all seasons (Phase 2 default).
- `time`: chronological holdout — train on the 8,446 matches up to 2025-05-18,
  test on the 2,112 matches from 2025-05-18 to 2026-05-24.

All 10 runs are logged in MLflow (experiment `baseline-models`, param `split`).

## Results

| Model | Acc (random) | Acc (time) | Log loss (random) | Log loss (time) |
|---|---|---|---|---|
| naive_baseline | 43.9% | 43.4% | 1.072 | 1.075 |
| logistic_regression | 53.0% | 51.1% | 0.988 | 1.001 |
| decision_tree | 39.3% | 40.8% | 21.90 | 21.33 |
| random_forest | 48.8% | 48.6% | 1.031 | 1.029 |
| random_forest_regularized | 52.8% | 50.8% | 0.993 | 1.002 |

## Conclusions

1. **The random split overstated both strong models by ~2 accuracy points**
   (LogReg 53.0 -> 51.1, regularized RF 52.8 -> 50.8). Features are strictly
   pre-match, so this gap is evaluation-level leakage: a randomly chosen test
   match is surrounded in the training set by matches from its own era, which
   never happens in deployment.
2. **The margin over the naive baseline shrinks but survives:** +9.1 -> +7.7
   accuracy points for LogReg, and log loss still clearly beats naive
   (1.001 vs 1.075). The model learns something real.
3. The unregularized RandomForest barely moved (48.8 -> 48.6) — not a virtue,
   it was simply worse to begin with.
4. DecisionTree remains meaningless under both regimes (log loss ~21 from
   memorized 0/1 probabilities); the split type cannot fix memorization.

## Decision

From Phase 4 onward, **all evaluation uses the time-aware split**. The random
split is retired; it exists in MLflow history only for this comparison. The
honest headline number going into calibration work is
**51.1% accuracy / 1.001 log loss** (LogReg) vs naive 43.4% / 1.075.
