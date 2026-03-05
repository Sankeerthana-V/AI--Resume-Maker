from __future__ import annotations

import json

from openai import OpenAI

from config import OPENAI_API_KEY, OPENAI_MODEL, RESUME_PROMPT_PATH
from schema import REQUIRED_FIELDS, validate_resume_json
from utils import read_text_file


def _json_schema_for_response() -> dict:
    """JSON schema passed to OpenAI for strict output."""
    return {
        "name": "resume",
        "strict": True,
        "schema": {
            "type": "object",
            "required": REQUIRED_FIELDS,
            "additionalProperties": False,
            "properties": {
                "name": {"type": "string"},
                "email": {"type": "string"},
                "phone": {"type": "string"},
                "linkedin": {"type": "string"},
                "summary": {"type": "string"},
                "skills": {"type": "array", "items": {"type": "string"}},
                "education": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "required": ["degree", "institution", "year"],
                        "additionalProperties": False,
                        "properties": {
                            "degree": {"type": "string"},
                            "institution": {"type": "string"},
                            "year": {"type": "string"},
                        },
                    },
                },
                "experience": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "required": ["company", "role", "duration", "responsibilities"],
                        "additionalProperties": False,
                        "properties": {
                            "company": {"type": "string"},
                            "role": {"type": "string"},
                            "duration": {"type": "string"},
                            "responsibilities": {
                                "type": "array",
                                "items": {"type": "string"},
                            },
                        },
                    },
                },
                "projects": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "required": ["title", "description", "technologies"],
                        "additionalProperties": False,
                        "properties": {
                            "title": {"type": "string"},
                            "description": {"type": "string"},
                            "technologies": {
                                "type": "array",
                                "items": {"type": "string"},
                            },
                        },
                    },
                },
            },
        },
    }


def generate_resume_json(candidate_data: dict, job_data: dict) -> dict:
    """
    Call OpenAI and return validated resume JSON dictionary.
    Raises ValueError for expected validation failures.
    """
    if not OPENAI_API_KEY:
        raise ValueError("OPENAI_API_KEY is missing. Set it in your .env file.")

    prompt_text = read_text_file(RESUME_PROMPT_PATH)

    user_payload = {
        "candidate_details": candidate_data,
        "job_context": job_data,
    }

    client = OpenAI(api_key=OPENAI_API_KEY)
    try:
        response = client.chat.completions.create(
            model=OPENAI_MODEL,
            messages=[
                {"role": "system", "content": prompt_text},
                {"role": "user", "content": json.dumps(user_payload, ensure_ascii=False)},
            ],
            response_format={"type": "json_schema", "json_schema": _json_schema_for_response()},
            temperature=0.2,
        )
    except Exception as exc:
        msg = str(exc)
        if "insufficient_quota" in msg or "Error code: 429" in msg:
            raise ValueError(
                "OpenAI quota exceeded (429). Check billing/usage on platform.openai.com, "
                "or use a different API key/model."
            ) from exc
        if "invalid_api_key" in msg or "Error code: 401" in msg:
            raise ValueError("Invalid OPENAI_API_KEY. Update your key in .env.") from exc
        raise ValueError(f"OpenAI API call failed: {msg}") from exc

    content = ""
    if response.choices and response.choices[0].message:
        content = (response.choices[0].message.content or "").strip()

    if not content:
        raise ValueError("Empty response from LLM.")

    try:
        data = json.loads(content)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON from LLM: {exc}") from exc

    is_valid, errors = validate_resume_json(data)
    if not is_valid:
        raise ValueError("Invalid resume JSON structure: " + "; ".join(errors))

    return data
