import pandas as pd
import os

from sklearn.model_selection import train_test_split

BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../../")
)

DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "readmission_encoded.csv"
)

df = pd.read_csv(DATA_PATH)

# Separate features and target
X = df.drop(columns=["readmitted_30_days"])
y = df["readmitted_30_days"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("TRAIN-TEST SPLIT COMPLETE")
print("--------------------------")

print("Training features:", X_train.shape)
print("Testing features:", X_test.shape)

print("\nTraining target distribution:")
print(y_train.value_counts())

print("\nTesting target distribution:")
print(y_test.value_counts())

print("\nTraining percentage:", len(X_train) / len(df) * 100)
print("Testing percentage:", len(X_test) / len(df) * 100)