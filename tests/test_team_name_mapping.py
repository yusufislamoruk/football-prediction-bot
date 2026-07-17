"""Tests for src.data.team_name_mapping."""
import pytest

from src.data.merge import merge_all_leagues
from src.data.team_name_mapping import TEAM_NAME_MAP, normalize_team
from src.utils.config import load_config


def test_known_name_is_normalized():
    assert normalize_team("Buyuksehyr") == "İstanbul Başakşehir"


def test_unknown_name_raises():
    with pytest.raises(ValueError, match="Unmapped team name"):
        normalize_team("Fake Team FC")


def test_every_raw_team_is_mapped():
    df = merge_all_leagues(load_config())
    all_teams = set(df["HomeTeam"]) | set(df["AwayTeam"])
    unmapped = sorted(all_teams - set(TEAM_NAME_MAP))
    assert not unmapped, f"Unmapped teams: {unmapped}"
