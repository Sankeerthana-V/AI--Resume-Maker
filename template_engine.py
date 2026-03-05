from __future__ import annotations

from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

from config import OUTPUTS_DIR, TEMPLATES_DIR
from utils import now_timestamp, safe_filename


def render_resume_html(resume_data: dict, template_number: int) -> Path:
    """
    Render selected template and save it into outputs/.
    Returns the output HTML file path.
    """
    template_name = f"template{template_number}.html"

    env = Environment(
        loader=FileSystemLoader(str(TEMPLATES_DIR)),
        autoescape=select_autoescape(["html", "xml"]),
    )

    template = env.get_template(template_name)
    html = template.render(**resume_data)

    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
    filename = f"{safe_filename(resume_data.get('name', 'resume'))}_{now_timestamp()}.html"
    output_path = OUTPUTS_DIR / filename
    output_path.write_text(html, encoding="utf-8")
    return output_path
