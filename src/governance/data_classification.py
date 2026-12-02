import pandas as pd

# Define dataset classifications

classification = {

    "patients": "CONFIDENTIAL",

    "encounters": "CONFIDENTIAL",

    "appointments": "CONFIDENTIAL",

    "lab_results": "CONFIDENTIAL",

    "claims": "CONFIDENTIAL",

    "departments": "PUBLIC",

    "cloud_usage": "INTERNAL",

    "quality_events": "INTERNAL"

}

# Display classification

print("HEALTHCARE DATA CLASSIFICATION")
print("--------------------------------")

for dataset, category in classification.items():

    print(dataset, ":", category)