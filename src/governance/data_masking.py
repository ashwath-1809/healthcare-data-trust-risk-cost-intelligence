import pandas as pd

data = {

    "patient_id": [101, 102, 103, 104, 105],

    "patient_name": [
        "Arun",
        "Karthik",
        "Priya",
        "Rahul",
        "Sneha"
    ],

    "phone_number": [
        "9876543210",
        "9876543211",
        "9876543212",
        "9876543213",
        "9876543214"
    ],

    "age": [25, 32, 45, 28, 56],

    "department": [
        "Cardiology",
        "Neurology",
        "Orthopaedics",
        "Emergency",
        "Cardiology"
    ]

}

df = pd.DataFrame(data)

print(df)

# Mask patient names

df["patient_name"] = "MASKED"

# Mask phone numbers

df["phone_number"] = df["phone_number"].str[:2] + "XXXXXXXX"

print("\nMasked Dataset:")

print(df)