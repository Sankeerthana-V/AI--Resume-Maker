# schema.py

resume_schema = {
    "name": "",
    "email": "",
    "phone": "",
    "linkedin": "",

    "summary": "",

    "skills": [],

    "education": [
        {
            "degree": "",
            "institution": "",
            "year": ""
        }
    ],

    "experience": [
        {
            "company": "",
            "role": "",
            "duration": "",
            "responsibilities": []
        }
    ],

    "projects": [
        {
            "title": "",
            "description": "",
            "technologies": []
        }
    ]
}

REQUIRED_FIELDS = [
    "name",
    "email",
    "phone",
    "linkedin",
    "summary",
    "skills",
    "education",
    "experience",
    "projects",
]


def validate_resume_json(data):
    """
    Validate generated resume JSON shape.
    Returns (is_valid: bool, errors: list[str]).
    """
    errors = []

    if not isinstance(data, dict):
        return False, ["Resume data must be a JSON object."]

    for field in REQUIRED_FIELDS:
        if field not in data:
            errors.append(f"Missing required field: {field}")

    if errors:
        return False, errors

    string_fields = ["name", "email", "phone", "linkedin", "summary"]
    for field in string_fields:
        if not isinstance(data.get(field), str):
            errors.append(f"Field '{field}' must be a string.")

    if not isinstance(data.get("skills"), list):
        errors.append("Field 'skills' must be a list.")

    if not isinstance(data.get("education"), list):
        errors.append("Field 'education' must be a list.")
    else:
        for idx, item in enumerate(data["education"], start=1):
            if not isinstance(item, dict):
                errors.append(f"education[{idx}] must be an object.")
                continue
            for key in ["degree", "institution", "year"]:
                if key not in item:
                    errors.append(f"education[{idx}] missing '{key}'.")

    if not isinstance(data.get("experience"), list):
        errors.append("Field 'experience' must be a list.")
    else:
        for idx, item in enumerate(data["experience"], start=1):
            if not isinstance(item, dict):
                errors.append(f"experience[{idx}] must be an object.")
                continue
            for key in ["company", "role", "duration", "responsibilities"]:
                if key not in item:
                    errors.append(f"experience[{idx}] missing '{key}'.")

    if not isinstance(data.get("projects"), list):
        errors.append("Field 'projects' must be a list.")
    else:
        for idx, item in enumerate(data["projects"], start=1):
            if not isinstance(item, dict):
                errors.append(f"projects[{idx}] must be an object.")
                continue
            for key in ["title", "description", "technologies"]:
                if key not in item:
                    errors.append(f"projects[{idx}] missing '{key}'.")

    return len(errors) == 0, errors
