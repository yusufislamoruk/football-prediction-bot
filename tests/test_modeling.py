"""Tests for src.modeling.prepare."""
import numpy as np
import pandas as pd
import pytest

from src.modeling.prepare import (
    FEATURE_COLS,
    H2H_NEUTRAL_RATE,
    prepare_matrix,
    split_train_test,
)


def _matrix_df(n: int = 8) -> pd.DataFrame:
    df = pd.DataFrame(0.0, index=range(n), columns=FEATURE_COLS)
    df["FTR"] = ["H", "D", "A", "H"] * (n // 4)
    return df


def test_form_nan_rows_are_dropped():
    df = _matrix_df()
    df.loc[0, "home_form_points"] = np.nan
    X, y = prepare_matrix(df)
    assert len(X) == len(df) - 1
    assert len(X) == len(y)


def test_h2h_nan_gets_neutral_fill():
    df = _matrix_df()
    df.loc[1, "h2h_home_win_rate"] = np.nan
    df.loc[1, "h2h_draw_rate"] = np.nan
    X, _ = prepare_matrix(df)
    assert X.loc[1, "h2h_home_win_rate"] == H2H_NEUTRAL_RATE
    assert X.loc[1, "h2h_draw_rate"] == H2H_NEUTRAL_RATE


def test_split_respects_test_size():
    X, y = prepare_matrix(_matrix_df(20))
    cfg = {"model": {"test_size": 0.25, "random_state": 42}}
    X_train, X_test, y_train, y_test = split_train_test(X, y, cfg)
    assert len(X_test) == 5
    assert len(X_train) == 15

from src.modeling.evaluate import evaluate_probabilities, naive_baseline_metrics


def test_perfect_predictions_score_perfectly():
    y = pd.Series(["H", "A"])
    proba = np.array([[0.0, 0.0, 1.0], [1.0, 0.0, 0.0]])  # columns: A, D, H
    m = evaluate_probabilities(y, proba, ["A", "D", "H"])
    assert m["accuracy"] == 1.0
    assert m["log_loss"] < 1e-6


def test_naive_baseline_predicts_majority_class():
    y_train = pd.Series(["H", "H", "H", "D", "A"])
    y_test = pd.Series(["H", "A", "H", "D"])
    m = naive_baseline_metrics(y_train, y_test)
    assert m["accuracy"] == 0.5  # baseline says "H" every time; 2 of 4 are H

from  src.modeling.train import build_model

def test_build_model_unknown_name_raises():
    with pytest.raises(ValueError, match="Unknown model name"):
        build_model("neural_net", 42)

def test_trained_model_outputs_valid_probabilities():
    X, y = prepare_matrix(_matrix_df(20))
    model = build_model("decision_tree", 42)
    model.fit(X, y)
    proba = model.predict_proba(X)
    assert proba.shape == (len(X), 3)   # one column per class
    assert np.allclose(proba.sum(axis=1), 1.0)  # rows are probability distributions
    