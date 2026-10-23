# Diabetes ML Project

Educational machine learning project for diabetes risk classification using the Pima Indians Diabetes dataset.

**Disclaimer:** This is an educational ML demonstration, not a medical diagnostic tool. Do not use it for clinical decisions.

## Project phases

| Phase | Status | Description |
|-------|--------|-------------|
| Baseline | Done | Original Tkinter app preserved in `legacy/` |
| Phase 1 — ML foundation | Done | Full dataset, preprocessing pipeline, model comparison, evaluation, persistence |
| Phase 2 — Streamlit web UI | Done | Guided form calling the saved ML pipeline |
| Phase 3 — API / cloud | Planned | FastAPI, Docker, deployment (not yet implemented) |

## Repository structure

```
legacy/                 Original assignment (Tkinter GUI, 26-row dataset)
data/
  diabetes.csv          Full Pima Indians dataset (768 rows)
  DATA_SOURCE.md        Dataset provenance
src/ml/
  data.py               Loading and zero-as-missing cleaning
  preprocessing.py      sklearn Pipelines (imputation, scaling where needed)
  models.py             Logistic Regression, Decision Tree, Random Forest
  evaluation.py         Stratified CV, metrics, model selection
  train.py              Training and joblib persistence
  predict.py            Load artifact and predict
train_model.py          Run training from project root
tests/                  pytest suite for ML pipeline
streamlit_app/          Phase 2 Streamlit web UI
models/                 Generated model artifacts (gitignored)
```

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
```

## Train models (Phase 1)

```bash
python train_model.py
```

This will:

1. Load and clean the full dataset (`data/diabetes.csv`)
2. Compare Logistic Regression, Decision Tree, and Random Forest with stratified 5-fold CV
3. Report accuracy, precision, recall, F1, and ROC-AUC
4. Select a final model using balanced evidence (F1 with simplicity preference)
5. Evaluate on a held-out test set with confusion matrix
6. Save the pipeline to `models/diabetes_pipeline.joblib`

## Run tests

```bash
pytest
```

## Run Streamlit app (Phase 2)

```bash
py -m pip install -r requirements.txt
py -m streamlit run streamlit_app/app.py
```

Opens as **Diabetes Risk Prediction** at `http://localhost:8501`. The app uses `predict_patient_with_details()` from `src/ml/predict.py`, preserving feature order and zero-as-missing preprocessing.

The trained file `models/diabetes_pipeline.joblib` is gitignored. If it is missing (for example on Streamlit Community Cloud), the app trains once with the existing `train_and_save()` pipeline and then continues. Optional local shortcut: `py train_model.py`.

## Run legacy Tkinter app

```bash
cd legacy
python ExML_Diabetes.py
```

## Why accuracy alone is not enough

For imbalanced health classification, a model can achieve high accuracy by mostly predicting the majority class while missing diabetes cases. This project reports precision, recall, F1, and ROC-AUC alongside accuracy. Recall for the positive class is especially important in screening contexts where missed cases carry higher cost than false alarms.

## Scaling notes

- **Logistic Regression:** uses `StandardScaler` after imputation (required for stable coefficient learning).
- **Decision Tree / Random Forest:** no scaling (tree splits are invariant to monotonic scaling).

## Interview talking points

- Zero-as-missing cleaning for Pima Indians dataset conventions
- sklearn `Pipeline` prevents preprocessing leakage
- Stratified CV on imbalanced binary target
- Model selection prefers simpler models when performance is similar
- Single persisted pipeline ensures identical preprocessing at inference

## Licence and data

See `data/DATA_SOURCE.md` for dataset provenance and source links.
