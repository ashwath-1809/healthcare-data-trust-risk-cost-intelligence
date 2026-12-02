import pandas as pd
import os

# Project directory
BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../../")
)

DATA_DIR = os.path.join(BASE_DIR, "data", "synthetic")
PROCESSED_DIR = os.path.join(BASE_DIR, "data", "processed")

os.makedirs(PROCESSED_DIR, exist_ok=True)

# Load datasets
patients = pd.read_csv(
    os.path.join(DATA_DIR, "patients.csv")
)

encounters = pd.read_csv(
    os.path.join(DATA_DIR, "encounters.csv")
)

# Merge using patient_id
df = pd.merge(
    encounters,
    patients,
    on="patient_id",
    how="inner"
)

# Select model features
df = df[
    [
        "encounter_id",
        "patient_id",
        "age",
        "gender",
        "department_id",
        "admission_type",
        "length_of_stay",
        "waiting_time"
    ]
]

# Save merged dataset
output_path = os.path.join(
    PROCESSED_DIR,
    "readmission_model_dataset.csv"
)

df.to_csv(output_path, index=False)

print("DATASET PREPARATION COMPLETE")
print("--------------------------------")
print("Shape:", df.shape)
print("\nFirst 5 records:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())

print("\nSaved to:", output_path)