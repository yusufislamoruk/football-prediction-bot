"""Tests for the chronological holdout split."""
import pandas as pd
import pytest

from src.validation.time_split import split_train_test_by_time

def _toy_data():
    """Return (X, y, dates) with 10 rows whose dates are deliberately shuffled."""
    dates = pd.Series(pd.to_datetime([
        "2024-01-05", "2024-01-01", "2024-01-09", "2024-01-03", "2024-01-07",
        "2024-01-02", "2024-01-10", "2024-01-04", "2024-01-08", "2024-01-06",
    ]))
    X = pd.DataFrame({"feat": range(10)})
    y = pd.Series(list("HDAHDAHDAH"), name="FTR")
    return X, y, dates

def test_no_training_match_after_any_test_match():
    # The core honesty guarantee: train strictly in the past of the test set.
    X, y, dates = _toy_data()
    X_train, X_test, _, _ = split_train_test_by_time(X, y, dates, test_size=0.2)
    assert dates.loc[X_train.index].max() <= dates.loc[X_test.index].min()

def test_split_sizes_and_disjoint_indices():
    X, y, dates = _toy_data()
    X_train, X_test, y_train, y_test = split_train_test_by_time(X, y, dates, test_size=0.2)
    assert len(X_train) == 8 and len(X_test) == 2
    assert len(y_train) == 8 and len(y_test) == 2
    # No row may appear on both sides, and none may be lost.
    assert set(X_train.index).isdisjoint(X_test.index)
    assert set(X_train.index) | set(X_test.index) == set(X.index)

def test_test_set_holds_the_latest_dates():
    # Row order is shuffled, so this only passes if the split sorts by date.
    X, y, dates = _toy_data()
    _, X_test, _, _ = split_train_test_by_time(X, y, dates, test_size=0.2)
    expected = {pd.Timestamp("2024-01-09"), pd.Timestamp("2024-01-10")}
    assert set(dates.loc[X_test.index]) == expected

def test_invalid_test_size_raises():
    X, y, dates = _toy_data()
    for bad in (0, 1, 1.5):
        with pytest.raises(ValueError):
            split_train_test_by_time(X, y, dates, test_size=bad)
