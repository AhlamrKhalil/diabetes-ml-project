"""Preprocessing pipelines fitted only on training data."""

from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from src.ml.constants import RANDOM_STATE


def build_imputer() -> SimpleImputer:
    """
    Median imputation is robust to skewed clinical measurements and outliers.

    The imputer is always placed inside a sklearn Pipeline so it is fitted on
    each training fold only, avoiding leakage from validation or test data.
    """
    return SimpleImputer(strategy="median")


def build_logistic_regression_pipeline(estimator) -> Pipeline:
    """
    Logistic Regression benefits from feature scaling.

    Coefficients are penalised equally across features only when inputs are on
    a comparable scale. Without scaling, high-magnitude features dominate the
    learned weights and optimisation can be slower or less stable.
    """
    return Pipeline(
        steps=[
            ("imputer", build_imputer()),
            ("scaler", StandardScaler()),
            ("classifier", estimator),
        ]
    )


def build_tree_pipeline(estimator) -> Pipeline:
    """
    Tree-based models do not require scaling.

    Decision trees and random forests split on individual feature thresholds.
    Monotonic transformations such as standardisation do not change the split
    structure, so scaling adds complexity without improving these models.
    """
    return Pipeline(
        steps=[
            ("imputer", build_imputer()),
            ("classifier", estimator),
        ]
    )


def default_classifier_kwargs() -> dict:
    """Shared reproducibility settings for all classifiers."""
    return {"random_state": RANDOM_STATE}
