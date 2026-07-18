"""Model evaluation metrics."""
import numpy as np
from sklearn.metrics import accuracy_score, log_loss

def evaluate_probabilities(y_true, proba, classes) -> dict:
    """Compute accuracy and log loss from predicted class probabilities.
    
    Args:
        y_true: True labels (H/D/A).
        proba: Array of shape (n_samples, n_classes) with probabilities.
        classes: Class labels in the same column order as proba.
        
    Returns:
        Dict with "accuracy" and "log_loss".
    """
    classes = np.asarray(classes)
    pred = classes[np.argmax(proba, axis=1)]
    return {
        "accuracy": accuracy_score(y_true,pred),
        "log_loss": log_loss(y_true,proba, labels=classes),
    }

def naive_baseline_metrics(y_train, y_test) -> dict:
    """Metrics for the no-skill baseline every model must beat.
    
    Predicts the training set's class frequencies as probabilities for every match - which makes its argmax prediction "always the most common outcome" (home win, in football).
    
    Args:
        y_train: Training labels, used only to measure class frequencies.
        y_test: Test labels to evaluate against.
    
    Returns:
        Dict with "accuracy" and "log_loss" of the baseline.
    """
    classes = np.unique(y_train)
    freqs = np.array([(y_train == c).mean() for c in classes])
    proba = np.tile(freqs, (len(y_test), 1))
    return evaluate_probabilities(y_test, proba, classes)