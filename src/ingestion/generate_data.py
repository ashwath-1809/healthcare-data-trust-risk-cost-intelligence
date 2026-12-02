import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# Reproducibility
np.random.seed(42)
random.seed(42)

# Dataset size
N = 1000

# -------------------------
# 1. DEPARTMENTS
# -------------------------

departments = pd.DataFrame({
    "department_id": range(1, 6),
    "department_name": [
        "Cardiology",
        "Neurology",
        "Orthopaedics",
        "Emergency",
        "General Medicine"
    ]
})

# -------------------------
# 2. PATIENTS
# -------------------------

patients = pd.DataFrame({
    "patient_id": range(1, N + 1),
    "age": np.random.randint(18, 90, N),
    "gender": np.random.choice(
        ["Male", "Female"], N
    ),
    "city": np.random.choice(
        ["Chennai", "Mumbai", "Delhi", "Bangalore"], N
    ),
    "registration_date": [
        datetime(2025, 1, 1) +
        timedelta(days=random.randint(0, 300))
        for _ in range(N)
    ]
})

# -------------------------
# 3. ENCOUNTERS
# -------------------------

encounters = pd.DataFrame({
    "encounter_id": range(1, N + 1),
    "patient_id": np.random.randint(1, N + 1, N),
    "department_id": np.random.randint(1, 6, N),
    "admission_date": [
        datetime(2025, 1, 1) +
        timedelta(days=random.randint(0, 300))
        for _ in range(N)
    ],
    "length_of_stay": np.random.randint(1, 15, N),
    "waiting_time": np.random.randint(5, 180, N),
    "admission_type": np.random.choice(
        ["Emergency", "Scheduled", "Referral"], N
    )
})

# -------------------------
# 4. APPOINTMENTS
# -------------------------

appointments = pd.DataFrame({
    "appointment_id": range(1, N + 1),
    "patient_id": np.random.randint(1, N + 1, N),
    "department_id": np.random.randint(1, 6, N),
    "appointment_date": [
        datetime(2025, 1, 1) +
        timedelta(days=random.randint(0, 300))
        for _ in range(N)
    ],
    "status": np.random.choice(
        ["Completed", "Cancelled", "No-show"], N
    )
})

# -------------------------
# 5. LAB RESULTS
# -------------------------

lab_results = pd.DataFrame({
    "lab_id": range(1, N + 1),
    "encounter_id": np.random.randint(1, N + 1, N),
    "test_name": np.random.choice(
        ["CBC", "Blood Sugar", "Lipid Profile", "LFT"], N
    ),
    "result_value": np.round(
        np.random.uniform(5, 200, N), 2
    ),
    "turnaround_hours": np.random.randint(1, 48, N)
})

# -------------------------
# 6. CLAIMS
# -------------------------

claims = pd.DataFrame({
    "claim_id": range(1, N + 1),
    "patient_id": np.random.randint(1, N + 1, N),
    "encounter_id": np.random.randint(1, N + 1, N),
    "claim_amount": np.random.randint(1000, 100000, N),
    "claim_status": np.random.choice(
        ["Approved", "Pending", "Rejected"], N
    )
})

# -------------------------
# 7. READMISSION PREDICTIONS
# -------------------------

readmission_predictions = pd.DataFrame({
    "prediction_id": range(1, N + 1),
    "patient_id": np.random.randint(1, N + 1, N),
    "risk_score": np.round(
        np.random.uniform(0, 1, N), 2
    ),
    "risk_category": np.random.choice(
        ["Low", "Medium", "High"], N
    )
})

# -------------------------
# 8. CLOUD USAGE
# -------------------------

cloud_usage = pd.DataFrame({
    "usage_id": range(1, 101),
    "department_id": np.random.randint(1, 6, 100),
    "storage_gb": np.round(
        np.random.uniform(10, 500, 100), 2
    ),
    "compute_hours": np.random.randint(10, 500, 100),
    "cost": np.random.randint(500, 10000, 100)
})

# -------------------------
# 9. QUALITY EVENTS
# -------------------------

quality_events = pd.DataFrame({
    "event_id": range(1, 101),
    "dataset_name": np.random.choice(
        ["patients", "encounters", "appointments",
         "lab_results", "claims"], 100
    ),
    "issue_type": np.random.choice(
        ["Missing Value", "Duplicate", "Schema Drift",
         "Freshness Delay"], 100
    ),
    "severity": np.random.choice(
        ["Low", "Medium", "High"], 100
    )
})

# -------------------------
# 10. EXPORT DATASETS
# -------------------------

datasets = {
    "patients": patients,
    "departments": departments,
    "encounters": encounters,
    "appointments": appointments,
    "lab_results": lab_results,
    "claims": claims,
    "readmission_predictions": readmission_predictions,
    "cloud_usage": cloud_usage,
    "quality_events": quality_events
}

for name, df in datasets.items():
    df.to_csv(f"data/synthetic/{name}.csv", index=False)
    print(f"{name}.csv created: {len(df)} records")

print("\nAll synthetic datasets generated successfully!")