import pandas as pd
from datetime import datetime

audit_records = []

def log_activity(user, dataset, action, status):

    record = {

        "user": user,

        "dataset": dataset,

        "action": action,

        "status": status,

        "timestamp": datetime.now().isoformat()

    }

    audit_records.append(record)


# Simulate activities

log_activity(
    "Data Analyst",
    "patients",
    "Read Masked Data",
    "Success"
)

log_activity(
    "Finance Analyst",
    "claims",
    "Read Claims",
    "Success"
)

log_activity(
    "Data Analyst",
    "claims",
    "Read Claims",
    "Denied"
)


# Generate audit report

df = pd.DataFrame(audit_records)

print(df)

df.to_csv(
    "reports/audit_log.csv",
    index=False
)

print("\nAudit log generated!")