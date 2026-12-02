import pandas as pd
import numpy as np
import os

from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, roc_auc_score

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

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Train model
model = make_pipeline(
    StandardScaler(),
    LogisticRegression(max_iter=1000, random_state=42)
)

model.fit(X_train, y_train)

# Generate predictions
predictions = model.predict(X_test)
probabilities = model.predict_proba(X_test)[:, 1]

# Create monitoring dataset
monitoring_df = X_test.copy()

monitoring_df["Actual_Readmission"] = y_test.values
monitoring_df["Predicted_Readmission"] = predictions
monitoring_df["Risk_Score"] = probabilities

# Assign risk categories
monitoring_df["Risk_Category"] = pd.cut(
    probabilities,
    bins=[-0.001, 0.30, 0.70, 1.0],
    labels=["Low", "Medium", "High"]
)

# Calculate monitoring metrics
accuracy = accuracy_score(y_test, predictions)
auc = roc_auc_score(y_test, probabilities)

average_risk = probabilities.mean()

high_risk_count = (
    monitoring_df["Risk_Category"] == "High"
).sum()

high_risk_percentage = (
    high_risk_count / len(monitoring_df)
) * 100

# Display results
print("\nMODEL MONITORING REPORT")
print("-----------------------")

print("Total Predictions:", len(monitoring_df))
print("Model Accuracy:", round(accuracy * 100, 2), "%")
print("ROC-AUC:", round(auc, 3))

print("Average Risk Score:", round(average_risk, 3))

print(
    "High Risk Predictions:",
    high_risk_count
)

print(
    "High Risk Percentage:",
    round(high_risk_percentage, 2),
    "%"
)

print("\nRisk Category Distribution:")
print(monitoring_df["Risk_Category"].value_counts())

# Save prediction-level report
monitoring_df.to_csv(
    os.path.join(REPORT_DIR, "model_monitoring_report.csv"),
    index=False
)

# Save summary report
summary = pd.DataFrame([{
    "Total Predictions": len(monitoring_df),
    "Accuracy": accuracy,
    "ROC_AUC": auc,
    "Average Risk Score": average_risk,
    "High Risk Count": high_risk_count,
    "High Risk Percentage": high_risk_percentage
}])

summary.to_csv(
    os.path.join(REPORT_DIR, "model_monitoring_summary.csv"),
    index=False
)

print("\nReports generated successfully!")
print("Location:", REPORT_DIR)