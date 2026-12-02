import pandas as pd
import os

folder = "data/synthetic"

reports = []

for file in os.listdir(folder):

    if file.endswith(".csv"):

        df = pd.read_csv(
            os.path.join(folder, file)
        )

        reports.append({

            "Dataset": file,

            "Record Count": len(df),

            "Column Count": len(df.columns),

            "Missing Values": df.isnull().sum().sum(),

            "Duplicate Records": df.duplicated().sum(),

            "Memory KB": round(
                df.memory_usage(deep=True).sum() / 1024, 2
            )

        })

report = pd.DataFrame(reports)

print(report)

report.to_csv(
    "reports/observability_report.csv",
    index=False
)

print("\nObservability report generated!")