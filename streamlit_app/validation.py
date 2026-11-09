"""Input validation for Streamlit wizard fields (FEATURE_COLUMNS order preserved)."""

from src.ml.constants import FEATURE_COLUMNS

# Bounds follow the observed range of the training dataset, plus a modest buffer.
# They are input-safety limits, not clinical advice.
FIELD_RULES = {
    "Pregnancies": {"min": 0, "max": 20, "unit": "count", "integer": True},
    "Glucose": {"min": 0, "max": 300, "unit": "mg/dL", "integer": True},
    "BloodPressure": {"min": 0, "max": 140, "unit": "mm Hg", "integer": True},
    "SkinThickness": {"min": 0, "max": 100, "unit": "mm", "integer": True},
    "Insulin": {"min": 0, "max": 900, "unit": "mu U/mL", "integer": True},
    "BMI": {"min": 0.0, "max": 70.0, "unit": "kg/m²", "integer": False},
    "DiabetesPedigreeFunction": {
        "min": 0.0,
        "max": 3.0,
        "unit": "score",
        "integer": False,
    },
    "Age": {"min": 21, "max": 120, "unit": "years", "integer": True},
}

FIELD_LABELS = {
    "Pregnancies": "Number of pregnancies",
    "Glucose": "Plasma glucose",
    "BloodPressure": "Diastolic blood pressure",
    "SkinThickness": "Triceps skin fold thickness",
    "Insulin": "2-hour serum insulin",
    "BMI": "Body mass index",
    "DiabetesPedigreeFunction": "Diabetes pedigree function",
    "Age": "Age",
}

FIELD_HINTS = {
    "Pregnancies": "Use 0 if there have been no pregnancies.",
    "Glucose": "Use 0 if this was not recorded.",
    "BloodPressure": "Use 0 if this was not recorded.",
    "SkinThickness": "Use 0 if this was not recorded.",
    "Insulin": "Use 0 if this was not recorded.",
    "BMI": "Use 0 if this was not recorded.",
    "DiabetesPedigreeFunction": "A family-history score from the original dataset.",
    "Age": "The training data starts at 21.",
}

WIZARD_STEPS = [
    {
        "title": "A little background",
        "description": "These three values help the model understand age and family history.",
        "fields": ["Pregnancies", "Age", "DiabetesPedigreeFunction"],
    },
    {
        "title": "Health measurements",
        "description": "Enter the remaining measurements used by the saved model.",
        "fields": ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"],
    },
    {
        "title": "Review and predict",
        "description": "Check the values below, then run the saved model.",
        "fields": [],
    },
]

REVIEW_GROUPS = [
    {
        "title": "Background",
        "fields": ["Pregnancies", "Age", "DiabetesPedigreeFunction"],
    },
    {
        "title": "Measurements",
        "fields": ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"],
    },
]


def validate_field(name: str, value) -> str | None:
    """Return an error message, or None if the value is valid."""
    if name not in FEATURE_COLUMNS:
        return f"Unknown field: {name}"

    rules = FIELD_RULES[name]
    if value is None:
        return f"{FIELD_LABELS[name]} is required."

    if rules["integer"]:
        if not isinstance(value, (int, float)) or int(value) != value:
            return f"{FIELD_LABELS[name]} must be a whole number."
        numeric = int(value)
    else:
        try:
            numeric = float(value)
        except (TypeError, ValueError):
            return f"{FIELD_LABELS[name]} must be a number."

    if numeric < rules["min"] or numeric > rules["max"]:
        return (
            f"{FIELD_LABELS[name]} must be between {rules['min']} and "
            f"{rules['max']} {rules['unit']}."
        )

    return None


def validate_all_fields(values: dict) -> list[str]:
    """Validate every model feature; return a list of error messages."""
    errors = []
    for name in FEATURE_COLUMNS:
        error = validate_field(name, values.get(name))
        if error:
            errors.append(error)
    return errors
