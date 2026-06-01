import re
from config import INTENT_KEYWORDS
from utils import normalize_text, normalize_company

def detect_intent(text: str) -> str:
    """Detect ticket intent category based on keyword frequencies."""
    normalized = normalize_text(text)
    if not normalized:
        return "general"

    best_intent = "general"
    best_hits = 0
    for intent, keywords in INTENT_KEYWORDS.items():
        hits = sum(1 for keyword in keywords if keyword in normalized)
        if hits > best_hits:
            best_hits = hits
            best_intent = intent
    return best_intent


def detect_request_type(ticket_text: str, intent: str) -> str:
    """Classify ticket as bug, feature_request, invalid, or product_issue."""
    text = normalize_text(ticket_text)
    # Check if empty, extremely short (<= 2 words) or contains too few alphabetical characters
    if not text or len(text.split()) <= 2 or len(re.findall(r"[a-z]", text)) < 4:
        return "invalid"
    if intent == "feature_request":
        return "feature_request"
    if any(token in text for token in ("error", "failed", "not working", "crash", "bug")):
        return "bug"
    return "product_issue"


def map_product_area(intent: str, company: str) -> str:
    """Map intent to specific company-aware product categories."""
    normalized_company = normalize_company(company)
    if intent == "financial_issue":
        return "Billing"
    if intent == "account_access":
        return "Account Access"
    if intent == "assessment_issue":
        return "Assessment" if normalized_company == "hackerrank" else "General"
    if intent == "technical_issue":
        return "Technical Support"
    if intent == "feature_request":
        return "Feature Request"
    return "General"
