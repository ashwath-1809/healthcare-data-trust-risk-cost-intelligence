import pandas as pd

glossary = {

    "Patient Volume": {
        "definition": "Total number of patient records",
        "category": "Operational Analytics"
    },

    "Average Waiting Time": {
        "definition": "Average time patients wait for service",
        "category": "Operational Analytics"
    },

    "Readmission Rate": {
        "definition": "Percentage of eligible discharged patients readmitted within a defined period",
        "category": "Clinical Analytics"
    },

    "Data Quality Score": {
        "definition": "Measure of compliance with defined data quality rules",
        "category": "Data Governance"
    },

    "Data Freshness": {
        "definition": "How recently data was received or updated",
        "category": "Data Observability"
    }

}

df = pd.DataFrame.from_dict(
    glossary,
    orient="index"
)

df.index.name = "Business Term"

print(df)

df.to_csv(
    "reports/business_glossary.csv"
)

print("\nBusiness glossary generated!")