"""Tests for src.modeling.prepare."""
import numpy as np
import pandas as pd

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
