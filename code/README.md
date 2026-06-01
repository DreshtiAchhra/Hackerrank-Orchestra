AI Support Triage Agent

Overview

The AI Support Triage Agent is an automated customer-support system that processes incoming support tickets, retrieves relevant documentation, assesses risk levels, and determines whether a ticket should be automatically answered or escalated to human support.

The solution combines intent classification, semantic retrieval, risk assessment, and routing logic to provide grounded and safe responses.

---

Problem Statement

Organizations receive a large number of support requests every day. Manually reviewing, categorizing, routing, and responding to these tickets is time-consuming and costly.

This project automates the initial support workflow by:

- Classifying ticket intent
- Identifying product areas
- Detecting high-risk requests
- Retrieving relevant support documentation
- Generating contextual responses
- Deciding whether to reply or escalate

---

Architecture

Support Ticket
      ↓
Intent Classification
      ↓
Risk Assessment
      ↓
Semantic Retrieval
      ↓
Routing Decision
      ↓
Response Generation
      ↓
Output CSV

---

Key Features

- Semantic ticket understanding using Sentence Transformers
- Company-aware document retrieval
- Automated intent classification
- Risk-based escalation workflow
- Confidence-based routing decisions
- Modular architecture for maintainability and scalability
- Structured output generation

---

Project Structure

main.py

Coordinates the complete ticket-processing workflow and generates the final output CSV.

classifier.py

Handles intent detection, request-type classification, and product-area mapping.

retriever.py

Performs semantic retrieval using Sentence Transformer embeddings and cosine similarity.

risk_engine.py

Identifies high-risk scenarios such as billing disputes, refund requests, fraud reports, security incidents, and unauthorized account access.

response_generator.py

Builds user-facing responses using retrieved documentation and fallback templates.

router.py

Uses confidence scores and risk levels to decide whether a ticket should be replied to or escalated.

models.py

Contains structured dataclasses used across the application.

config.py

Stores model configurations, thresholds, constants, and file paths.

utils.py

Provides utility functions for text normalization, cleaning, and preprocessing.

---

Retrieval Strategy

The system uses semantic search instead of traditional keyword matching.

Model Used:

all-MiniLM-L6-v2

Retrieval Flow:

Support Documents
        ↓
Document Embeddings
        ↓
Ticket Embedding
        ↓
Cosine Similarity
        ↓
Best Matching Document

Using embeddings allows the system to retrieve relevant documentation even when the ticket and support documents use different wording to describe the same issue.

---

Risk Handling

Tickets involving financial disputes, refunds, fraud reports, security incidents, or unauthorized account access are treated as high risk and automatically escalated.

Medium-risk tickets are escalated when retrieval confidence is insufficient.

Low-risk tickets are automatically answered when relevant documentation is available.

---

Output Format

The generated output contains:

- status
- product_area
- response
- justification
- request_type

---

Technology Stack

- Python
- Sentence Transformers
- NumPy
- Pandas
- Scikit-learn

---

Design Choices

The original implementation used TF-IDF-based retrieval. This was replaced with embedding-based semantic retrieval to improve matching quality for tickets that use different vocabulary from the support documentation.

A modular architecture was adopted to separate classification, retrieval, risk assessment, response generation, and routing logic, making the system easier to maintain and extend.

High-risk requests are intentionally routed to human support to reduce the risk of unsafe automated responses.

---

Future Enhancements

- Multi-intent ticket handling
- Hybrid retrieval (BM25 + Embeddings)
- Retrieval-Augmented Generation (RAG)
- Human-in-the-loop review workflows
- Feedback-driven learning
- Multi-language support

---

Installation

```bash
pip install -r requirements.txt