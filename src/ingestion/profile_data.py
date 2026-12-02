import pandas as pd
import os

folder = "data/synthetic"

for file in os.listdir(folder):

    if file.endswith(".csv"):

        df = pd.read_csv(
            os.path.join(folder, file)
        )

        print("\nDataset:", file)
        print("Rows:", df.shape[0])
        print("Columns:", df.shape[1])

        print("\nData Types:")
        print(df.dtypes)

        print("\nMissing Values:")
        print(df.isnull().sum())

        print("\n--------------------------------")