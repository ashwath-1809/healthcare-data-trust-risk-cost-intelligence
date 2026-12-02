import pandas as pd
import os

# Source directory
SOURCE_PATH = "data/synthetic"

# Store datasets
healthcare_data = {}

# Read all CSV files
for file in os.listdir(SOURCE_PATH):

    if file.endswith(".csv"):

        file_path = os.path.join(SOURCE_PATH, file)

        dataset_name = file.replace(".csv", "")

        df = pd.read_csv(file_path)

        healthcare_data[dataset_name] = df

        print(f"Successfully loaded: {dataset_name}")

        print("Rows:", df.shape[0])
        print("Columns:", df.shape[1])

        print("--------------------------------")

print("\nTotal datasets loaded:", len(healthcare_data))