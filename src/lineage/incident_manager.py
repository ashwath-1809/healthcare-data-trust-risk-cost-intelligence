import pandas as pd
import json
import os

# Load patient dataset

df = pd.read_csv(
    "data/synthetic/patients.csv"
)

incidents = []

# Check volume

if len(df) < 800:

    incidents.append({

        "incident_id": 1,

        "dataset": "patients",

        "issue": "Data Volume Anomaly",

        "severity": "High",

        "status": "Open",

        "owner": "Data Engineering Team"

    })


# Check missing values

missing = df.isnull().sum().sum()

if missing > 0:

    incidents.append({

        "incident_id": len(incidents) + 1,

        "dataset": "patients",

        "issue": "Missing Values",

        "severity": "Medium",

        "status": "Open",

        "owner": "Data Quality Team"

    })


# Export incidents

os.makedirs("reports", exist_ok=True)

with open(
    "reports/incidents.json",
    "w"
) as file:

    json.dump(incidents, file, indent=4)


print("Total Incidents:", len(incidents))

for incident in incidents:

    print("\nIncident:", incident["issue"])

    print("Severity:", incident["severity"])

    print("Owner:", incident["owner"])

    print("Status:", incident["status"])