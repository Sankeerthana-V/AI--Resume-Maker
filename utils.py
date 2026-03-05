from __future__ import annotations

import re
from collections import Counter
from datetime import datetime
from pathlib import Path


STOPWORDS = {
    "about",
    "after",
    "again",
    "also",
    "and",
    "are",
    "been",
    "being",
    "between",
    "but",
    "can",
    "could",
    "for",
    "from",
    "have",
    "into",
    "its",
    "job",
    "must",
    "our",
    "role",
    "that",
    "the",
    "their",
    "them",
    "they",
    "this",
    "will",
    "with",
    "you",
    "your",
}


def safe_filename(value: str) -> str:
    """Return a filesystem-safe filename stem."""
    sanitized = re.sub(r"[^a-zA-Z0-9_-]+", "_", value.strip())
    sanitized = sanitized.strip("._")
    return sanitized or "resume"


def now_timestamp() -> str:
    """Return timestamp used in output filenames."""
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def read_text_file(path: Path) -> str:
    """Read and return UTF-8 text content from a file."""
    return path.read_text(encoding="utf-8")


def clean_list_input(value: str) -> list[str]:
    """Turn comma/newline separated text into a clean string list."""
    if not value:
        return []

    parts = re.split(r"[\n,;]+", value)
    cleaned = [item.strip() for item in parts if item.strip()]

    seen = set()
    unique_items = []
    for item in cleaned:
        key = item.lower()
        if key not in seen:
            unique_items.append(item)
            seen.add(key)
    return unique_items


def extract_keywords(job_description: str, top_n: int = 15) -> list[str]:
    """Extract simple frequent keywords from a job description."""
    words = re.findall(r"[a-zA-Z][a-zA-Z0-9+#.-]*", job_description.lower())
    filtered = [
        w
        for w in words
        if len(w) > 3 and w not in STOPWORDS and not w.isdigit()
    ]
    counts = Counter(filtered)
    return [word for word, _ in counts.most_common(top_n)]
