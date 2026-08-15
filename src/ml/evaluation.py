"""Model evaluation and selection utilities."""

from dataclasses import dataclass

import numpy as np
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import cross_validate, StratifiedKFold, train_test_split
from sklearn.pipeline import Pipeline

from src.ml.constants import (
    CV_FOLDS,
    F1_SELECTION_TOLERANCE,
    MODEL_SIMPLICITY_ORDER,
    RANDOM_STATE,
    TEST_SIZE,
)
from src.ml.models import get_model_trade_offs


@dataclass
class CrossValidationResult:
    model_name: str
    mean_accuracy: float
    mean_precision: float
    mean_recall: float
    mean_f1: float
    mean_roc_auc: float
    std_f1: float


@dataclass
class TestSetResult:
    model_name: str
    accuracy: float
    precision: float
    recall: float
    f1: float
    roc_auc: float
    confusion_matrix: np.ndarray


def why_accuracy_is_insufficient() -> str:
    """
  Explain why accuracy alone is weak for health-related classification.

  With class imbalance, a model can achieve high accuracy by predicting the
  majority class (no diabetes) while failing to detect positive cases. In a
  screening context, missing diabetes (low recall for the positive class) is
  often more harmful than a false alarm. Precision, recall, F1, and ROC-AUC
  capture different failure modes that accuracy hides.
  """
    return (
        "Accuracy alone is misleading for imbalanced medical classification: "
        "a model can look good by mostly predicting 'no diabetes' while missing "
        "many true cases. Recall measures how many diabetes cases we catch; "
        "precision measures how many positive alerts are correct; F1 balances "
        "both; ROC-AUC summarises ranking quality across thresholds."
    )


def run_cross_validation(
    pipeline: Pipeline,
    x_train,
    y_train,
    model_name: str,
) -> CrossValidationResult:
    """Evaluate a pipeline with stratified k-fold cross-validation."""
    cv = StratifiedKFold(n_splits=CV_FOLDS, shuffle=True, random_state=RANDOM_STATE)
    scoring = {
        "accuracy": "accuracy",
        "precision": "precision",
        "recall": "recall",
        "f1": "f1",
        "roc_auc": "roc_auc",
    }

    cv_results = cross_validate(
        pipeline,
        x_train,
        y_train,
        cv=cv,
        scoring=scoring,
        return_train_score=False,
    )

    return CrossValidationResult(
        model_name=model_name,
        mean_accuracy=float(np.mean(cv_results["test_accuracy"])),
        mean_precision=float(np.mean(cv_results["test_precision"])),
        mean_recall=float(np.mean(cv_results["test_recall"])),
        mean_f1=float(np.mean(cv_results["test_f1"])),
        mean_roc_auc=float(np.mean(cv_results["test_roc_auc"])),
        std_f1=float(np.std(cv_results["test_f1"])),
    )


def evaluate_on_test_set(
    pipeline: Pipeline,
    x_test,
    y_test,
    model_name: str,
) -> TestSetResult:
    """Evaluate a fitted pipeline on the held-out test set."""
    y_pred = pipeline.predict(x_test)
    y_proba = pipeline.predict_proba(x_test)[:, 1]

    return TestSetResult(
        model_name=model_name,
        accuracy=accuracy_score(y_test, y_pred),
        precision=precision_score(y_test, y_pred, zero_division=0),
        recall=recall_score(y_test, y_pred, zero_division=0),
        f1=f1_score(y_test, y_pred, zero_division=0),
        roc_auc=roc_auc_score(y_test, y_proba),
        confusion_matrix=confusion_matrix(y_test, y_pred),
    )


def select_final_model(cv_results: list[CrossValidationResult]) -> str:
    """
    Select the final model using balanced evidence, not complexity alone.

    Primary criterion: highest mean cross-validation F1 (balances precision and
    recall). When models are within F1_SELECTION_TOLERANCE of the best score,
    prefer the simpler model (logistic regression > decision tree > random
    forest). This avoids automatically choosing the most complex model when a
    simpler one performs similarly — a common interview discussion point.
    """
    best_f1 = max(result.mean_f1 for result in cv_results)
    candidates = [
        result
        for result in cv_results
        if result.mean_f1 >= best_f1 - F1_SELECTION_TOLERANCE
    ]
    candidate_names = {result.model_name for result in candidates}

    for model_name in MODEL_SIMPLICITY_ORDER:
        if model_name in candidate_names:
            return model_name

    return candidates[0].model_name


def stratified_train_test_split(x, y):
    """Create a single stratified hold-out split for final test evaluation."""
    return train_test_split(
        x,
        y,
        test_size=TEST_SIZE,
        random_state=RANDOM_STATE,
        stratify=y,
    )


def format_cv_table(cv_results: list[CrossValidationResult]) -> str:
    """Format cross-validation results as a readable table."""
    header = (
        f"{'Model':<22} {'Acc':>7} {'Prec':>7} {'Rec':>7} "
        f"{'F1':>7} {'ROC-AUC':>8}"
    )
    lines = [header, "-" * len(header)]
    for result in cv_results:
        lines.append(
            f"{result.model_name:<22} "
            f"{result.mean_accuracy:>7.3f} "
            f"{result.mean_precision:>7.3f} "
            f"{result.mean_recall:>7.3f} "
            f"{result.mean_f1:>7.3f} "
            f"{result.mean_roc_auc:>8.3f}"
        )
    return "\n".join(lines)


def format_test_result(result: TestSetResult) -> str:
    """Format held-out test metrics and confusion matrix."""
    return (
        f"Held-out test results for {result.model_name}:\n"
        f"  Accuracy:  {result.accuracy:.3f}\n"
        f"  Precision: {result.precision:.3f}\n"
        f"  Recall:    {result.recall:.3f}\n"
        f"  F1:        {result.f1:.3f}\n"
        f"  ROC-AUC:   {result.roc_auc:.3f}\n"
        f"  Confusion matrix:\n{result.confusion_matrix}"
    )


def format_trade_offs() -> str:
    """Summarise trade-offs for each candidate model."""
    trade_offs = get_model_trade_offs()
    lines = ["Model trade-offs:"]
    for model_name, description in trade_offs.items():
        lines.append(f"  - {model_name}: {description}")
    return "\n".join(lines)
