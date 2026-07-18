"""Tests for src.features.elo"""
import pytest
import pandas as pd

from src.features.elo import expected_score

def test_equal_ratings_expected_half():
    assert expected_score(1500, 1500) == pytest.approx(0.5)

def test_stronger_team_expects_more_than_half():
    assert expected_score(1600, 1400) > 0.5

def test_expectations_sum_to_one():
    assert expected_score(1600, 1400) + expected_score(1400, 1600) == pytest.approx(1.0)

def test_plus_400_is_about_91_percent():
    assert expected_score(1900, 1500) == pytest.approx(10 / 11, abs=1e-9)

from src.features.elo import update_ratings


def test_home_win_transfers_points():
    new_home, new_away = update_ratings(1500, 1500, "H", 20, 0)
    assert new_home == pytest.approx(1510)
    assert new_away == pytest.approx(1490)


def test_total_rating_is_conserved():
    new_home, new_away = update_ratings(1480, 1650, "A", 20, 80)
    assert new_home + new_away == pytest.approx(1480 + 1650)


def test_upset_win_moves_more_points():
    upset_home, _ = update_ratings(1400, 1700, "H", 20, 80)    # upset win
    normal_home, _ = update_ratings(1700, 1400, "H", 20, 80)   # expected win
    assert (upset_home - 1400) > (normal_home - 1700)


def test_home_advantage_shrinks_home_win_reward():
    with_adv, _ = update_ratings(1500, 1500, "H", 20, 80)
    without_adv, _ = update_ratings(1500, 1500, "H", 20, 0)
    assert (with_adv - 1500) < (without_adv - 1500)


def test_invalid_result_raises():
    with pytest.raises(ValueError, match="Invalid result"):
        update_ratings(1500, 1500, "X", 20, 80)

from src.features.elo import add_elo_features

ELO_CFG = {"features": {"elo": {"start_rating": 1500, "k_factor": 20, "home_advantage": 0}}}


def _matches(rows) -> pd.DataFrame:
    df = pd.DataFrame(rows, columns=["Date", "league", "HomeTeam", "AwayTeam", "FTR"])
    df["Date"] = pd.to_datetime(df["Date"])
    return df


def test_first_match_uses_start_rating():
    out = add_elo_features(_matches([("2024-08-01", "lig", "A", "B", "H")]), ELO_CFG)
    assert out.iloc[0]["home_elo"] == 1500
    assert out.iloc[0]["away_elo"] == 1500


def test_second_match_sees_updated_ratings():
    out = add_elo_features(_matches([
        ("2024-08-01", "lig", "A", "B", "H"),
        ("2024-08-08", "lig", "B", "A", "H"),
    ]), ELO_CFG)
    assert out.iloc[1]["home_elo"] == 1490   # B lost the first match
    assert out.iloc[1]["away_elo"] == 1510   # A won it


def test_leagues_are_isolated():
    out = add_elo_features(_matches([
        ("2024-08-01", "lig1", "A", "B", "H"),
        ("2024-08-08", "lig2", "A", "B", "A"),
    ]), ELO_CFG)
    assert out.iloc[1]["home_elo"] == 1500   # A in lig2 carries no points from lig1


def test_unsorted_input_is_sorted_by_date():
    out = add_elo_features(_matches([
        ("2024-08-08", "lig", "B", "A", "H"),   # later match listed first
        ("2024-08-01", "lig", "A", "B", "H"),
    ]), ELO_CFG)
    assert out.iloc[0]["HomeTeam"] == "A"       # earlier match must come first
    assert out.iloc[0]["home_elo"] == 1500
