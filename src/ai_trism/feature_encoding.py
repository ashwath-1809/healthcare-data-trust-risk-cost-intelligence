import pandas as pd
import os

BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../../")
)

DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "readmission_model_dataset.csv"
)

df = pd.read_csv(DATA_PATH)

# Remove identifiers from model features
df = df.drop(columns=["encounter_id", "patient_id"])

# Convert categorical columns
categorical_columns = [
    "gender",
    "admission_type",
    "department_id"
]

df = pd.get_dummies(
    df,
    columns=categorical_columns,
    drop_first=True,
    dtype=int
)

# Separate features and target
X = df.drop(columns=["readmitted_30_days"])
y = df["readmitted_30_days"]

# Save encoded dataset
output_path = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "readmission_encoded.csv"
)

df.to_csv(output_path, index=False)

print("FEATURE ENCODING COMPLETE")
print("--------------------------")
print("Feature shape:", X.shape)
print("Target shape:", y.shape)

print("\nEncoded columns:")
print(X.columns.tolist())

print("\nTarget distribution:")
print(y.value_counts())

print("\nSaved to:", output_path)