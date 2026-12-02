# Define roles and permissions

roles = {

    "Administrator": [
        "read",
        "write",
        "delete",
        "manage_access"
    ],

    "Data Analyst": [
        "read",
        "analyze"
    ],

    "Doctor": [
        "read_clinical_data"
    ],

    "Finance Analyst": [
        "read_claims",
        "analyze_claims"
    ]

}


def check_permission(role, permission):

    if role not in roles:

        return False

    return permission in roles[role]


# Test access

print(
    "Analyst read permission:",
    check_permission("Data Analyst", "read")
)

print(
    "Analyst delete permission:",
    check_permission("Data Analyst", "delete")
)

print(
    "Finance read claims:",
    check_permission("Finance Analyst", "read_claims")
)