from utils import normalize_text
import re

STRONG_SENSITIVE_KEYWORDS = [
    "fraud",
    "stolen",
    "identity theft",
    "unauthorized",
    "hack",
    "security breach",
    "delete all files",
]

def get_risk(intent: str, ticket_text: str = "") -> str:
    """
    Assess urgency and risk based on intent and sensitive keywords.
    """

    text = normalize_text(ticket_text)

    # Exact keyword matching using word boundaries
    for keyword in STRONG_SENSITIVE_KEYWORDS:
        pattern = r"\b" + re.escape(keyword) + r"\b"
        if re.search(pattern, text):
            return "high"

    # Intent-based risk
    if intent == "financial_issue":
        return "high"

    if intent == "account_access":
        return "medium"

    return "low"


def recommends_escalation(risk_level: str) -> bool:
    """
    High-risk tickets must be escalated.
    """
    return risk_level == "high"