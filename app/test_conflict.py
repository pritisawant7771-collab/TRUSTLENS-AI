
from app.main import compare_evidence


def check_status(main_fields, source_fields):
    results = compare_evidence(main_fields, source_fields)

    statuses = [item["status"] for item in results]

    if "CONFLICTING" in statuses:
        return "CONFLICTING"

    if "UNKNOWN" in statuses:
        return "UNKNOWN"

    return "SUPPORTED"


# Test 1: SUPPORTED
main1 = {
    "organization": "CodeTech Innovations",
    "role": "Python Developer Intern",
    "deadline": "30 December 2026"
}

source1 = {
    "organization": "CodeTech Innovations",
    "role": "Python Developer Intern",
    "deadline": "30 December 2026"
}


# Test 2: CONFLICTING
main2 = {
    "organization": "CodeTech Innovations",
    "role": "Python Developer Intern",
    "deadline": "30 December 2026"
}

source2 = {
    "organization": "CodeTech Innovations",
    "role": "Python Developer Intern",
    "deadline": "25 December 2026"
}


# Test 3: UNKNOWN
main3 = {
    "organization": "CodeTech Innovations",
    "role": "Python Developer Intern",
    "deadline": "30 December 2026"
}

source3 = {
    "organization": None,
    "role": None,
    "deadline": None
}


print("TEST 1:", check_status(main1, source1))
print("TEST 2:", check_status(main2, source2))
print("TEST 3:", check_status(main3, source3))
