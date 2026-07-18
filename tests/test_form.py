"""Tests for src.features.form."""
import pandas as pd

from src.features.form import add_form_features


def _matches(rows) -> pd.DataFrame:
    df = pd.DataFrame(
        rows, columns=["Date", "league", "HomeTeam", "AwayTeam", "FTHG", "FTAG", "FTR"]
    )
    df["Date"] = pd.to_datetime(df["Date"])
    return df


def test_first_match_has_no_form():
    out = add_form_features(_matches([("2024-08-01", "lig", "A", "B", 2, 0, "H")]), window=5)
    assert pd.isna(out.iloc[0]["home_form_points"])
    assert pd.isna(out.iloc[0]["away_form_points"])


def test_form_averages_prior_matches_only():
    out = add_form_features(_matches([
        ("2024-08-01", "lig", "A", "B", 2, 0, "H"),   # A: galibiyet (3p, 2-0)
        ("2024-08-08", "lig", "C", "A", 1, 1, "D"),   # A: beraberlik (1p, 1-1)
        ("2024-08-15", "lig", "A", "C", 0, 5, "A"),   # A'nın formu = önceki 2 maç
    ]), window=5)
    third = out.iloc[2]
    assert third["home_form_points"] == 2.0        # (3+1)/2 — 0-5'lik hezimet dahil değil
    assert third["home_form_goals_for"] == 1.5     # (2+1)/2
    assert third["home_form_goals_against"] == 0.5 # (0+1)/2


def test_window_drops_old_matches():
    out = add_form_features(_matches([
        ("2024-08-01", "lig", "A", "B", 3, 0, "H"),   # A: galibiyet
        ("2024-08-08", "lig", "A", "B", 0, 1, "A"),   # A: mağlubiyet
        ("2024-08-15", "lig", "A", "B", 0, 0, "D"),
    ]), window=1)
    assert out.iloc[2]["home_form_points"] == 0.0   # pencere=1: sadece mağlubiyet görünür
