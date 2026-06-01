import re

def normalize_text(text: str) -> str:
    """Lowercase and compact whitespace for deterministic matching."""
    text = "" if text is None else str(text)
    text = text.lower()
    text = re.sub(r"\s+", " ", text).strip()
    return text


def clean_for_vectorizer(text: str) -> str:
    """Prepare text for vectorizer search by stripping special symbols."""
    text = normalize_text(text)
    return re.sub(r"[^a-z0-9\s]", " ", text)


def strip_doc_noise(text: str) -> str:
    """Remove YAML, markdown URLs, and HTML tags from raw support documents."""
    cleaned = text
    cleaned = re.sub(r"(?s)^---.*?---\s*", " ", cleaned)
    cleaned = re.sub(r"<[^>]+>", " ", cleaned)
    cleaned = re.sub(r"\[[^\]]+\]\((https?://[^)]+)\)", " ", cleaned)
    cleaned = re.sub(r"https?://\S+", " ", cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    return cleaned


def split_ticket_parts(ticket_text: str) -> list[str]:
    """Split ticket into sub-issues using and/comma/period separators."""
    normalized = normalize_text(ticket_text)
    parts = [part.strip() for part in re.split(r"\s+and\s+|,|\.", normalized) if part.strip()]
    return parts if parts else [normalized]


def normalize_company(company: str) -> str:
    """Map variation in company input to unified identifier."""
    normalized = normalize_text(company)
    if "hacker" in normalized:
        return "hackerrank"
    if "claude" in normalized:
        return "claude"
    if "visa" in normalized:
        return "visa"
    return ""


def clean_response_text(text: str) -> str:
    """Deeper document cleaning for user-facing responses to remove navigation & format clutter."""
    cleaned = text
    cleaned = re.sub(r"(?im)^\s{0,3}#{1,6}\s*", " ", cleaned)  # markdown headings
    cleaned = re.sub(r"(?im)_?\s*last updated\s*:?\s*.*$", " ", cleaned)
    cleaned = re.sub(r"(?im)_?\s*last modified\s*:?\s*.*$", " ", cleaned)
    cleaned = cleaned.replace("|", " ")
    cleaned = re.sub(r"[*_`>|~\-]{2,}", " ", cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    return cleaned


def indefinite_article(phrase: str) -> str:
    """Select 'a' or 'an' based on sound prefix of word."""
    first = phrase.strip().lower()[:1]
    return "an" if first in {"a", "e", "i", "o", "u"} else "a"
