# Pima Indians Diabetes Dataset — Provenance

## Dataset

**Name:** Pima Indians Diabetes Database  
**Rows:** 768 patient records (plus header)  
**Target:** `Outcome` (0 = no diabetes, 1 = diabetes)

## Source used in this project

This project uses the widely distributed CSV copy hosted in the Plotly public datasets repository:

- https://github.com/plotly/datasets/blob/master/diabetes.csv

That file matches the schema and row count of the original UCI Machine Learning Repository entry:

- https://archive.ics.uci.edu/ml/datasets/diabetes

## Original publication context

The dataset describes diagnostic measurements from female patients at least 21 years old, of Pima Indian heritage, living near Phoenix, Arizona. It was donated to UCI and has been used extensively in ML coursework and research.

## Important notes

1. **No synthetic rows** — all data comes from the published dataset; nothing was generated or fabricated.
2. **Missing values** — several columns use `0` as a placeholder for missing clinical measurements. The ML pipeline replaces these with `NaN` before imputation (see `src/ml/data.py`).
3. **Educational use** — this project is an educational ML demonstration, not a validated medical diagnostic tool.
4. **Legacy subset** — the original assignment used a truncated 26-row extract, preserved in `legacy/diabetes.csv` for historical reference.
