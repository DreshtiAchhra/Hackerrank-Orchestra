import csv
from datetime import datetime
from pathlib import Path

from classifier import (
    detect_intent,
    detect_request_type,
    map_product_area,
)

from retriever import EmbeddingRetriever

from risk_engine import get_risk

from response_generator import (
    generate_response,
    generate_fallback_response,
)

from router import route_ticket

from config import (
    OUTPUT_PATH,
    TICKETS_PATH,
    OUTPUT_COLUMNS,
    REQUEST_LABELS,
    PRODUCT_AREAS,
    STATUS_LABELS,
    RUN_LOG_PROMPT,
)


def read_tickets(path: Path):
    with open(path, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        rows = []

        for row in reader:
            normalized_row = {
                str(k).strip().lower(): (v or "").strip()
                for k, v in row.items()
            }

            rows.append(normalized_row)

        return rows

def write_output(path: Path, rows):
    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=OUTPUT_COLUMNS,
        )
        writer.writeheader()
        writer.writerows(rows)


def build_result(
    issue: str,
    subject: str,
    company: str,
    retriever: EmbeddingRetriever,
):

    ticket_text = f"{subject} {issue} {company}".strip()

    # ------------------------
    # Classification
    # ------------------------

    intent = detect_intent(ticket_text)

    request_type = detect_request_type(
        ticket_text,
        intent,
    )

    product_area = map_product_area(
        intent,
        company,
    )

    # ------------------------
    # Risk Assessment
    # ------------------------

    risk_level = get_risk(
        intent,
        ticket_text,
    )

    # ------------------------
    # Semantic Retrieval
    # ------------------------

    best_doc, confidence_score, doc_company = (
        retriever.retrieve_best_doc(
            ticket_text,
            company,
        )
    )

    # ------------------------
    # Response Generation
    # ------------------------

    response = generate_response(
        best_doc,
        intent,
    )

    # ------------------------
    # Routing
    # ------------------------

    routing = route_ticket(
        intent=intent,
        risk_level=risk_level,
        confidence_score=confidence_score,
        has_document=bool(best_doc),
    )

    status = routing["status"]

    if routing["response_override"]:
        response = routing["response_override"]

    justification = routing["justification"]

    # ------------------------
    # Validation
    # ------------------------

    if request_type not in REQUEST_LABELS:
        request_type = "invalid"

    if product_area not in PRODUCT_AREAS:
        product_area = "General"

    if status not in STATUS_LABELS:
        status = "escalated"

    return {
        "status": status,
        "product_area": product_area,
        "response": response,
        "justification": justification,
        "request_type": request_type,
    }


def append_run_log(
    total_tickets: int,
    replied_count: int,
    escalated_count: int,
):

    log_dir = Path.home() / "hackerrank_orchestrate"
    log_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    log_path = log_dir / "log.txt"

    timestamp = (
        datetime.now()
        .astimezone()
        .isoformat(timespec="seconds")
    )

    entry = (
        f"## [{timestamp}] RUN EXECUTION\n\n"
        "User Prompt:\n"
        f"\"{RUN_LOG_PROMPT}\"\n\n"
        "Agent Actions:\n"
        "- Loaded support corpus\n"
        "- Generated semantic embeddings using Sentence Transformers\n"
        "- Classified intent and request type\n"
        "- Performed semantic retrieval\n"
        "- Applied risk-aware routing\n"
        "- Generated output.csv\n\n"
        "Decisions Summary:\n"
        f"- Total tickets processed: {total_tickets}\n"
        f"- Replied: {replied_count}\n"
        f"- Escalated: {escalated_count}\n\n"
        "Context:\n"
        "tool=cursor\n"
        "language=python\n"
        "mode=terminal_agent\n"
    )

    with open(
        log_path,
        "a",
        encoding="utf-8",
        newline="\n",
    ) as file:
        file.write(entry + "\n")


def main():

    print("Loading corpus...")

    retriever = EmbeddingRetriever()

    retriever.load_and_embed_corpus()

    tickets = read_tickets(
        TICKETS_PATH
    )

    results = []

    for row in tickets:

        print("\nROW:")
        print(row)

        result = build_result(
            issue=row.get("issue", ""),
            subject=row.get("subject", ""),
            company=row.get("company", ""),
            retriever=retriever,
        )

        results.append(result)

    write_output(
        OUTPUT_PATH,
        results,
    )

    replied_count = sum(
        1
        for row in results
        if row["status"] == "replied"
    )

    escalated_count = sum(
        1
        for row in results
        if row["status"] == "escalated"
    )

    append_run_log(
        len(results),
        replied_count,
        escalated_count,
    )

    print(
        f"Done. Output written to {OUTPUT_PATH}"
    )


if __name__ == "__main__":
    main()