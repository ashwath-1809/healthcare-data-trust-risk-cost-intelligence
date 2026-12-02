import pandas as pd
import numpy as np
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

# Reproducible synthetic simulation
rng = np.random.default_rng(42)

# Simulated probability based on selected features
logit = (
    -3.0
    + 0.025 * df["age"]
    + 0.15 * df["length_of_stay"]
    + 0.002 * df["waiting_time"]
    + 0.20 * (df["admission_type"] == "Referral")
)

probability = 1 / (1 + np.exp(-logit))

# Generate synthetic binary outcomes
df["readmitted_30_days"] = rng.binomial(
    1, probability
)

# Save
df.to_csv(DATA_PATH, index=False)

print("SYNTHETIC TARGET GENERATED")
print("--------------------------")
print(df["readmitted_30_days"].value_counts())
print("\nReadmission rate:")
print(df["readmitted_30_days"].mean() * 100, "%")

print("\nDataset shape:", df.shape)