import pandas as pd
import os
import shap
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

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

# Train-test split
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

# Transform data using fitted scaler
scaler = model.named_steps["standardscaler"]

X_train_scaled = pd.DataFrame(
    scaler.transform(X_train),
    columns=X_train.columns
)

X_test_scaled = pd.DataFrame(
    scaler.transform(X_test),
    columns=X_test.columns
)

# Explain Logistic Regression
explainer = shap.LinearExplainer(
    model.named_steps["logisticregression"],
    X_train_scaled
)

shap_values = explainer(X_test_scaled)

# Global feature importance
importance = pd.DataFrame({
    "Feature": X_test.columns,
    "Mean Absolute SHAP": abs(shap_values.values).mean(axis=0)
})

importance = importance.sort_values(
    by="Mean Absolute SHAP",
    ascending=False
)

print("\nSHAP FEATURE IMPORTANCE")
print("-----------------------")
print(importance.to_string(index=False))

importance.to_csv(
    os.path.join(REPORT_DIR, "shap_feature_importance.csv"),
    index=False
)

# SHAP summary plot
shap.summary_plot(
    shap_values,
    X_test_scaled,
    show=False
)

plt.tight_layout()

plt.savefig(
    os.path.join(REPORT_DIR, "shap_summary.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nSHAP analysis completed.")
print("Reports saved in:", REPORT_DIR)