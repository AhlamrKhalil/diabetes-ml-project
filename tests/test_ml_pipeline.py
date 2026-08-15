"""Tests for the Phase 1 ML foundation pipeline."""

from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import pytest

from src.ml.constants import FEATURE_COLUMNS, ZERO_AS_MISSING_COLUMNS
from src.ml.data import load_and_clean_data, replace_invalid_zeros_with_missing
from src.ml.models import get_model_pipelines
from src.ml.train import train_and_save


def test_zero_values_become_missing_in_clinical_columns():
    df = pd.DataFrame(
        {
            "Pregnancies": [0, 2],
            "Glucose": [0, 120],
            "BloodPressure": [0, 70],
            "SkinThickness": [0, 20],
            "Insulin": [0, 80],
            "BMI": [0, 25.0],
            "DiabetesPedigreeFunction": [0.5, 0.3],
            "Age": [30, 40],
            "Outcome": [0, 1],
        }
    )

    cleaned = replace_invalid_zeros_with_missing(df)

    assert cleaned["Pregnancies"].tolist() == [0, 2]
    for column in ZERO_AS_MISSING_COLUMNS:
        assert np.isnan(cleaned.loc[0, column])
    assert cleaned.loc[1, "Glucose"] == 120


def test_pipeline_trains_on_sample_data(tmp_path: Path):
    df = load_and_clean_data()
    x = df[FEATURE_COLUMNS]
    y = df["Outcome"]

    pipeline = get_model_pipelines()["logistic_regression"]
    pipeline.fit(x.iloc[:200], y.iloc[:200])

    assert hasattr(pipeline, "predict")


def test_prediction_output_type_and_shape(tmp_path: Path):
    artifact_path = tmp_path / "model.joblib"
    train_and_save(model_path=artifact_path)

    artifact = joblib.load(artifact_path)
    pipeline = artifact["pipeline"]
    sample = load_and_clean_data().iloc[:1][FEATURE_COLUMNS]

    prediction = pipeline.predict(sample)
    assert prediction.shape == (1,)
    assert prediction[0] in (0, 1)


def test_model_artifact_is_created(tmp_path: Path):
    artifact_path = tmp_path / "diabetes_pipeline.joblib"
    train_and_save(model_path=artifact_path)

    assert artifact_path.exists()
    artifact = joblib.load(artifact_path)
    assert "pipeline" in artifact
    assert "model_name" in artifact
    assert "disclaimer" in artifact
