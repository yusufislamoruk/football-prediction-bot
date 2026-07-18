"""Leakage tests: no feature may use information from its own or later matches.

This is the most important test file in the project.
Technique: build features, then alter the result of ONE match and rebuild.
Features of that match and of all earlier matches must stay identical;only later matches are allowed to react."""
import pandas as pd

from src.features.build_features import build_features

CFG = {
    "features": {
        "elo": {"start_rating": 1500, "k_factor": 20, "home_advantage": 80},
        "form": {"window": 5},
    }
}

FEATURE_COLS = [
    "home_elo", "away_elo", "elo_diff", 
    "home_form_points", "home_form_goals_for", "home_form_goals_against",
    "away_form_points", "away_form_goals_for", "away_form_goals_against",
    "h2h_matches","h2h_home_win_rate", "h2h_draw_rate",
]

FLIP_IDX = 2 # the match whose result we alter

def _base_matches() -> pd.DataFrame:
    rows = [
        ("2024-08-01", "lig", "A", "B", 2, 0, "H"),
        ("2024-08-08", "lig", "C", "D", 1, 1, "D"),
        ("2024-08-15", "lig", "A", "C", 3, 1, "H"),   # <- gets flipped
        ("2024-08-22", "lig", "B", "D", 0, 2, "A"),
        ("2024-08-29", "lig", "C", "A", 2, 2, "D"),
        ("2024-09-05", "lig", "A", "D", 1, 0, "H"),
    ]
    df = pd.DataFrame(
        rows, columns=["Date", "league", "HomeTeam", "AwayTeam", "FTHG", "FTAG", "FTR"]
    )
    df["Date"] = pd.to_datetime(df["Date"])
    return df

def _flipped_matches() -> pd.DataFrame:
    df = _base_matches()
    df.loc[FLIP_IDX, ["FTHG", "FTAG", "FTR"]] = [0, 4, "A"]  # 3-1 home win -> 0-4 away win
    return df

def _features(df: pd.DataFrame) -> pd.DataFrame:
    return build_features(df, CFG)[FEATURE_COLS]


def test_own_features_ignore_own_result():
    base = _features(_base_matches())
    flipped = _features(_flipped_matches())
    pd.testing.assert_series_equal(base.iloc[FLIP_IDX], flipped.iloc[FLIP_IDX])


def test_earlier_features_ignore_later_results():
    base = _features(_base_matches())
    flipped = _features(_flipped_matches())
    pd.testing.assert_frame_equal(base.iloc[:FLIP_IDX], flipped.iloc[:FLIP_IDX])


def test_later_features_do_react():
    # Sanity check that the flip has power: if later matches also stayed
    # identical, these tests would prove nothing.
    base = _features(_base_matches())
    flipped = _features(_flipped_matches())
    assert not base.iloc[FLIP_IDX + 1:].equals(flipped.iloc[FLIP_IDX + 1:])