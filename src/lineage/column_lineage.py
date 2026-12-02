import pandas as pd
import json

df = pd.read_csv(
    "data/synthetic/patients.csv"
)

# Define column transformations

column_lineage = {

    "patient_id": {
        "source": "patients.csv",
        "transformation": "Direct mapping"
    },

    "age": {
        "source": "patients.csv",
        "transformation": "Direct mapping"
    },

    "gender": {
        "source": "patients.csv",
        "transformation": "Standardized using title case"
    },

    "city": {
        "source": "patients.csv",
        "transformation": "Standardized using title case"
    }

}

with open(
    "reports/column_lineage.json",
    "w"
) as file:

    json.dump(column_lineage, file, indent=4)

print("Column lineage generated!")