import json 
from pathlib import Path

import joblib
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
MODEL = joblib.load(ROOT / "models" / "churn_logreg_pipeline.joblib")


def make_customer(**changes):
    row = {
        "gender": "Female",
        "senior_citizen": "No",
        "partner": "No",
        "dependents": "No",
        "tenure_months": 12,
        "phone_service": "Yes",
        "multiple_lines": "No",
        "internet_service": "DSL",
        "online_security": "No",
        "online_backup": "No",
        "device_protection": "No",
        "tech_support": "No",
        "streaming_tv": "No",
        "streaming_movies": "No",
        "contract": "Month-to-month",
        "paperless_billing": "Yes",
        "payment_method": "Electronic check",
        "monthly_charges": 70.0,
        "total_charges": 840.0, 
    }
    row.update(changes)
    return pd.DataFrame([row])


def score(df):
    return MODEL.predict_proba(df)[0, 1]

def test_score_is_between_0_and_1():
    s = score(make_customer())
    assert 0.0 <= s <= 1.0

def test_risky_customer_scores_higher_than_loyal_customer():
    risky = make_customer(internet_service="Fiber optic", tenure_months=2, total_charges=140.0)
    loyal = make_customer(contract="Two year", tenure_months=60, total_charges=4200.0)
    assert score(risky) > score(loyal)

def test_saved_metrics_are_reasonable():
    with open(ROOT / "models" / "metrics.json") as f:
        metrics = json.load(f)
    assert metrics["threshold"] == 0.6
    assert metrics["roc_auc"] > 0.8