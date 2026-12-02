import pandas as pd
import numpy as np
import os

from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix

BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../../")
)

DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "readmission_encoded.csv"
)

REPORT_DIR = os.path.join(BASE_DIR, "reports")
os.makedirs(REPORT_DIR, exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_PATH)

X = df.drop(columns=["readmitted_30_days"])
y = df["readmitted_30_days"]

# Retain gender separately for group-wise analysis
gender = X["gender_Male"].map({
    0: "Female",
    1: "Male"
})

# Train-test split
X_train, X_test, y_train, y_test, gender_train, gender_test = (
    train_test_split(
        X,
        y,
        gender,
        test_size=0.20,
        random_state=42,
        stratify=y
    )
)

# Train model
model = make_pipeline(
    StandardScaler(),
    LogisticRegression(max_iter=1000, random_state=42)
)

model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

results = []

# Calculate metrics separately for each gender
for group in ["Female", "Male"]:

    mask = gender_test == group

    actual = y_test[mask]
    predicted = y_pred[mask]

    tn, fp, fn, tp = confusion_matrix(
        actual,
        predicted,
        labels=[0, 1]
    ).ravel()

    total = len(actual)

    accuracy = accuracy_score(actual, predicted)

    prediction_rate = predicted.mean()

    tpr = tp / (tp + fn) if (tp + fn) > 0 else np.nan

    fpr = fp / (fp + tn) if (fp + tn) > 0 else np.nan

    fnr = fn / (fn + tp) if (fn + tp) > 0 else np.nan

    results.append({
        "Gender": group,
        "Records": total,
        "Prediction Rate": prediction_rate,
        "Accuracy": accuracy,
        "TPR": tpr,
        "FPR": fpr,
        "FNR": fnr
    })

# Create fairness report
report = pd.DataFrame(results)

# Demographic parity difference
dp_difference = (
    report["Prediction Rate"].max()
    - report["Prediction Rate"].min()
)

print("\nAI FAIRNESS ASSESSMENT")
print("----------------------")

print(report.to_string(index=False))

print(
    "\nDemographic Parity Difference:",
    round(dp_difference, 4)
)

# Save report
output_path = os.path.join(
    REPORT_DIR,
    "fairness_report.csv"
)

report.to_csv(output_path, index=False)

print("\nReport saved to:", output_path)