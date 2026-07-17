"""Tests for src.data.clean"""
import pandas as pd
import pytest

from src.data.clean import clean_league_csv

KEEP = ["Date","HomeTeam","AwayTeam","FTHG","FTAG","FTR"]

SAMPLE_CSV = (
    "Date,HomeTeam,AwayTeam,FTHG,FTAG,FTR,Referee\n"
    "09/08/2024,Galatasaray,Rizespor,2,0,H,A Ref\n"
    "10/08/2024,Besiktas,Trabzonspor,1,1,D,B Ref\n"
    ",,,,,,\n"
)

@pytest.fixture
def sample_csv(tmp_path):
    """Write a tiny fake raw CSV and return its path."""
    path = tmp_path / "T1_test.csv"
    path.write_text(SAMPLE_CSV, encoding="utf-8")
    return str(path)

def test_keeps_only_requested_columns_plus_labels(sample_csv):
    df = clean_league_csv(sample_csv, "super_lig", "2024-25", KEEP)
    assert list(df.columns) == KEEP + ["league", "season"]

def test_date_parsed_and_labels_added(sample_csv):
    df = clean_league_csv(sample_csv, "super_lig", "2024-25", KEEP)
    assert pd.api.types.is_datetime64_any_dtype(df["Date"])
    assert (df["league"] == "super_lig").all()
    assert (df["season"] == "2024-25").all()

def test_empty_rows_are_dropped(sample_csv):
    df = clean_league_csv(sample_csv, "super_lig", "2024-25", KEEP)
    assert len(df) == 2

def test_missing_column_raises(sample_csv):
    with pytest.raises(ValueError, match="missing expected columns"):
        clean_league_csv(sample_csv, "super_lig", "2024-25", KEEP + ["B365H"])