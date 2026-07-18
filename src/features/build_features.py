"""Builds the model-ready feature set from the processed match data."""
from pathlib import Path

import pandas as pd

from src.features.elo import add_elo_features
from src.features.form import add_form_features
from src.features.head_to_head import add_h2h_features
from src.utils.config import load_config
from src.utils.logger import get_logger

logger = get_logger(__name__)

FEATURE_SET_VERSION = "v1"

def build_features(df: pd.DataFrame, config: dict) -> pd.DataFrame:
    """Apply all feature builders (ELO, form, head-to-head) to match data.
    
    Args:
        df: Cleaned match DataFrame (all leagues merged).
        config: Project configuration.
    
    Returns:
        DataFrame with all pre-match feature columns added.
    """
    df = add_elo_features(df,config)
    df = add_form_features(df, config["features"]["form"]["window"])
    df = add_h2h_features(df)
    return df

def main() -> None:
    """Build the feature set and sace it under data/features/."""
    config = load_config()
    df = pd.read_csv(
        Path(config["data"]["processed_dir"]) / "all_matches.csv", parse_dates=["Date"],
    )
    df = build_features(df, config)

    out_dir = Path(config["data"]["features_dir"])
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"features_{FEATURE_SET_VERSION}.csv"
    df.to_csv(out_path, index=False)
    logger.info("Saved %s (%d rows, %d columns)", out_path, len(df), df.shape[1])

if __name__ == "__main__":
    main()