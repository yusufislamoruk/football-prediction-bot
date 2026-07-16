import pandas as pd
from src.utils.logger import get_logger

logger = get_logger(__name__)

def clean_league_csv(path: str, league: str, season: str, keep_columns: list[str]) -> pd.DataFrame:
    """Load one raw season CSV and return a cleaned DataFrame.

    Args:
        path: Path to the raw CSV file.
        league: League name, e.g. "super_lig".
        Season: Season label, e.g. "2024-25".
        keep_columns: Column names to keep from the raw file.
    
    Returns:
        DataFrame with only the kept columns, parsed dates, and added 'league' and 'season' columns.
    
    Raises:
        ValueError: If any expected column is missing from the file.
    """
    df = pd.read_csv(path)
    df = df.dropna(how='all') # site files sometimes contain fully empty rows

    missing = [c for c in keep_columns if c not in df.columns]
    if missing:
        raise ValueError(f"{path}: missing expected columns: {missing}")
    
    df = df[keep_columns].copy()
    df["Date"] = pd.to_datetime(df["Date"], format="%d/%m/%Y")
    df["league"] = league
    df["season"] = season

    logger.info("Cleaned %s: %d matches", path, len(df))
    return df