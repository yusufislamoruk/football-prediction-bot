"""Tests for src.features.head_to_head."""
import pandas as pd

from src.features.head_to_head import add_h2h_features


def _matches(rows) -> pd.DataFrame:
    df = pd.DataFrame(rows, columns=["Date", "league", "HomeTeam", "AwayTeam", "FTR"])
    df["Date"] = pd.to_datetime(df["Date"])
    return df


def test_first_meeting_has_no_history():
    out = add_h2h_features(_matches([("2024-08-01", "lig", "A", "B", "H")]))
    assert out.iloc[0]["h2h_matches"] == 0
    assert pd.isna(out.iloc[0]["h2h_home_win_rate"])


def test_history_is_shared_across_venues():
    out = add_h2h_features(_matches([
        ("2024-08-01", "lig", "A", "B", "H"),   # A won at home
        ("2024-09-01", "lig", "B", "A", "D"),   # return leg at B's home
        ("2025-08-01", "lig", "A", "B", "A"),   # third meeting
    ]))
    second = out.iloc[1]
    assert second["h2h_matches"] == 1
    assert second["h2h_home_win_rate"] == 0.0   # home side B lost the first meeting
    third = out.iloc[2]
    assert third["h2h_matches"] == 2
    assert third["h2h_home_win_rate"] == 0.5    # A: 1 win out of 2 meetings
    assert third["h2h_draw_rate"] == 0.5


def test_different_league_pairs_are_isolated():
    out = add_h2h_features(_matches([
        ("2024-08-01", "lig1", "A", "B", "H"),
        ("2024-09-01", "lig2", "A", "B", "H"),
    ]))
    assert out.iloc[1]["h2h_matches"] == 0      # A-B pair in lig2 has its own history
