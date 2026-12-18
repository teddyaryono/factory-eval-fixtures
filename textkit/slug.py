"""URL-safe slugs."""

import re


def slugify(text: str, max_len: int = 50) -> str:
    """Lowercase words joined by single dashes, at most max_len characters."""
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower())
    return slug[:max_len]
