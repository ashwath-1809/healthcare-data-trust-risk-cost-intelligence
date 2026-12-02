import json
from datetime import datetime, timezone
import os

# Define lineage information

lineage = {

    "pipeline_name": "Healthcare Patient Data Pipeline",

    "source": "data/synthetic/patients.csv",

    "destination": "MySQL - healthcare_analytics",

    "execution_time": datetime.now(
        timezone.utc
    ).isoformat(),

    "processing_steps": [

        {
            "step": 1,
            "name": "Data Ingestion",
            "tool": "Python Pandas"
        },

        {
            "step": 2,
            "name": "Data Contract Validation",
            "tool": "YAML and JSON Schema"
        },

        {
            "step": 3,
            "name": "Data Quality Validation",
            "tool": "Python"
        },

        {
            "step": 4,
            "name": "Database Loading",
            "tool": "MySQL"
        },

        {
            "step": 5,
            "name": "Dashboard Generation",
            "tool": "Power BI"
        }

    ]

}

# Create output directory

os.makedirs("reports", exist_ok=True)

# Export lineage information

with open(
    "reports/data_lineage.json",
    "w"
) as file:

    json.dump(lineage, file, indent=4)

print("Data lineage generated successfully!")