import pandas as pd
import os

SOURCE_PATH = "data/synthetic"

reports = []

for file in os.listdir(SOURCE_PATH):

    if file.endswith(".csv"):

        path = os.path.join(SOURCE_PATH, file)

        df = pd.read_csv(path)

        report = {

            "Dataset": file,

            "Rows": len(df),

            "Columns": len(df.columns),

            "Missing Values": df.isnull().sum().sum(),

            "Duplicate Rows": df.duplicated().sum(),

            "Memory Usage (KB)": round(
                df.memory_usage(deep=True).sum() / 1024, 2
            )

        }

        reports.append(report)


# Convert reports into DataFrame

report_df = pd.DataFrame(reports)

print(report_df)

# Export report

report_df.to_csv(
    "reports/baseline_profiling_report.csv",
    index=False
)

print("\nProfiling report generated successfully!")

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
            "Rows": len(df),
            "Columns": len(df.columns),
            "Missing Values": df.isnull().sum().sum(),
            "Duplicates": df.duplicated().sum(),
            "Memory KB": round(
                df.memory_usage(deep=True).sum() / 1024, 2
            )
        })

report = pd.DataFrame(reports)

print(report)

report.to_csv(
    "reports/baseline_profiling_report.csv",
    index=False
)

print("\nBaseline report generated!")