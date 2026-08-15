# Original Assignment Version (Legacy)

This folder preserves the original BSc assignment implementation unchanged:

- `ExML_Diabetes.py` — Tkinter desktop GUI
- `MyDecTreeDiabetes.py` — custom wrapper around sklearn `DecisionTreeClassifier`
- `diabetes.csv` — truncated 26-row dataset used in the original submission

## How to run (legacy)

From this directory:

```bash
python ExML_Diabetes.py
```

Requires: Python 3, pandas, scikit-learn, tkinter (usually bundled with Python).

## Relationship to the modernised project

The improved ML pipeline lives in `src/ml/` and uses the full 768-row dataset in `data/diabetes.csv`. This legacy version is kept for portfolio honesty — it shows what was built originally and what was improved later.

**Disclaimer:** Educational demonstration only. Not for clinical diagnosis.
