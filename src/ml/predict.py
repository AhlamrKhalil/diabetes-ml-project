"""Load persisted pipeline and run predictions."""

from pathlib import Path

import joblib
import numpy as np
import pandas as pd

from src.ml.constants import DEFAULT_MODEL_PATH, FEATURE_COLUMNS


def load_model_artifact(model_path: Path = DEFAULT_MODEL_PATH) -> dict:
    """Load the persisted preprocessing + model pipeline."""
    path = Path(model_path)
    if not path.exists():
        raise FileNotFoundError(
            f"Model artifact not found at {path}. Run training first."
        )
    return joblib.load(path)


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

    row = {column: features.get(column) for column in FEATURE_COLUMNS}
    patient_df = pd.DataFrame([row])

    # Zeros in clinical columns are treated as missing at inference too.
    for column in ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]:
        if row[column] == 0:
            patient_df[column] = np.nan

    patient_df = patient_df.astype(float)

    prediction = pipeline.predict(patient_df)
    return int(prediction[0])
