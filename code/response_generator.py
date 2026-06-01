import re

from config import MAX_RESPONSE_CHARS


def clean_response_text(text: str) -> str:
    """
    Remove markdown, URLs, timestamps, and unnecessary formatting
    from retrieved support documents.
    """

    cleaned = text

    # Remove markdown headings
    cleaned = re.sub(r"(?im)^\s{0,3}#{1,6}\s*", " ", cleaned)

    # Remove URLs
    cleaned = re.sub(r"https?://\S+", " ", cleaned)

    # Remove common metadata
    cleaned = re.sub(r"(?im)last updated\s*:?.*$", " ", cleaned)
    cleaned = re.sub(r"(?im)last modified\s*:?.*$", " ", cleaned)

    # Remove markdown symbols
    cleaned = cleaned.replace("|", " ")
    cleaned = re.sub(r"[*_`>|~\-]{2,}", " ", cleaned)

    # Normalize whitespace
    cleaned = re.sub(r"\s+", " ", cleaned)

    return cleaned.strip()


def generate_response(doc_text: str, intent: str) -> str:
    """
    Generate a concise customer-facing response
    from retrieved documentation.
    """

    cleaned = clean_response_text(doc_text)

    if cleaned:
        snippet = cleaned[:180].rstrip(" ,;:-")

        if len(cleaned) > 180:
            snippet += "..."

        return snippet[:MAX_RESPONSE_CHARS]

    return generate_fallback_response(intent)


def generate_fallback_response(intent: str) -> str:
    """
    Safe fallback response when retrieval confidence
    is low or no useful document is found.
    """

    fallbacks = {
        "account_access":
            "Please follow the account recovery steps available in the support documentation.",

        "financial_issue":
            "This issue may require assistance from the billing or support team.",

        "assessment_issue":
            "Please refer to the assessment support documentation for troubleshooting guidance.",

        "technical_issue":
            "Please review the troubleshooting steps available in the support documentation.",

        "feature_request":
            "Thank you for your suggestion. This request may require review by the product team.",

        "general":
            "Please review the relevant support documentation for additional guidance."
    }

    return fallbacks.get(
        intent,
        "Please review the relevant support documentation for additional guidance."
    )