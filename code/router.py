from config import (
    CONFIDENCE_THRESHOLD,
    GENERAL_ESCALATION_THRESHOLD,
    SAFE_ESCALATION_RESPONSE,
)


def confidence_label(score: float) -> str:
    """
    Convert numerical confidence score into
    a human-readable confidence category.
    """

    if score > 0.25:
        return "High confidence match"

    if score >= 0.12:
        return "Moderate confidence match"

    return "Low confidence match"


def build_justification(
    intent: str,
    risk_level: str,
    confidence_score: float,
    reason: str,
) -> str:
    """
    Create an audit-friendly explanation
    for the routing decision.
    """

    return (
        f"Intent: {intent}, "
        f"Risk: {risk_level}, "
        f"Score: {confidence_score:.2f} "
        f"-> {reason}"
    )


def route_ticket(
    intent: str,
    risk_level: str,
    confidence_score: float,
    has_document: bool,
):
    """
    Determine whether the ticket should be
    replied to automatically or escalated.
    """

    confidence = confidence_label(confidence_score)

    # High-risk issues are always escalated
    if risk_level == "high":

        reason = "Escalated due to high-risk issue"

        return {
            "status": "escalated",
            "response_override": SAFE_ESCALATION_RESPONSE,
            "justification": build_justification(
                intent,
                risk_level,
                confidence_score,
                reason,
            ),
        }

    # No documentation available
    if not has_document:

        reason = "Escalated due to insufficient documentation"

        return {
            "status": "escalated",
            "response_override": SAFE_ESCALATION_RESPONSE,
            "justification": build_justification(
                intent,
                risk_level,
                confidence_score,
                reason,
            ),
        }

    # Very low confidence
    if confidence_score < CONFIDENCE_THRESHOLD:

        if intent == "general" and confidence_score < GENERAL_ESCALATION_THRESHOLD:

            reason = "Escalated due to low confidence retrieval"

            return {
                "status": "escalated",
                "response_override": SAFE_ESCALATION_RESPONSE,
                "justification": build_justification(
                    intent,
                    risk_level,
                    confidence_score,
                    reason,
                ),
            }

        reason = f"{confidence} but intent clearly identified"

        return {
            "status": "replied",
            "response_override": None,
            "justification": build_justification(
                intent,
                risk_level,
                confidence_score,
                reason,
            ),
        }

    # Normal success path
    reason = f"{confidence} with relevant support documentation"

    return {
        "status": "replied",
        "response_override": None,
        "justification": build_justification(
            intent,
            risk_level,
            confidence_score,
            reason,
        ),
    }