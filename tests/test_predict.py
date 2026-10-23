"""Tests for inference helpers used by the Streamlit app."""

from pathlib import Path

import numpy as np

from unittest.mock import patch

from src.ml.constants import FEATURE_COLUMNS, ZERO_AS_MISSING_COLUMNS
from src.ml.predict import (
    ensure_model_artifact,
    load_model_artifact,
    prepare_patient_dataframe,
    predict_patient_with_details,
)
from src.ml.train import train_and_save


def test_prepare_patient_dataframe_zero_as_missing():
    features = {name: 1 for name in FEATURE_COLUMNS}
    features.update(
        {
            "Pregnancies": 0,
            "Glucose": 0,
            "BloodPressure": 0,
            "SkinThickness": 0,
            "Insulin": 0,
            "BMI": 0,
            "DiabetesPedigreeFunction": 0.5,
            "Age": 30,
        }
    )

    frame = prepare_patient_dataframe(features)

    assert frame.loc[0, "Pregnancies"] == 0.0
    for column in ZERO_AS_MISSING_COLUMNS:
        assert np.isnan(frame.loc[0, column])


def test_predict_patient_with_details(tmp_path: Path):
    artifact_path = tmp_path / "model.joblib"
    train_and_save(model_path=artifact_path)

    features = {
        "Pregnancies": 2,
        "Glucose": 120,
        "BloodPressure": 70,
        "SkinThickness": 20,
        "Insulin": 80,
        "BMI": 25.0,
        "DiabetesPedigreeFunction": 0.3,
        "Age": 40,
    }

    result = predict_patient_with_details(features, model_path=artifact_path)

    assert result["prediction"] in (0, 1)
    assert result["positive_class_probability"] is not None
    assert 0.0 <= result["positive_class_probability"] <= 1.0
    assert result["model_name"]


def test_ensure_model_artifact_trains_when_missing(tmp_path: Path):
    artifact_path = tmp_path / "diabetes_pipeline.joblib"
    assert not artifact_path.exists()

    path = ensure_model_artifact(model_path=artifact_path)

    assert path == artifact_path
    assert artifact_path.exists()
    artifact = load_model_artifact(model_path=artifact_path)
    assert "pipeline" in artifact


def test_ensure_model_artifact_skips_training_when_present(tmp_path: Path):
    artifact_path = tmp_path / "diabetes_pipeline.joblib"
    train_and_save(model_path=artifact_path)

    with patch("src.ml.predict.train_and_save") as mock_train:
        path = ensure_model_artifact(model_path=artifact_path)

    mock_train.assert_not_called()
    assert path == artifact_path
