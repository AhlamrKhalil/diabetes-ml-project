"""Data loading and cleaning for the Pima Indians Diabetes dataset."""

from pathlib import Path

import numpy as np
import pandas as pd

from src.ml.constants import (
    DEFAULT_DATA_PATH,
    FEATURE_COLUMNS,
    TARGET_COLUMN,
    ZERO_AS_MISSING_COLUMNS,
)


def load_raw_data(data_path: Path | str = DEFAULT_DATA_PATH) -> pd.DataFrame:
    """Load the dataset CSV and normalise column names."""
    path = Path(data_path)
    df = pd.read_csv(path)
    df.columns = df.columns.str.strip()
    return df


def replace_invalid_zeros_with_missing(df: pd.DataFrame) -> pd.DataFrame:
    """
    Replace clinically invalid zero values with NaN for selected columns.

    The Pima Indians Diabetes dataset encodes missing measurements as 0 for
    Glucose, BloodPressure, SkinThickness, Insulin, and BMI. Training on those
    zeros treats missing data as real measurements, which is clinically wrong
    and hurts model quality.

    Pregnancies is not modified because 0 is a valid value (no pregnancies).

    Uses numpy NaN (not pandas NA) so sklearn imputers accept the array.
    """
    cleaned = df.copy()
    for column in ZERO_AS_MISSING_COLUMNS:
        cleaned[column] = cleaned[column].replace(0, np.nan)
    return cleaned


def load_and_clean_data(data_path: Path | str = DEFAULT_DATA_PATH) -> pd.DataFrame:
    """Load raw data and apply missing-value cleaning."""
    raw = load_raw_data(data_path)
    return replace_invalid_zeros_with_missing(raw)


def split_features_target(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    """Separate feature matrix X and target vector y."""
    missing_columns = set(FEATURE_COLUMNS + [TARGET_COLUMN]) - set(df.columns)
    if missing_columns:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing_columns)}")

    x = df[FEATURE_COLUMNS].astype(float)
    y = df[TARGET_COLUMN].astype(int)
    return x, y
