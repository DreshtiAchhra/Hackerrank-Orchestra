from dataclasses import dataclass

@dataclass
class Ticket:
    issue: str
    subject: str
    company: str

@dataclass
class RetrievedDoc:
    text: str
    score: float
    company: str

@dataclass
class TriageContext:
    intent: str
    risk_level: str
    confidence_score: float
    best_doc: str
    primary_doc_company: str
    request_type: str
    product_area: str
    confidence_phrase: str

@dataclass
class TriageResult:
    status: str
    product_area: str
    response: str
    justification: str
    request_type: str
