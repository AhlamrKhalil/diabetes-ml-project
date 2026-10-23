"""Load persisted pipeline and run predictions."""

from pathlib import Path

import joblib
import numpy as np
import pandas as pd

from src.ml.constants import DEFAULT_MODEL_PATH, FEATURE_COLUMNS, ZERO_AS_MISSING_COLUMNS
from src.ml.train import train_and_save


def ensure_model_artifact(model_path: Path = DEFAULT_MODEL_PATH) -> Path:
    """
    Return a path to the saved pipeline, training it only if the file is missing.

    Uses the existing train_and_save() workflow and dataset. Intended for local
    runs and Streamlit Community Cloud, where the joblib file is gitignored.
    """
    path = Path(model_path)
    if path.exists():
        return path

    try:
        train_and_save(model_path=path)
    except Exception as exc:
        raise RuntimeError(
            "The prediction model could not be prepared from the training data. "
            "Please try again later."
        ) from exc

    if not path.exists():
        raise RuntimeError(
            "The prediction model could not be prepared from the training data. "
            "Please try again later."
        )

    return path


def load_model_artifact(model_path: Path = DEFAULT_MODEL_PATH) -> dict:
    """Load the persisted preprocessing + model pipeline, training first if needed."""
    path = ensure_model_artifact(model_path)
    return joblib.load(path)


def prepare_patient_dataframe(features: dict) -> pd.DataFrame:
    """
    Build a one-row DataFrame in FEATURE_COLUMNS order for the saved pipeline.

    Zeros in clinical measurement columns are converted to NaN, matching training
    and inference conventions in the Pima Indians dataset.
    """
    row = {column: features.get(column) for column in FEATURE_COLUMNS}
    patient_df = pd.DataFrame([row])

    for column in ZERO_AS_MISSING_COLUMNS:
        if row[column] == 0:
            patient_df[column] = np.nan

    return patient_df.astype(float)


def predict_patient(
    features: dict,
    model_path: Path = DEFAULT_MODEL_PATH,
) -> int:
    """
    Predict diabetes outcome (0 or 1) for a single patient record.

    Raw feature values are passed through the saved pipeline, which applies the
    same imputation and scaling fitted during training.
    """
    artifact = load_model_artifact(model_path)
    pipeline = artifact["pipeline"]
    patient_df = prepare_patient_dataframe(features)
    prediction = pipeline.predict(patient_df)
    return int(prediction[0])


def predict_patient_with_details(
    features: dict,
    model_path: Path = DEFAULT_MODEL_PATH,
) -> dict:
    """
    Return class prediction and optional positive-class probability from the saved pipeline.

    Probability is the model's estimated P(Outcome=1) from predict_proba when available.
    It is not a clinically validated personal risk score.
    """
    artifact = load_model_artifact(model_path)
    pipeline = artifact["pipeline"]
    patient_df = prepare_patient_dataframe(features)

    prediction = int(pipeline.predict(patient_df)[0])
    positive_probability = None

    if hasattr(pipeline, "predict_proba"):
        try:
            probabilities = pipeline.predict_proba(patient_df)[0]
            classes = list(pipeline.classes_)
            if 1 in classes:
                positive_probability = float(probabilities[classes.index(1)])
        except (AttributeError, IndexError, ValueError):
            positive_probability = None

    return {
        "prediction": prediction,
        "positive_class_probability": positive_probability,
        "model_name": artifact.get("model_name", "unknown"),
    }
