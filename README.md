# AI Resume Maker (MVP)

A beginner-friendly Python CLI app that generates an ATS-focused resume JSON with OpenAI, validates it, and renders it to HTML using Jinja2 templates.

## Project Structure

- `main.py` - CLI flow and orchestration
- `llm_service.py` - OpenAI call + strict JSON parsing
- `schema.py` - resume schema + validation
- `template_engine.py` - Jinja rendering to HTML
- `utils.py` - helpers for input cleanup and keywords
- `config.py` - env config and shared paths
- `prompts/resume_prompt.txt` - base LLM prompt
- `templates/template1.html ... template4.html` - HTML templates
- `outputs/` - generated HTML resumes

## Setup

1. Create and activate a virtual environment (optional but recommended):
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

2. Install dependencies:
```powershell
pip install -r requirements.txt
```

3. Add your API key to `.env`:
```env
OPENAI_API_KEY=your_api_key_here
# Optional
OPENAI_MODEL=gpt-4o-mini
```

## Run

```powershell
python main.py
```

You will be prompted for:
- Job context (company, role, description)
- Candidate details (name, contacts, education, skills, experience, projects)
- Template choice (1-4)

Generated resume HTML is saved in `outputs/`.

## Notes

- Current MVP output: **HTML only**
- TODO: Add **DOCX/PDF export** in a future version.
