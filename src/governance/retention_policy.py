import pandas as pd

retention = {

    "patients": {
        "retention_period": "As per applicable legal policy",
        "action": "Review and authorized deletion"
    },

    "encounters": {
        "retention_period": "As per applicable legal policy",
        "action": "Review and authorized deletion"
    },

    "appointments": {
        "retention_period": "As per applicable legal policy",
        "action": "Review and authorized deletion"
    },

    "quality_events": {
        "retention_period": "Project-defined monitoring period",
        "action": "Archive or delete after review"
    },

    "cloud_usage": {
        "retention_period": "Project-defined reporting period",
        "action": "Archive"
    }

}

df = pd.DataFrame.from_dict(
    retention,
    orient="index"
)

df.index.name = "Dataset"

print(df)

df.to_csv(
    "reports/retention_policy.csv"
)

print("\nRetention policy generated!")