import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

DATA_DIR = BASE_DIR / "data" / "synthetic"

for file in DATA_DIR.glob("*.csv"):

    df = pd.read_csv(file, nrows=0)

    print("\nDataset:", file.stem)

    print("Columns:", list(df.columns))