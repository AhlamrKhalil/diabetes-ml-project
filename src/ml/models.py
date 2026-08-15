"""Model definitions and pipeline construction."""

from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.tree import DecisionTreeClassifier

from src.ml.constants import RANDOM_STATE
from src.ml.preprocessing import (
    build_logistic_regression_pipeline,
    build_tree_pipeline,
    default_classifier_kwargs,
)


def get_model_pipelines() -> dict[str, Pipeline]:
    """
    Return candidate pipelines for model comparison.

    Each pipeline bundles preprocessing with its classifier so inference applies
    the exact same transformations used during training.
    """
    kwargs = default_classifier_kwargs()

    return {
        "logistic_regression": build_logistic_regression_pipeline(
            LogisticRegression(max_iter=1000, random_state=RANDOM_STATE)
        ),
        "decision_tree": build_tree_pipeline(
            DecisionTreeClassifier(random_state=RANDOM_STATE)
        ),
        "random_forest": build_tree_pipeline(
            RandomForestClassifier(
                n_estimators=100,
                random_state=RANDOM_STATE,
            )
        ),
    }


def get_model_trade_offs() -> dict[str, str]:
    """Interview-ready summary of model trade-offs on tabular health data."""
    return {
        "logistic_regression": (
            "Linear, interpretable baseline. Fast to train and easy to explain. "
            "May underfit non-linear relationships but often generalises well."
        ),
        "decision_tree": (
            "Highly interpretable via split rules. Can overfit without depth "
            "constraints, especially on small datasets."
        ),
        "random_forest": (
            "Often strong accuracy by averaging many trees, but less interpretable "
            "and more complex. Risk of overfitting if not compared against simpler "
            "baselines."
        ),
    }
