"""Merge all leagues' cleaned season CSVs into one processed dataset."""
from pathlib import Path

import pandas as pd

from src.data.clean import clean_league_csv
from src.utils.config import load_config
from src.utils.logger import get_logger

logger = get_logger(__name__)

def merge_all_leagues(config: dict) -> pd.DataFrame:
    """Clean every raw season CSV of every league and combine them.
    
    Args:
        config: Project configuration dictionary.
        
    Returns:
        One DataFrame containing all leagues and seasons, sorted by date.
    
    Raises:
        FileNotFoundError: If a league folder contains no CSV files.
    """
    raw_dir = Path(config["data"]["raw_dir"])
    keep = config["data"]["raw_keep_columns"]

    frames = []
    for league in config["data"]["leagues"]:
        files = sorted((raw_dir / league).glob("*.csv"))
        if not files:
            raise FileNotFoundError(f"No CSV files found in {raw_dir / league}")
        for path in files:
            season = path.stem.split("_")[1] # "T1_2024-25" -> "2024-25"
            frames.append(clean_league_csv(str(path), league, season, keep))

    df = pd.concat(frames, ignore_index=True)
    df = df.sort_values("Date").reset_index(drop=True)
    logger.info("Merged into %d matches total", len(df))
    return df

def main() -> None:
    """Build and sace data/processed/all_matches.csv"""
    config = load_config()
    df = merge_all_leagues(config)

    out_dir = Path(config["data"]["processed_dir"])
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "all_matches.csv"
    df.to_csv(out_path, index=False)
    logger.info("Saved %s (%d rows)", out_path, len(df))

if __name__ == "__main__":
    main()