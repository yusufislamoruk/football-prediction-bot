"""Tests for src.features.elo"""
import pytest

from src.features.elo import expected_score

def test_equal_ratings_expected_half():
    assert expected_score(1500, 1500) == pytest.approx(0.5)

def test_stronger_team_expects_more_than_half():
    assert expected_score(1600, 1400) > 0.5

def test_expectations_sum_to_one():
    assert expected_score(1600, 1400) + expected_score(1400, 1600) == pytest.approx(1.0)

def test_plus_400_is_about_91_percent():
    assert expected_score(1900, 1500) == pytest.approx(10 / 11, abs=1e-9)