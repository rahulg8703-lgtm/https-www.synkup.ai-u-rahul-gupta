REQUIRED_FIELDS = [
    "name",
    "email",
    "phone",
    "education",
    "college",
    "skills",
    "projects",
    "experience",
    "cgpa"
]


def validate_candidate(candidate_data):

    missing_fields = []

    for field in REQUIRED_FIELDS:

        value = candidate_data.get(field)

        if (
            value is None
            or value == ""
            or value == "Not Available"
            or value == []
        ):
            missing_fields.append(field)

    result = {
        "candidate_data": candidate_data,
        "missing_fields": missing_fields,
        "is_complete": len(missing_fields) == 0
    }

    return result


if __name__ == "__main__":

    sample_candidate = {
        "name": "Rahul Gupta",
        "email": "rahul@example.com",
        "phone": "9876543210",
        "education": "M.Sc Computer Science",
        "college": "Panjab University",
        "skills": ["Python", "SQL"],
        "projects": [],
        "experience": "Fresher",
        "cgpa": "Not Available"
    }

    result = validate_candidate(sample_candidate)

    print("Candidate Validation Result:")
    print(result)

    print("\nMissing Fields:")

    for field in result["missing_fields"]:
        print("-", field)

    print("\nProfile Complete:", result["is_complete"])