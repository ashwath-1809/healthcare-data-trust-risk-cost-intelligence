import pandas as pd

df = pd.read_csv("data/synthetic/patients.csv")

# Check missing values
missing = df.isnull().sum()

print("COMPLETENESS CHECK")
print("------------------")

for column, value in missing.items():

    print(column, ":", value)

# Calculate completeness percentage
total_cells = df.size
missing_cells = df.isnull().sum().sum()

completeness = (
    (total_cells - missing_cells) / total_cells
) * 100

print("\nCompleteness Score:", round(completeness, 2), "%")

# Age validation

invalid_age = df[
    (df["age"] < 18) |
    (df["age"] > 89)
]

# Gender validation

invalid_gender = df[
    ~df["gender"].isin(["Male", "Female"])
]

# City validation

valid_cities = [
    "Chennai",
    "Mumbai",
    "Delhi",
    "Bangalore"
]

invalid_city = df[
    ~df["city"].isin(valid_cities)
]

print("Invalid age records:", len(invalid_age))
print("Invalid gender records:", len(invalid_gender))
print("Invalid city records:", len(invalid_city))

# Check duplicate patient IDs

duplicate_ids = df[
    df["patient_id"].duplicated(keep=False)
]

print("Duplicate Patient IDs:")
print(duplicate_ids)

print("Total duplicate IDs:", len(duplicate_ids))

patients = pd.read_csv(
    "data/synthetic/patients.csv"
)

encounters = pd.read_csv(
    "data/synthetic/encounters.csv"
)

departments = pd.read_csv(
    "data/synthetic/departments.csv"
)

# Check patient references
invalid_patients = encounters[
    ~encounters["patient_id"].isin(
        patients["patient_id"]
    )
]

# Check department references
invalid_departments = encounters[
    ~encounters["department_id"].isin(
        departments["department_id"]
    )
]

print("Invalid patient references:",
      len(invalid_patients))

print("Invalid department references:",
      len(invalid_departments))