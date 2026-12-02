roles = {

    "Administrator": {
        "patients": ["read", "write"],
        "encounters": ["read", "write"],
        "claims": ["read", "write"]
    },

    "Data Analyst": {
        "patients": ["read_masked"],
        "encounters": ["read"],
        "claims": []
    },

    "Finance Analyst": {
        "patients": [],
        "encounters": [],
        "claims": ["read"]
    }

}


def check_access(role, dataset, permission):

    if role not in roles:
        return False

    if dataset not in roles[role]:
        return False

    return permission in roles[role][dataset]


print(
    "Analyst accessing patient records:",
    check_access(
        "Data Analyst",
        "patients",
        "read"
    )
)

print(
    "Analyst accessing claims:",
    check_access(
        "Data Analyst",
        "claims",
        "read"
    )
)

print(
    "Finance accessing claims:",
    check_access(
        "Finance Analyst",
        "claims",
        "read"
    )
)