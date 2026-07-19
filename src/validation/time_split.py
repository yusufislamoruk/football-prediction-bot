"""Time-aware train/test splitting: evaluate the way the bot will run (past -> future)."""
import pandas as pd

from src.utils.logger import get_logger

logger = get_logger(__name__)

def split_train_test_by_time(
        X: pd.DataFrame, y: pd.Series, dates: pd.Series, test_size: float
) -> tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
    """Chronological holdout split: train on the past, test on the future.

    Rows are ordered by date and the final test_size fraction becomes the
    test set, so no training match was played after any test match.
    Matches sharing the boundary date may land on both sides; this is safe
    because every feature is strictly pre-match.

    Args:
        X: Feature matrix.
        y: Target series, index-aligned with X.
        dates: Match dates, index-aligned with X.
        test_size: Fraction of rows (0-1) reserved for the test set.

    Returns:
        (X_train, X_test, y_train, y_test)

    Raises:
        ValueError: If test_size is not strictly between 0 and 1.
    """
    if not 0 < test_size < 1:
        raise ValueError(f"test_size must be in (0, 1 ), got {test_size}")
    order = dates.sort_values(kind='stable').index
    n_test = int(round(len(order) * test_size))
    train_idx , test_idx = order[:-n_test], order[-n_test:]
    logger.info(
        "Time split: %d train rows until %s, %d test rows from %s",
        len(train_idx), dates.loc[train_idx].max().date(),
        len(test_idx), dates.loc[test_idx].min().date(),
    )
    return X.loc[train_idx], X.loc[test_idx], y.loc[train_idx], y.loc[test_idx]