from __future__ import annotations

import sys

from llm_service import generate_resume_json
from schema import validate_resume_json
from template_engine import render_resume_html
from utils import clean_list_input, extract_keywords


def read_multiline_input(label: str, end_token: str = "END") -> str:
    """Read multiline text from CLI until end_token is entered."""
    print(
        f"{label} (paste multiple lines, including blank lines, then type "
        f"'{end_token}' on a new line. Windows alternative: Ctrl+Z then Enter):"
    )
    lines = []
    while True:
        line = sys.stdin.readline()
        if line == "":
            # EOF reached (Ctrl+Z + Enter on Windows)
            break
        line = line.rstrip("\n")
        stripped = line.strip()
        if stripped.upper() == end_token.upper():
            break
        lines.append(line)
    return "\n".join(lines).strip()


def collect_user_input() -> tuple[dict, dict, int]:
    """Collect job and candidate details from CLI."""
    print("\n=== AI Resume Maker (MVP) ===\n")

    company_name = input("Company name: ").strip()
    job_role = input("Job role/title: ").strip()
    job_description = read_multiline_input("Job description")

    print("\nEnter candidate details:")
    name = input("Name: ").strip()
    email = input("Email: ").strip()
    phone = input("Phone: ").strip()
    linkedin = input("LinkedIn URL: ").strip()
    education_text = input("Education (comma/newline separated): ").strip()
    skills_text = input("Skills (comma/newline separated): ").strip()
    experience_text = read_multiline_input("Experience")
    projects_text = read_multiline_input("Projects")

    template_number = 1
    while True:
        raw = input("Choose template number (1-4): ").strip()
        if raw in {"1", "2", "3", "4"}:
            template_number = int(raw)
            break
        print("Please enter a valid template number: 1, 2, 3, or 4.")

    candidate_data = {
        "name": name,
        "email": email,
        "phone": phone,
        "linkedin": linkedin,
        "education_raw": clean_list_input(education_text),
        "skills_raw": clean_list_input(skills_text),
        "experience_raw": clean_list_input(experience_text),
        "projects_raw": clean_list_input(projects_text),
    }

    job_data = {
        "company_name": company_name,
        "job_role": job_role,
        "job_description": job_description,
        "keywords": extract_keywords(job_description),
    }

    return candidate_data, job_data, template_number


def main():
    candidate_data, job_data, template_number = collect_user_input()

    try:
        resume_json = generate_resume_json(candidate_data, job_data)
    except Exception as exc:
        print(f"\n[ERROR] Failed to generate resume JSON: {exc}")
        return

    is_valid, errors = validate_resume_json(resume_json)
    if not is_valid:
        print("\n[ERROR] Resume JSON validation failed:")
        for err in errors:
            print(f"- {err}")
        return

    try:
        output_path = render_resume_html(resume_json, template_number)
    except Exception as exc:
        print(f"\n[ERROR] Failed to render template: {exc}")
        return

    print("\nResume generated successfully.")
    print(f"Output file: {output_path}")
    print("TODO: Add DOCX/PDF export support in a future update.")


if __name__ == "__main__":
    main()
