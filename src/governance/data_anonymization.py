import pandas as pd

df = pd.read_csv(
    "data/synthetic/patients.csv"
)

# Remove direct identifiers

anonymous_df = df.drop(
    columns=["patient_id"]
)

# Group ages into ranges

anonymous_df["age_group"] = pd.cut(
    anonymous_df["age"],
    bins=[17, 30, 45, 60, 100],
    labels=[
        "18-30",
        "31-45",
        "46-60",
        "Above 60"
    ]
)

# Remove exact age

anonymous_df = anonymous_df.drop(
    columns=["age"]
)

print(anonymous_df.head())

anonymous_df.to_csv(
    "data/processed/anonymized_patients.csv",
    index=False
)

print("\nAnonymized dataset generated!")