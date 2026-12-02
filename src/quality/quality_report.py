import pandas as pd

df = pd.read_csv("data/synthetic/patients.csv")

# Completeness
missing_count = df.isnull().sum().sum()

total_cells = df.size

completeness = (
    (total_cells - missing_count) / total_cells
) * 100

# Uniqueness
duplicate_count = df["patient_id"].duplicated().sum()

uniqueness = (
    (len(df) - duplicate_count) / len(df)
) * 100

# Validity
invalid_age_count = (
    (df["age"] < 18) | (df["age"] > 89)
).sum()

validity = (
    (len(df) - invalid_age_count) / len(df)
) * 100

# Quality report
report = pd.DataFrame({
    "Dimension": [
        "Completeness",
        "Uniqueness",
        "Validity"
    ],

    "Score": [
        completeness,
        uniqueness,
        validity
    ]
})

print(report)

report.to_csv(
    "reports/data_quality_report.csv",
    index=False
)

print("\nQuality report generated!")