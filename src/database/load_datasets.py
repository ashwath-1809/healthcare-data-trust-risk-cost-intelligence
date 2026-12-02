import os
import pandas as pd
import mysql.connector
from getpass import getpass
from mysql.connector import Error

# Project paths
PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../../")
)

DATA_DIR = os.path.join(PROJECT_ROOT, "data", "synthetic")

# MySQL connection
password = getpass("Enter MySQL root password: ")

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password=password,
    database="healthcare_data_trust",
    port=3306
)

cursor = connection.cursor()

# CSV datasets
datasets = [
    "patients",
    "departments",
    "encounters",
    "appointments",
    "lab_results",
    "claims",
    "readmission_predictions",
    "cloud_usage",
    "quality_events"
]


def create_table(df, table_name):

    columns = []

    for column in df.columns:

        if pd.api.types.is_integer_dtype(df[column]):
            data_type = "BIGINT"

        elif pd.api.types.is_float_dtype(df[column]):
            data_type = "DOUBLE"

        else:
            data_type = "VARCHAR(255)"

        columns.append(f"`{column}` {data_type}")

    query = f"""
    CREATE TABLE IF NOT EXISTS `{table_name}` (
        {", ".join(columns)}
    )
    """

    cursor.execute(query)


def load_dataset(table_name):

    file_path = os.path.join(
        DATA_DIR,
        f"{table_name}.csv"
    )

    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        return

    df = pd.read_csv(file_path)

    # Create table
    create_table(df, table_name)

    # Replace existing rows to avoid duplicate imports
    cursor.execute(f"DELETE FROM `{table_name}`")

    # Prepare insert query
    columns = ", ".join(
        f"`{column}`" for column in df.columns
    )

    placeholders = ", ".join(["%s"] * len(df.columns))

    query = f"""
    INSERT INTO `{table_name}` ({columns})
    VALUES ({placeholders})
    """

    records = [
        tuple(
            None if pd.isna(value) else value
            for value in row
        )
        for row in df.itertuples(index=False, name=None)
    ]

    cursor.executemany(query, records)

    connection.commit()

    print(
        f"{table_name}: {len(records)} records loaded successfully"
    )


try:

    for dataset in datasets:
        load_dataset(dataset)

    print("\nAll datasets processed successfully!")

except Error as error:

    connection.rollback()
    print("MySQL Error:", error)

except Exception as error:

    connection.rollback()
    print("Error:", error)

finally:

    cursor.close()
    connection.close()

    print("MySQL connection closed.")