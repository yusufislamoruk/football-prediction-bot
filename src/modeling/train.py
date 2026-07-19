"""Trains baseline models and logs every run to MLflow."""
import mlflow
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

from src.modeling.evaluate import evaluate_probabilities, naive_baseline_metrics
from src.modeling.prepare import (
    FEATURE_COLS,
    load_feature_set,
    prepare_matrix,
    split_train_test,
)
from src.utils.config import load_config
from src.utils.logger import get_logger
from src.validation.time_split import split_train_test_by_time

logger = get_logger(__name__)

EXPERIMENT_NAME = "baseline-models"
MODEL_NAMES = ["logistic_regression", "decision_tree", "random_forest","random_forest_regularized"]

def build_model(name: str, random_state: int):
    """Return an untrained model by registry name.

    Args:
        name: One of MODEL_NAMES.
        random_state: Seed for reproducibility.
    Returns:
        An unfitted sklearn estimator (or pipeline).

    Raises:
        ValueError: If the name is not in the registry.
    """
    if name == "logistic_regression":
        return make_pipeline(
            StandardScaler(),
            LogisticRegression(max_iter=1000,random_state=random_state)
        )
    if name == "decision_tree":
        return DecisionTreeClassifier(random_state=random_state)
    if name == "random_forest":
        return RandomForestClassifier(random_state=random_state)
    if name == "random_forest_regularized":
        return RandomForestClassifier(min_samples_leaf=50, random_state=random_state)
    raise ValueError(f"Unknown model name: {name!r}")

def train_and_log(name, X_train, X_test, y_train, y_test, config, split_name) -> dict:
    """Train one model, evaluate on the test set, log the run to MLflow.

    Args:
        split_name: How the train/test split was made ("random" or "time");
            logged as a param so the two evaluation regimes stay comparable.

    Returns:
        The evaluation metrics dict.
    """
    model = build_model(name, config["model"]["random_state"])
    model.fit(X_train,y_train)
    proba = model.predict_proba(X_test)
    metrics = evaluate_probabilities(y_test, proba, model.classes_)

    with mlflow.start_run(run_name=f"{name}_{split_name}"):
        mlflow.log_params({
            "model": name,
            "features": ",".join(FEATURE_COLS),
            "n_train": len(X_train),
            "test_size": config["model"]["test_size"],
            "random_state": config["model"]["random_state"],
            "split": split_name,
        })
        mlflow.log_metrics(metrics)
    logger.info("%s (%s): %s", name, split_name, metrics)
    return metrics

def main() -> None:
    """Evaluate the naive baseline and all models under both split regimes."""
    config = load_config()
    df = load_feature_set(config)
    X, y = prepare_matrix(df)
    dates = df.loc[X.index, "Date"]

    splits = {
        "random": split_train_test(X, y, config),
        "time": split_train_test_by_time(X, y, dates, config["model"]["test_size"]),
    }

    mlflow.set_experiment(EXPERIMENT_NAME)
    for split_name, (X_train, X_test, y_train, y_test) in splits.items():
        baseline = naive_baseline_metrics(y_train, y_test)
        with mlflow.start_run(run_name=f"naive_baseline_{split_name}"):
            mlflow.log_params({"model": "naive_baseline", "split": split_name})
            mlflow.log_metrics(baseline)
        logger.info("naive_baseline (%s): %s", split_name, baseline)

        for name in MODEL_NAMES:
            train_and_log(name, X_train, X_test, y_train, y_test, config, split_name)

if __name__ == "__main__":
    main()
