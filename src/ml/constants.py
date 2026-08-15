"""Shared constants for the diabetes classification pipeline."""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DATA_PATH = PROJECT_ROOT / "data" / "diabetes.csv"
DEFAULT_MODEL_PATH = PROJECT_ROOT / "models" / "diabetes_pipeline.joblib"

TARGET_COLUMN = "Outcome"

FEATURE_COLUMNS = [
    "Pregnancies",
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI",
    "DiabetesPedigreeFunction",
    "Age",
]

# In the Pima Indians dataset, zero is used as a missing-value placeholder for
# these clinical measurements — a real reading of 0 is not physiologically valid.
ZERO_AS_MISSING_COLUMNS = [
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI",
]

# Pregnancies can legitimately be 0 (no prior pregnancies).
# DiabetesPedigreeFunction and Age are also left unchanged.

RANDOM_STATE = 42
CV_FOLDS = 5
TEST_SIZE = 0.2

# When CV F1 scores are within this band, prefer the simpler model.
F1_SELECTION_TOLERANCE = 0.02

MODEL_SIMPLICITY_ORDER = [
    "logistic_regression",
    "decision_tree",
    "random_forest",
]
