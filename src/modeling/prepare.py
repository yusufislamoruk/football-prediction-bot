"""Prepares the versioned feature set for model training."""
from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split

from src.utils.logger import get_logger

logger = get_logger(__name__)

FEATURE_COLS = [
    "home_elo", "away_elo", "elo_diff",
    "home_form_points", "home_form_goals_for", "home_form_goals_against",
    "away_form_points", "away_form_goals_for", "away_form_goals_against",
    "h2h_matches", "h2h_home_win_rate", "h2h_draw_rate",
]
TARGET_COL = "FTR"
FORM_COLS = [c for c in FEATURE_COLS if "form" in c]
H2H_RATE_COLS = ["h2h_home_win_rate", "h2h_draw_rate"]
H2H_NEUTRAL_RATE = 1 / 3

def load_feature_set(config: dict, version: str = "v1") -> pd.DataFrame:
    """Load the versioned feature CSV as a DataFrame.
    
    Args:
        config: Project configuration.
        version: Feature set version label, e.g. "v1".
    
    Returns:
        The feature DataFrame with parsed dates.
    """
    path = Path(config["data"]["features_dir"]) / f"features_{version}.csv"
    return pd.read_csv(path, parse_dates=["Date"])

def prepare_matrix(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    """Return the model-ready (X,y) pair.
    
    Rows with missing form (a team's first matches) are dropped.Missing head-to-head rates (pairs that never met) are filled with the uniform prior 1/3; h2h_matches stays 0 on those rows, so the model can discount the neutral fill (missing-indicator pattern).
    
    Args:
        df: Feature DataFrame from load_feature_set
    
    Returns:
        Tuple of (X features DataFrame, y target Series).
    """
    before = len(df)
    df = df.dropna(subset=FORM_COLS).copy()
    df[H2H_RATE_COLS] = df[H2H_RATE_COLS].fillna(H2H_NEUTRAL_RATE)
    logger.info(
        "Prepared matrix: dropped %d form-NaN rows, %d remain"
    , before - len(df), len(df))
    return df[FEATURE_COLS], df[TARGET_COL]

def split_train_test(
        X: pd.DataFrame, y: pd.Series, config: dict
) -> tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
    """Random stratified train/test split.
    
    Deliberately random for Phase 2 - Phase 3 replaces this with a time-aware split and measures the difference.
    
    Returns:
        (X_train, X_test, y_train, y_test)
    """
    return train_test_split(
        X,y,
        test_size=config["model"]["test_size"],
        random_state=config["model"]["random_state"],
        stratify=y,
    )