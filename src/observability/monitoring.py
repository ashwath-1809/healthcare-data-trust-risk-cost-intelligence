import pandas as pd
from pathlib import Path

# Project directories
BASE_DIR = Path(__file__).resolve().parents[2]

DATA_DIR = BASE_DIR / "data" / "synthetic"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(exist_ok=True)

# Expected dataset volumes
EXPECTED_VOLUMES = {
    "patients": 1000,
    "encounters": 1000,
    "appointments": 1000,
    "claims": 1000,
    "lab_results": 1000,
    "readmission_predictions": 1000,
    "departments": 5,
    "cloud_usage": 100,
    "quality_events": 100
}

# Expected schemas
EXPECTED_SCHEMAS = {
    "patients": [
        "patient_id", "age", "gender",
        "city", "registration_date"
    ],

    "encounters": [
        "encounter_id", "patient_id",
        "department_id", "admission_date",
        "length_of_stay", "waiting_time",
        "admission_type"
    ],

    "appointments": [
        "appointment_id", "patient_id",
        "department_id", "appointment_date",
        "status"
    ],

    "claims": [
        "claim_id", "patient_id",
        "encounter_id", "claim_amount",
        "claim_status"
    ],

    "departments": [
        "department_id", "department_name"
    ],

    "lab_results": [
        "lab_id", "encounter_id",
        "test_name", "result_value",
        "turnaround_hours"
    ],

    "readmission_predictions": [
        "prediction_id", "patient_id",
        "risk_score", "risk_category"
    ],

    "cloud_usage": [
        "usage_id", "department_id",
        "storage_gb", "compute_hours", "cost"
    ],

    "quality_events": [
        "event_id", "dataset_name",
        "issue_type", "severity"
    ]
}
monitoring_results = []

# Monitor every dataset
for dataset, expected_volume in EXPECTED_VOLUMES.items():

    file_path = DATA_DIR / f"{dataset}.csv"

    if not file_path.exists():
        print(f"ALERT: {dataset}.csv is missing!")
        continue

    df = pd.read_csv(file_path)

    # 1. Volume monitoring
    current_volume = len(df)

    volume_status = (
        "WARNING"
        if current_volume < expected_volume * 0.8
        else "HEALTHY"
    )

    # 2. Freshness monitoring
    # Uses file modification time as a proxy for data refresh.
    last_modified = pd.Timestamp(
        file_path.stat().st_mtime,
        unit="s",
        tz="UTC"
    )

    age_hours = (
        pd.Timestamp.now(tz="UTC") - last_modified
    ).total_seconds() / 3600

    freshness_sla_hours = 24

    freshness_status = (
        "BREACHED"
        if age_hours > freshness_sla_hours
        else "FRESH"
    )

    # 3. Schema drift monitoring
    expected_columns = set(EXPECTED_SCHEMAS[dataset])
    actual_columns = set(df.columns)

    missing_columns = expected_columns - actual_columns
    unexpected_columns = actual_columns - expected_columns

    schema_status = (
        "DRIFT DETECTED"
        if missing_columns or unexpected_columns
        else "HEALTHY"
    )

    # 4. Missing-value monitoring
    missing_values = int(df.isnull().sum().sum())

    missing_percentage = (
        df.isnull().sum().sum() /
        (df.shape[0] * df.shape[1]) * 100
        if df.size > 0 else 0
    )

    missing_status = (
        "WARNING"
        if missing_percentage > 5
        else "HEALTHY"
    )

    # Store monitoring results
    monitoring_results.append({

        "Dataset": dataset,

        "Record Count": current_volume,

        "Expected Volume": expected_volume,

        "Volume Status": volume_status,

        "Last Modified UTC": last_modified,

        "Data Age Hours": round(age_hours, 2),

        "Freshness SLA Hours": freshness_sla_hours,

        "Freshness Status": freshness_status,

        "Missing Values": missing_values,

        "Missing Percentage": round(
            missing_percentage, 2
        ),

        "Missing Status": missing_status,

        "Missing Columns": ", ".join(
            sorted(missing_columns)
        ),

        "Unexpected Columns": ", ".join(
            sorted(unexpected_columns)
        ),

        "Schema Status": schema_status

    })

    print(f"\nDataset: {dataset}")
    print("Records:", current_volume)
    print("Volume:", volume_status)
    print("Freshness:", freshness_status)
    print("Schema:", schema_status)
    print("Missing Values:", missing_values)

# Generate final report
report = pd.DataFrame(monitoring_results)

output_file = REPORT_DIR / "freshness_monitoring_report.csv"

report.to_csv(output_file, index=False)

print("\n--------------------------------")
print("MONITORING COMPLETED")
print("--------------------------------")

print("Datasets monitored:", len(report))

print("Report saved to:", output_file)