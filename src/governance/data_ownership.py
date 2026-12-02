import pandas as pd

ownership = {

    "patients": {
        "owner": "Hospital Administration",
        "steward": "Patient Data Steward"
    },

    "encounters": {
        "owner": "Operations Department",
        "steward": "Operations Data Steward"
    },

    "lab_results": {
        "owner": "Laboratory Department",
        "steward": "Laboratory Data Steward"
    },

    "claims": {
        "owner": "Finance Department",
        "steward": "Finance Data Steward"
    },

    "cloud_usage": {
        "owner": "IT Department",
        "steward": "Cloud Operations Team"
    }

}

df = pd.DataFrame.from_dict(
    ownership,
    orient="index"
)

df.index.name = "Dataset"

print(df)

df.to_csv(
    "reports/data_ownership.csv"
)

print("\nOwnership report generated!")