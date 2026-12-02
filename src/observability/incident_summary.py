import pandas as pd
import os

# Project report directory
BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../../")
)

REPORT_DIR = os.path.join(BASE_DIR, "reports")

# Read monitoring report
file_path = os.path.join(
    REPORT_DIR, "freshness_monitoring_report.csv"
)

df = pd.read_csv(file_path)

incidents = []

# Accepted healthy statuses
HEALTHY_STATUSES = [
    "HEALTHY",
    "OK",
    "PASS",
    "FRESH"
]

# Check each dataset
for _, row in df.iterrows():

    dataset = row["Dataset"]

    checks = [
        ("Freshness", row["Freshness Status"]),
        ("Schema", row["Schema Status"]),
        ("Volume", row["Volume Status"]),
        ("Missing Values", row["Missing Status"])
    ]

    for check_name, status in checks:

        if str(status).strip().upper() not in HEALTHY_STATUSES:

            severity = (
                "High"
                if check_name in ["Schema", "Freshness"]
                else "Medium"
            )

            incidents.append({
                "Dataset": dataset,
                "Incident Type": check_name,
                "Status": status,
                "Severity": severity
            })

# Create incident report
columns = [
    "Dataset",
    "Incident Type",
    "Status",
    "Severity"
]

incident_df = pd.DataFrame(
    incidents,
    columns=columns
)

output_file = os.path.join(
    REPORT_DIR, "incident_summary.csv"
)

incident_df.to_csv(output_file, index=False)

print("\nINCIDENT SUMMARY")
print("----------------")

if incident_df.empty:
    print("No incidents detected.")
else:
    print(incident_df.to_string(index=False))

print("\nTotal Incidents:", len(incident_df))
print("Report saved to:", output_file)