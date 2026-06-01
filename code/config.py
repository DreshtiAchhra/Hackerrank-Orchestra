import os
from pathlib import Path

# central configurations for thresholds
CONFIDENCE_THRESHOLD = 0.10
GENERAL_ESCALATION_THRESHOLD = 0.08
MAX_RESPONSE_CHARS = 200

# model configuration
MODEL_NAME = "all-MiniLM-L6-v2"

# absolute paths
BASE_DIR = Path(__file__).resolve().parent
TICKETS_PATH = BASE_DIR.parent / "support_tickets" / "support_tickets.csv"
OUTPUT_PATH = BASE_DIR.parent / "support_tickets" / "output.csv"
DATA_DIRS = [
    BASE_DIR.parent / "data" / "hackerrank",
    BASE_DIR.parent / "data" / "claude",
    BASE_DIR.parent / "data" / "visa",
]

# safe fallback definitions
SAFE_ESCALATION_RESPONSE = "This issue requires assistance from our support team."

# label mappings
REQUEST_LABELS = ("product_issue", "feature_request", "bug", "invalid")
PRODUCT_AREAS = (
    "Billing",
    "Account Access",
    "Assessment",
    "Technical Support",
    "Feature Request",
    "General",
)
STATUS_LABELS = ("replied", "escalated")

# run log variables
RUN_LOG_PROMPT = "Building support triage agent with semantic retrieval and modular decision logic"
KNOWN_COMPANIES = ("hackerrank", "claude", "visa")

# intent keyword categories
INTENT_KEYWORDS = {
    "financial_issue": {
        "charged",
        "payment",
        "card",
        "transaction",
        "billing",
        "refund",
        "charge",
        "invoice",
        "credit card",
        "debit card",
        "money",
        "deducted",
    },
    "account_access": {
        "login",
        "signin",
        "access",
        "account",
        "locked",
        "log in",
        "sign in",
        "password",
        "otp",
        "two factor",
        "2fa",
        "account locked",
        "reset",
        "verify account",
    },
    "assessment_issue": {
        "test",
        "assessment",
        "score",
        "submission",
        "result",
        "exam",
        "coding challenge",
        "proctoring",
        "interview",
        "question",
    },
    "technical_issue": {
        "error",
        "bug",
        "not working",
        "crash",
        "failed",
        "issue",
        "problem",
        "failure",
        "loading",
        "slow",
        "timeout",
        "screen",
        "app",
        "technical",
    },
    "feature_request": {
        "feature",
        "add",
        "improve",
        "request",
        "feature request",
        "request feature",
        "new feature",
        "would like",
        "please add",
        "enhancement",
        "improvement",
        "can you add",
        "add option",
    },
}

INTENT_TO_PRODUCT_AREA = {
    "financial_issue": "Billing",
    "account_access": "Account Access",
    "assessment_issue": "Assessment",
    "technical_issue": "Technical Support",
    "feature_request": "Feature Request",
    "general": "General",
}
OUTPUT_COLUMNS = [
    "status",
    "product_area",
    "response",
    "justification",
    "request_type",
]
