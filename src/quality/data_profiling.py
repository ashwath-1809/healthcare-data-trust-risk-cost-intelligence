import pandas as pd
import numpy as np

# Load healthcare dataset
df = pd.read_csv("data/synthetic/patients.csv")

# 1. Dataset information
print("\n--- DATASET INFORMATION ---")
print(df.info())

# 2. Find missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 3. Total missing values
print("\nTotal Missing Values:")
print(df.isnull().sum().sum())

# 4. Find duplicates
print("\n--- DUPLICATES ---")
print(df.duplicated().sum())

# 5. Check data types
print("\n--- DATA TYPES ---")
print(df.dtypes)

# 6. Statistical summary
print("\n--- STATISTICAL SUMMARY ---")
print(df.describe())

# 7. Find invalid ages
print("\n--- INVALID AGE RECORDS ---")

invalid_age = df[
    (df["age"] < 18) |
    (df["age"] > 89)
]

print(invalid_age)

# Handling missing values

print("\nMissing values before cleaning:")
print(df.isnull().sum())

# Fill missing age with median
df["age"] = df["age"].fillna(df["age"].median())

print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("Duplicates before cleaning:", df.duplicated().sum())

df = df.drop_duplicates()

print("Duplicates after cleaning:", df.duplicated().sum())

# Standardize gender
df["gender"] = df["gender"].str.strip().str.title()

# Standardize city
df["city"] = df["city"].str.strip().str.title()

print(df[["gender", "city"]].head(10))

import pandas as pd

df = pd.read_csv("data/synthetic/encounters.csv")

Q1 = df["waiting_time"].quantile(0.25)
Q3 = df["waiting_time"].quantile(0.75)

IQR = Q3 - Q1

lower_bound = Q1 - (1.5 * IQR)
upper_bound = Q3 + (1.5 * IQR)

outliers = df[
    (df["waiting_time"] < lower_bound) |
    (df["waiting_time"] > upper_bound)
]

print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)

print("Lower Bound:", lower_bound)
print("Upper Bound:", upper_bound)

print("\nOutlier Records:")
print(outliers)

import matplotlib.pyplot as plt
import seaborn as sns

sns.boxplot(x=df["waiting_time"])

plt.title("Hospital Patient Waiting Time")
plt.xlabel("Waiting Time (Minutes)")

plt.show()

Q1 = df["waiting_time"].quantile(0.25)
Q2 = df["waiting_time"].median()
Q3 = df["waiting_time"].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

print("Q1:", Q1)
print("Median:", Q2)
print("Q3:", Q3)
print("IQR:", IQR)

print("Lower Bound:", lower)
print("Upper Bound:", upper)

print("Outliers:", 
      df[(df["waiting_time"] < lower) |
         (df["waiting_time"] > upper)].shape[0])

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

encounters = pd.read_csv("data/synthetic/encounters.csv")
departments = pd.read_csv("data/synthetic/departments.csv")

# Join datasets
df = pd.merge(
    encounters,
    departments,
    on="department_id",
    how="left"
)

print(df.head())

department_waiting = df.groupby(
    "department_name"
)["waiting_time"].mean().reset_index()

print(department_waiting)

plt.figure(figsize=(10, 5))

sns.barplot(
    data=department_waiting,
    x="department_name",
    y="waiting_time"
)

plt.title("Average Patient Waiting Time by Department")
plt.xlabel("Hospital Department")
plt.ylabel("Average Waiting Time (Minutes)")

plt.xticks(rotation=30)
plt.tight_layout()
plt.show()

import pandas as pd

# Load encounters dataset
df = pd.read_csv("data/synthetic/encounters.csv")

# Select numerical columns
numerical_data = df[
    ["waiting_time", "length_of_stay", "patient_id"]
]

# Calculate correlation
correlation = numerical_data.corr()

print("Correlation Matrix:")
print(correlation)

import matplotlib.pyplot as plt
import seaborn as sns

plt.figure(figsize=(8, 5))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Healthcare Data Correlation Analysis")

plt.show()