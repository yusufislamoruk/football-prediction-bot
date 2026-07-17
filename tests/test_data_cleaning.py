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

from src.data.merge import merge_all_leagues

MINI_CSV_X = (
    "Date,HomeTeam,AwayTeam,FTHG,FTAG,FTR\n"
    "10/08/2024,TeamA,TeamB,1,0,H\n"
)
MINI_CSV_Y = (
    "Date,HomeTeam,AwayTeam,FTHG,FTAG,FTR\n"
    "09/08/2024,TeamC,TeamD,0,2,A\n"
)

def _mini_config(raw_dir: str) -> dict:
    """Config dict pointing at a temporary raw data folder."""
    return {
        "data": {
            "raw_dir": raw_dir,
            "leagues": {"liga_x": "X1","liga_y": "Y1"},
            "raw_keep_columns": ["Date","HomeTeam","AwayTeam","FTHG","FTAG","FTR"],
        }
    }

def test_merge_combines_leagues_sorted_by_date(tmp_path):
    (tmp_path / "liga_x").mkdir()
    (tmp_path / "liga_y").mkdir()
    (tmp_path / "liga_x" / "X1_2024-25.csv").write_text(MINI_CSV_X, encoding="utf-8")
    (tmp_path / "liga_y" / "Y1_2024-25.csv").write_text(MINI_CSV_Y, encoding="utf-8")

    df = merge_all_leagues(_mini_config(str(tmp_path)))

    assert len(df) == 2
    assert df.iloc[0]["HomeTeam"] == "TeamC" # earlier date must come first
    assert set(df["season"]) == {"2024-25"} # parsed from the filename
    assert set(df["league"]) == {"liga_x", "liga_y"}

def test_merge_empty_league_folder_raises(tmp_path):
    (tmp_path / "liga_x").mkdir() # folder exists but contains no CSV
    cfg = _mini_config(str(tmp_path))
    cfg["data"]["leagues"] = {"liga_x": "X1"}

    with pytest.raises(FileNotFoundError):
        merge_all_leagues(cfg)