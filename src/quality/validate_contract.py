import pandas as pd
import yaml

from jsonschema import Draft202012Validator, FormatChecker

# Load contract
with open(
    "contracts/patients_contract.yaml",
    "r"
) as file:

    contract = yaml.safe_load(file)

# Extract schema
schema = contract["contract"]["schema"]

# Load healthcare dataset
df = pd.read_csv(
    "data/synthetic/patients.csv"
)

# Check required columns
required_columns = schema["required"]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:

    print("Missing columns:", missing_columns)

else:

    print("All required columns are present.")

    validator = Draft202012Validator(
        schema,
        format_checker=FormatChecker()
    )

    errors = []

    # Validate individual records
    for index, row in df.iterrows():

        record = row.to_dict()

        for error in validator.iter_errors(record):

            errors.append({
                "row": index,
                "column": ".".join(
                    str(x) for x in error.absolute_path
                ),
                "error": error.message
            })

    # Check primary key uniqueness
    primary_key = contract["contract"]["primary_key"]

    for key in primary_key:

        duplicate_count = df[key].duplicated().sum()

        if duplicate_count > 0:

            errors.append({
                "row": "Dataset",
                "column": key,
                "error": f"{duplicate_count} duplicate keys found"
            })

    # Display results
    print("\nCONTRACT VALIDATION RESULTS")

    if errors:

        print("\nContract validation FAILED")

        for error in errors:
            print(error)

    else:

        print("\nContract validation PASSED")