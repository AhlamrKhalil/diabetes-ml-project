"""Training script: compare models, select final pipeline, and persist artifact."""

from pathlib import Path

import joblib

from src.ml.constants import DEFAULT_DATA_PATH, DEFAULT_MODEL_PATH
from src.ml.data import load_and_clean_data, split_features_target
from src.ml.evaluation import (
    evaluate_on_test_set,
    format_cv_table,
    format_test_result,
    format_trade_offs,
    run_cross_validation,
    select_final_model,
    stratified_train_test_split,
    why_accuracy_is_insufficient,
)
from src.ml.models import get_model_pipelines


def train_and_save(
    data_path: Path = DEFAULT_DATA_PATH,
    model_path: Path = DEFAULT_MODEL_PATH,
) -> dict:
    """
    Train candidate models, select the final pipeline, and save with joblib.

    This is an educational ML demonstration — not a medical diagnostic tool.
    """
    df = load_and_clean_data(data_path)
    x, y = split_features_target(df)
    x_train, x_test, y_train, y_test = stratified_train_test_split(x, y)

    pipelines = get_model_pipelines()
    cv_results = []

    print("Diabetes ML Foundation Training")
    print("=" * 40)
    print(f"Dataset rows: {len(df)}")
    print(f"Training rows: {len(x_train)} | Test rows: {len(x_test)}")
    print()
    print(why_accuracy_is_insufficient())
    print()
    print("Stratified cross-validation (training set only):")
    print()

    for model_name, pipeline in pipelines.items():
        cv_result = run_cross_validation(pipeline, x_train, y_train, model_name)
        cv_results.append(cv_result)

    print(format_cv_table(cv_results))
    print()
    print(format_trade_offs())
    print()

    selected_name = select_final_model(cv_results)
    selected_cv = next(r for r in cv_results if r.model_name == selected_name)
    print(
        f"Selected model: {selected_name}\n"
        f"  Reason: highest balanced CV F1 within tolerance, preferring simpler "
        f"models when scores are close (mean F1 = {selected_cv.mean_f1:.3f})."
    )
    print()

    final_pipeline = pipelines[selected_name]
    final_pipeline.fit(x_train, y_train)

    test_result = evaluate_on_test_set(final_pipeline, x_test, y_test, selected_name)
    print(format_test_result(test_result))
    print()

    model_path.parent.mkdir(parents=True, exist_ok=True)
    artifact = {
        "pipeline": final_pipeline,
        "model_name": selected_name,
        "feature_columns": list(x.columns),
        "cv_results": cv_results,
        "test_metrics": {
            "accuracy": test_result.accuracy,
            "precision": test_result.precision,
            "recall": test_result.recall,
            "f1": test_result.f1,
            "roc_auc": test_result.roc_auc,
        },
        "disclaimer": (
            "Educational ML demonstration only. Not for clinical diagnosis."
        ),
    }
    joblib.dump(artifact, model_path)
    print(f"Saved pipeline artifact to: {model_path}")

    return artifact


def main() -> None:
    train_and_save()


if __name__ == "__main__":
    main()
