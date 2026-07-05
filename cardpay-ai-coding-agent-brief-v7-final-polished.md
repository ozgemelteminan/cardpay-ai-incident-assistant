# CardPay AI Incident Assistant — Coding Agent Build Brief

## Purpose

Build a working MVP of **CardPay AI Incident Assistant**, an internal technical assistant for a card payment systems team.

The application helps developers, QA engineers, analysts, interns, and admins ask questions about technical documentation, card payment error codes, transaction flows, logs, and incident notes.

This is primarily a **RAG-based software project**, not a model-training project.

The final output must be a **runnable project**, not only documentation.

---

# 1. What the System Should Do

The MVP should:

```text
1. Load sample technical documents
2. Ingest text-based documents
3. Split documents into chunks
4. Generate or mock embeddings
5. Store and retrieve chunks
6. Answer documentation questions using retrieved context
7. Explain card payment error codes
8. Parse simple log messages
9. Suggest possible investigation steps for an incident
10. Find lightweight similar incidents from sample data
11. Generate a Jira-style ticket draft
12. Show source citations
13. Mask sensitive data
14. Support basic MVP RBAC
15. Store questions, answers, analyses, ticket drafts, and feedback
16. Work in MOCK_LLM mode without real company data or external API keys
```

---

# 2. Build Rules

Follow these rules strictly:

```text
1. Build a working MVP first.
2. Do not train or fine-tune any model.
3. Do not implement fraud detection.
4. Do not use or require real customer/card data.
5. Do not send raw PAN, CVV, TCKN, IBAN, phone numbers, or customer names to the LLM.
6. Always mask sensitive data before LLM calls.
7. LLM responses must be requested in valid JSON format.
8. The app must support MOCK_LLM=true mode.
9. Keep the code modular and easy to extend.
10. Prefer simple working implementation over incomplete enterprise complexity.
11. Implement FastAPI-only MVP unless explicitly asked to add a .NET gateway later.
12. Docker is optional. The project must run without Docker.
```

---

# 3. MVP Scope

Implement these MVP features:

```text
1. Document Management
   - Text-based document ingestion
   - Document list
   - Document detail
   - Ingestion status endpoint

2. RAG Q&A
   - Retrieve relevant chunks
   - Answer with source citations
   - Return unsupported-question response when evidence is missing

3. Error Code Explanation
   - Lookup and explain payment error codes 05 and 91 from structured sample data

4. Incident Analysis
   - Parse log message
   - Lookup payment error code
   - Retrieve related documentation
   - Match lightweight similar incidents
   - Return root cause hypotheses and suggested actions

5. Ticket Draft
   - Generate Jira-style draft from a stored analysisId

6. Feedback
   - Inline feedback for answers and analyses
   - No standalone Feedback page in MVP

7. Security / Safety
   - PII masking
   - Basic demo RBAC
   - Standard error responses
   - Trace ID support

8. Frontend
   - Dashboard
   - Document Management
   - Ask Documentation
   - Analyze Incident
```

---

# 4. Out of Scope

Do not implement these in the MVP:

```text
- Real production integrations
- Real transaction data
- Fraud detection ML model
- Automatic Jira ticket submission
- Slack/Teams bot
- SSO/Active Directory
- Real login/password auth
- Kubernetes deployment
- OCR for scanned PDFs
- Fine-tuning
- Custom ML classifiers
- Full .NET gateway
- Multipart file upload
```

Important clarification:

```text
Real authentication is out of scope.
Basic MVP RBAC is in scope and should be implemented with simple demo roles.
MVP document ingestion is text-based JSON ingestion, not multipart file upload.
```

---

# 5. Recommended Architecture

Use this FastAPI-only MVP architecture:

```text
React UI
   │
   ▼
FastAPI Backend
   │
   ├── API endpoints
   ├── Basic RBAC
   ├── PII masking
   ├── Local persistence
   ├── Document ingestion
   ├── Chunking
   ├── Embeddings
   ├── Vector search
   ├── Error code lookup
   ├── Log parsing
   ├── Similar incident search
   ├── Incident analysis
   └── Ticket draft generation
```

Preferred stack:

```text
Frontend:
- React + Vite

Backend:
- Python FastAPI

Persistence:
- SQLite for MVP application data
- Local in-memory or JSON-backed vector store for demo
- PostgreSQL + pgvector can be mentioned as future improvement

LLM:
- MOCK_LLM=true mode required
- Optional OpenAI/Azure OpenAI compatible mode if API key is provided

Embeddings:
- Mock deterministic embeddings required
- sentence-transformers optional if available
```

## 5.1 .NET Gateway Clarification

The original enterprise architecture may include a .NET Web API gateway. For this coding brief, **do not implement .NET by default**.

Use FastAPI-only MVP.

If a .NET gateway is later requested, place it in:

```text
gateway-dotnet/
```

and keep the Python service in:

```text
backend/
```

## 5.2 Docker Rule

Docker support is optional polish, not a blocker.

The project must run without Docker using:

```text
Backend:
pip install -r requirements.txt
uvicorn app.main:app --reload

Frontend:
npm install
npm run dev
```

If Docker Compose is implemented, it should be an additional convenience, not the only way to run the project.

---

# 6. Repository Structure

Use a clean structure like this:

```text
cardpay-ai-incident-assistant/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── api/
│   │   │   ├── health.py
│   │   │   ├── dashboard.py
│   │   │   ├── documents.py
│   │   │   ├── error_codes.py
│   │   │   ├── chat.py
│   │   │   ├── incidents.py
│   │   │   ├── tickets.py
│   │   │   └── feedback.py
│   │   │
│   │   ├── services/
│   │   │   ├── rbac_service.py
│   │   │   ├── masking_service.py
│   │   │   ├── storage_service.py
│   │   │   ├── document_service.py
│   │   │   ├── chunking_service.py
│   │   │   ├── embedding_service.py
│   │   │   ├── vector_store.py
│   │   │   ├── retrieval_service.py
│   │   │   ├── llm_service.py
│   │   │   ├── error_code_service.py
│   │   │   ├── log_parser_service.py
│   │   │   ├── similar_incident_service.py
│   │   │   ├── incident_analysis_service.py
│   │   │   └── ticket_draft_service.py
│   │   │
│   │   ├── prompts/
│   │   │   ├── rag_qa.py
│   │   │   ├── log_parse.py
│   │   │   ├── incident_analysis.py
│   │   │   └── ticket_draft.py
│   │   │
│   │   ├── models/
│   │   │   ├── requests.py
│   │   │   └── responses.py
│   │   │
│   │   └── data/
│   │       ├── sample_error_codes.json
│   │       ├── sample_incidents.json
│   │       └── sample_documents/
│   │           └── error_codes.md
│   │
│   ├── tests/
│   ├── requirements.txt
│   ├── Dockerfile
│   └── README.md
│
├── frontend/
│   ├── src/
│   │   ├── api/
│   │   ├── pages/
│   │   ├── components/
│   │   └── App.jsx
│   ├── package.json
│   └── README.md
│
├── .env.example
├── docker-compose.yml
└── README.md
```

---

# 7. Environment Variables

Create a `.env.example` file at the project root.

```env
# App mode
MOCK_LLM=true
APP_ENV=development
AUTO_LOAD_SAMPLE_DATA=true

# Backend
BACKEND_HOST=0.0.0.0
BACKEND_PORT=8000
CORS_ORIGINS=http://localhost:5173

# Database
DATABASE_URL=sqlite:///./cardpay_ai_demo.db

# Vector store
VECTOR_STORE=local
# Options: local, pgvector

# Embeddings
EMBEDDING_PROVIDER=mock
EMBEDDING_MODEL=mock-deterministic
EMBEDDING_DIM=384

# LLM
LLM_PROVIDER=mock
OPENAI_API_KEY=
AZURE_OPENAI_ENDPOINT=
AZURE_OPENAI_API_KEY=
AZURE_OPENAI_DEPLOYMENT=

# Demo RBAC
DEFAULT_DEMO_ROLE=Developer
# Allowed demo roles: Intern, QA, Developer, Analyst, Admin

# Logging
LOG_LEVEL=INFO
```

Rules:

```text
1. If MOCK_LLM=true, always use mock behavior regardless of LLM_PROVIDER.
2. If MOCK_LLM=false, use LLM_PROVIDER.
3. If AUTO_LOAD_SAMPLE_DATA=true, load sample_error_codes.json, sample_incidents.json, and ingest sample_documents/error_codes.md on startup.
4. Enable CORS for CORS_ORIGINS so the React dev server can call the API.
```

---

# 8. Allowed Demo Values

Use these controlled values. Do not invent new enum values.

## 8.1 Roles

```text
Intern
QA
Developer
Analyst
Admin
```

## 8.2 documentType

```text
error_code_documentation
api_documentation
transaction_flow
troubleshooting_guide
onboarding_document
incident_note
test_scenario
```

## 8.3 service

```text
issuer-gateway
authorization-service
switch-adapter
acs-connector
settlement-service
refund-service
unknown
```

## 8.4 flow

```text
authorization
3d_secure
refund
void
reversal
settlement
onboarding
unknown
```

Invalid enum behavior:

```text
If documentType, service, flow, or X-Demo-Role contains an unsupported value, return 400 with INVALID_ENUM_VALUE or INVALID_DEMO_ROLE.
Do not silently fall back to defaults when an invalid value is explicitly provided.
```

---

# 9. Basic MVP RBAC

Implement basic role checking. This is demo RBAC, not real authentication.

## 9.1 Role Source

Read role from request header:

```text
X-Demo-Role: Developer
```

If the header is missing, use:

```text
DEFAULT_DEMO_ROLE
```

If the header is present but invalid, return:

```json
{
  "errorCode": "INVALID_DEMO_ROLE",
  "message": "X-Demo-Role must be one of: Intern, QA, Developer, Analyst, Admin.",
  "traceId": "trc_invalid_role_001",
  "timestamp": "2026-07-05T12:31:00Z",
  "details": {
    "currentRole": "SuperAdmin"
  }
}
```

## 9.2 Permission Rules

| Endpoint | Allowed Roles |
|---|---|
| `GET /api/v1/health` | All / RBAC bypass |
| `GET /api/v1/dashboard/stats` | QA, Developer, Analyst, Admin |
| `POST /api/v1/documents/ingest` | Developer, Admin |
| `GET /api/v1/documents` | Intern, QA, Developer, Analyst, Admin |
| `GET /api/v1/documents/{documentId}` | Intern, QA, Developer, Analyst, Admin |
| `GET /api/v1/documents/{documentId}/ingestion-status` | Intern, QA, Developer, Analyst, Admin |
| `GET /api/v1/error-codes/{paymentErrorCode}` | Intern, QA, Developer, Analyst, Admin |
| `POST /api/v1/chat/ask` | Intern, QA, Developer, Analyst, Admin |
| `POST /api/v1/incidents/analyze` | QA, Developer, Analyst, Admin |
| `GET /api/v1/incidents/{analysisId}` | QA, Developer, Analyst, Admin |
| `POST /api/v1/tickets/draft` | Developer, Analyst, Admin |
| `POST /api/v1/feedback` | Intern, QA, Developer, Analyst, Admin |

Return `403` with this response if role is not allowed:

```json
{
  "errorCode": "ROLE_NOT_ALLOWED",
  "message": "The current demo role is not allowed to access this endpoint.",
  "traceId": "trc_forbidden_001",
  "timestamp": "2026-07-05T12:31:00Z",
  "details": {
    "requiredRoles": ["Developer", "Admin"],
    "currentRole": "Intern"
  }
}
```

---

# 10. Persistence and Storage

Use a simple persistence layer so dashboard stats, feedback, answers, and analyses are not lost during the same run.

## 10.1 Required Storage Service

Implement:

```text
storage_service.py
```

It should store:

```text
- documents
- chunks metadata
- questions
- answers
- incident analyses
- ticket drafts
- feedback
```

## 10.2 MVP Storage Decision

Preferred MVP storage:

```text
SQLite for app records
Local in-memory or JSON-backed vector store for chunks/embeddings
```

If SQLite is too heavy in the environment, use local JSON files and document the fallback.

## 10.3 Required IDs

Generate stable IDs:

```text
doc_001, doc_002, ...
chunk_001, chunk_002, ...
q_001, q_002, ...
ans_001, ans_002, ...
analysis_001, analysis_002, ...
ticket_001, ticket_002, ...
fb_001, fb_002, ...
```

IDs can be simple sequential demo IDs.

---

# 11. API Endpoints

Expose these endpoints.

## 11.1 Health

```text
GET /api/v1/health
```

This endpoint must bypass RBAC.

Response:

```json
{
  "status": "ok",
  "mockLlm": true
}
```

---

## 11.2 Dashboard Stats

```text
GET /api/v1/dashboard/stats
```

Response:

```json
{
  "documents": 2,
  "chunks": 8,
  "questions": 4,
  "answers": 4,
  "analyses": 1,
  "feedbackCount": 1,
  "mockLlm": true
}
```

---

## 11.3 Document Ingestion

```text
POST /api/v1/documents/ingest
```

MVP uses text-based JSON ingestion. Do not implement multipart file upload.

Request:

```json
{
  "title": "Card Payment Error Codes",
  "documentType": "error_code_documentation",
  "service": "issuer-gateway",
  "flow": "authorization",
  "content": "# Card Payment Error Codes\n\n| Payment Error Code | Meaning | ..."
}
```

Response:

```json
{
  "documentId": "doc_001",
  "ingestionStatus": "completed",
  "chunkCount": 3
}
```

MVP simplification:

```text
Ingestion may be synchronous and return completed immediately.
Still implement the ingestion-status endpoint so the API contract remains compatible with future async ingestion.
```

---

## 11.4 Document List

```text
GET /api/v1/documents
```

Response:

```json
{
  "items": [
    {
      "documentId": "doc_001",
      "title": "Card Payment Error Codes",
      "documentType": "error_code_documentation",
      "service": "issuer-gateway",
      "flow": "authorization",
      "chunkCount": 3,
      "ingestionStatus": "completed"
    }
  ]
}
```

---

## 11.5 Document Detail

```text
GET /api/v1/documents/{documentId}
```

Response:

```json
{
  "documentId": "doc_001",
  "title": "Card Payment Error Codes",
  "documentType": "error_code_documentation",
  "service": "issuer-gateway",
  "flow": "authorization",
  "contentPreview": "# Card Payment Error Codes...",
  "chunkCount": 3,
  "ingestionStatus": "completed"
}
```

If not found, return `DOCUMENT_NOT_FOUND`.

---

## 11.6 Ingestion Status

```text
GET /api/v1/documents/{documentId}/ingestion-status
```

Response:

```json
{
  "documentId": "doc_001",
  "ingestionStatus": "completed",
  "progress": 100,
  "currentStep": "completed",
  "totalChunks": 3,
  "processedChunks": 3,
  "error": null
}
```

Use `ingestionStatus` consistently. Do not use a separate `status` field for this concept.

If document is not found, return `DOCUMENT_NOT_FOUND`.

---

## 11.7 Payment Error Code Detail

```text
GET /api/v1/error-codes/{paymentErrorCode}
```

Response:

```json
{
  "paymentErrorCode": "91",
  "meaning": "Issuer or switch inoperative",
  "category": "authorization",
  "possibleCauses": [
    "Issuer unavailable",
    "Network timeout",
    "Switch response delay"
  ],
  "relatedServices": ["issuer-gateway", "switch-adapter"],
  "severity": "medium-high",
  "suggestedActions": [
    "Check issuer-gateway logs",
    "Review response time metrics",
    "Check retry policy and timeout configuration"
  ]
}
```

If not found, return:

```json
{
  "errorCode": "PAYMENT_ERROR_CODE_NOT_FOUND",
  "message": "Payment error code could not be found.",
  "traceId": "trc_not_found_003",
  "timestamp": "2026-07-05T12:31:00Z",
  "details": {
    "paymentErrorCode": "99"
  }
}
```

---

## 11.8 Ask Documentation

```text
POST /api/v1/chat/ask
```

Request:

```json
{
  "question": "91 hata kodu ne anlama geliyor?",
  "filters": {
    "documentType": "error_code_documentation",
    "service": "issuer-gateway",
    "flow": "authorization"
  }
}
```

Supported answer response:

```json
{
  "answerId": "ans_001",
  "answer": "91 hata kodu issuer veya switch sisteminin geçici olarak cevap veremediğini gösterebilir.",
  "confidence": 0.91,
  "sources": [
    {
      "documentId": "doc_001",
      "chunkId": "chunk_001",
      "title": "Card Payment Error Codes"
    }
  ]
}
```

Unsupported question response:

```json
{
  "answerId": "ans_002",
  "answer": "Available documents do not contain enough information to answer this question.",
  "confidence": 0.0,
  "sources": []
}
```

---

## 11.9 Analyze Incident

Important naming rule:

```text
Use paymentErrorCode for card/payment error codes.
Use errorCode only in standard HTTP/application error responses.
```

```text
POST /api/v1/incidents/analyze
```

Request:

```json
{
  "paymentErrorCode": "91",
  "service": "issuer-gateway",
  "logMessage": "AUTH_RESPONSE_TIMEOUT at issuer-gateway",
  "flow": "authorization",
  "timestamp": "2026-07-01T14:32:00",
  "additionalContext": "Multiple failed transactions from the same issuer"
}
```

Response:

```json
{
  "analysisId": "analysis_001",
  "summary": "Issuer gateway tarafında timeout kaynaklı authorization failure olasılığı yüksek.",
  "parsedLog": {
    "event": "AUTH_RESPONSE_TIMEOUT",
    "service": "issuer-gateway",
    "problemType": "timeout",
    "relatedFlow": "authorization"
  },
  "paymentErrorCodeInfo": {
    "code": "91",
    "meaning": "Issuer or switch inoperative",
    "severity": "medium-high"
  },
  "likelyRootCauses": [
    {
      "cause": "Issuer response latency",
      "confidence": 0.82,
      "reason": "Payment error code 91 and AUTH_RESPONSE_TIMEOUT both point to issuer response delay."
    }
  ],
  "similarIncidents": [
    {
      "incidentId": "INC-1042",
      "similarity": 0.86,
      "title": "Issuer response timeout during authorization"
    }
  ],
  "suggestedActions": [
    "issuer-gateway loglarını aynı timestamp için kontrol et",
    "aynı issuer için failure rate'e bak",
    "timeout configuration değişmiş mi kontrol et"
  ],
  "sources": [
    {
      "documentId": "doc_001",
      "chunkId": "chunk_001",
      "title": "Card Payment Error Codes"
    }
  ],
  "confidence": 0.78
}
```

Confidence clarification:

```text
Root cause confidence = support score for each hypothesis.
Top-level confidence = overall support score of the full analysis based on evidence quality.
Both are model/self-assessed support scores, not calibrated probabilities.
```

---

## 11.10 Get Incident Analysis

```text
GET /api/v1/incidents/{analysisId}
```

Response:

```json
{
  "analysisId": "analysis_001",
  "summary": "Issuer gateway tarafında timeout kaynaklı authorization failure olasılığı yüksek.",
  "parsedLog": {
    "event": "AUTH_RESPONSE_TIMEOUT",
    "service": "issuer-gateway",
    "problemType": "timeout",
    "relatedFlow": "authorization"
  },
  "paymentErrorCodeInfo": {
    "code": "91",
    "meaning": "Issuer or switch inoperative",
    "severity": "medium-high"
  },
  "likelyRootCauses": [
    {
      "cause": "Issuer response latency",
      "confidence": 0.82,
      "reason": "Payment error code 91 and AUTH_RESPONSE_TIMEOUT both point to issuer response delay."
    }
  ],
  "similarIncidents": [
    {
      "incidentId": "INC-1042",
      "similarity": 0.86,
      "title": "Issuer response timeout during authorization"
    }
  ],
  "suggestedActions": [
    "issuer-gateway loglarını aynı timestamp için kontrol et",
    "aynı issuer için failure rate'e bak",
    "timeout configuration değişmiş mi kontrol et"
  ],
  "sources": [
    {
      "documentId": "doc_001",
      "chunkId": "chunk_001",
      "title": "Card Payment Error Codes"
    }
  ],
  "confidence": 0.78
}
```

If not found, return `ANALYSIS_NOT_FOUND`.

---

## 11.11 Ticket Draft

```text
POST /api/v1/tickets/draft
```

Request format:

```json
{
  "analysisId": "analysis_001"
}
```

Response:

```json
{
  "ticketDraftId": "ticket_001",
  "title": "Issuer Gateway Timeout on Authorization Flow",
  "description": "Transactions failed with payment error code 91 and AUTH_RESPONSE_TIMEOUT logs.",
  "impact": "Authorization flow may be affected for selected issuer transactions.",
  "suggestedInvestigation": [
    "Check issuer-gateway response time",
    "Review timeout configuration"
  ],
  "labels": [
    "card-payments",
    "issuer-gateway",
    "authorization",
    "timeout"
  ]
}
```

If analysisId is not found, return `ANALYSIS_NOT_FOUND`.

---

## 11.12 Feedback

```text
POST /api/v1/feedback
```

Feedback is inline. Do not create a standalone Feedback page in MVP.

Request:

```json
{
  "targetType": "answer",
  "targetId": "ans_001",
  "rating": 4,
  "isHelpful": true,
  "comment": "Useful answer with correct source."
}
```

Allowed `targetType` values:

```text
answer
analysis
ticketDraft
```

Response:

```json
{
  "feedbackId": "fb_001",
  "targetType": "answer",
  "targetId": "ans_001",
  "status": "saved",
  "createdAt": "2026-07-05T12:31:00Z"
}
```

If target is not found, return:

```json
{
  "errorCode": "FEEDBACK_TARGET_NOT_FOUND",
  "message": "Feedback target could not be found.",
  "traceId": "trc_feedback_001",
  "timestamp": "2026-07-05T12:31:00Z",
  "details": {
    "targetType": "answer",
    "targetId": "ans_unknown"
  }
}
```

---

# 12. Standard Error Responses

All endpoints must return errors in this format:

```json
{
  "errorCode": "VALIDATION_ERROR",
  "message": "paymentErrorCode field is required.",
  "traceId": "trc_1a2b3c4d",
  "timestamp": "2026-07-05T12:31:00Z",
  "details": {
    "field": "paymentErrorCode"
  }
}
```

Clarification:

```text
errorCode in this standard error response means HTTP/application error type.
paymentErrorCode means card payment response/error code such as 05 or 91.
```

## 12.1 Required Error Codes

Use these exact error codes:

```text
VALIDATION_ERROR
INVALID_ENUM_VALUE
INVALID_DEMO_ROLE
ROLE_NOT_ALLOWED
DOCUMENT_NOT_FOUND
ANALYSIS_NOT_FOUND
PAYMENT_ERROR_CODE_NOT_FOUND
FEEDBACK_TARGET_NOT_FOUND
INTERNAL_SERVER_ERROR
```

## 12.2 404 Examples

Document not found:

```json
{
  "errorCode": "DOCUMENT_NOT_FOUND",
  "message": "Document could not be found.",
  "traceId": "trc_not_found_001",
  "timestamp": "2026-07-05T12:31:00Z",
  "details": {
    "documentId": "doc_unknown"
  }
}
```

Analysis not found:

```json
{
  "errorCode": "ANALYSIS_NOT_FOUND",
  "message": "Incident analysis could not be found.",
  "traceId": "trc_not_found_002",
  "timestamp": "2026-07-05T12:31:00Z",
  "details": {
    "analysisId": "analysis_unknown"
  }
}
```

## 12.3 Invalid Enum Example

```json
{
  "errorCode": "INVALID_ENUM_VALUE",
  "message": "service must be one of the allowed values.",
  "traceId": "trc_invalid_enum_001",
  "timestamp": "2026-07-05T12:31:00Z",
  "details": {
    "field": "service",
    "received": "issuerGateway",
    "allowedValues": [
      "issuer-gateway",
      "authorization-service",
      "switch-adapter",
      "acs-connector",
      "settlement-service",
      "refund-service",
      "unknown"
    ]
  }
}
```

Also propagate or generate `X-Trace-Id` for requests.

---

# 13. LLM Behavior

The app may use an LLM, but it must also work in mock mode.

## 13.1 MOCK_LLM Mode

If `MOCK_LLM=true`, return deterministic demo responses.

Examples:

```text
- For question containing 91, return a source-grounded explanation for payment error code 91.
- For log containing AUTH_RESPONSE_TIMEOUT, return parsed timeout fields.
- For incident analysis with paymentErrorCode=91, return a root cause hypothesis and similar incident INC-1042.
- For ticket draft, return a fixed Jira-style draft.
```

## 13.2 Real LLM Mode

If API keys are provided and `MOCK_LLM=false`, use a real LLM.

Rules:

```text
1. If MOCK_LLM=true, always use mock behavior regardless of LLM_PROVIDER.
2. If MOCK_LLM=false, use LLM_PROVIDER.
3. Always request valid JSON.
4. Do not expose hidden reasoning or chain-of-thought.
5. Return only final JSON.
6. Confidence values are self-assessed support scores, not calibrated probabilities.
```

---

# 14. Prompts Used by the Application

These prompts are implementation details for the application's internal LLM calls. They are not the main project; the main project is the RAG assistant system.

## 14.1 RAG Q&A Prompt

```text
SYSTEM:
You are a technical assistant for the Card Payment Systems team.
Answer only using the provided retrieved context.
If the answer is not supported by the context, say that the available documents do not contain enough information.
Never invent payment error code meanings, transaction behavior, or internal system rules.
Respond in the same language as the user question.
Return only valid JSON.

JSON schema:
{
  "answer": string,
  "confidence": number,
  "sources": [
    {
      "documentId": string,
      "chunkId": string,
      "title": string
    }
  ]
}

USER:
Question:
{{question}}

Retrieved context:
{{chunks}}
```

## 14.2 Log Parsing Prompt

```text
SYSTEM:
Extract structured fields from the log line.
Use only information present in the log.
If unknown, return null.
Return only valid JSON.

JSON schema:
{
  "event": string | null,
  "service": string | null,
  "problemType": string | null,
  "relatedFlow": string | null
}

Examples:

Log:
AUTH_RESPONSE_TIMEOUT at issuer-gateway

Output:
{
  "event": "AUTH_RESPONSE_TIMEOUT",
  "service": "issuer-gateway",
  "problemType": "timeout",
  "relatedFlow": "authorization"
}

USER:
{{logMessage}}
```

## 14.3 Incident Analysis Prompt

```text
SYSTEM:
Analyze the incident using only the provided evidence.
Do not use external knowledge.
Do not present hypotheses as final truth.
Return only valid JSON.

Input:
- Payment error code info: {{paymentErrorCodeInfo}}
- Parsed log: {{parsedLog}}
- Retrieved documentation: {{retrievedChunks}}
- Similar incidents: {{similarIncidents}}

JSON schema:
{
  "summary": string,
  "likelyRootCauses": [
    {
      "cause": string,
      "confidence": number,
      "reason": string
    }
  ],
  "suggestedActions": [string],
  "sources": [
    {
      "documentId": string,
      "chunkId": string,
      "title": string
    }
  ],
  "confidence": number
}
```

## 14.4 Ticket Draft Prompt

```text
SYSTEM:
Convert the incident analysis into a Jira-style ticket draft.
Do not add claims beyond the analysis.
This is a draft for human review.
Return only valid JSON.

JSON schema:
{
  "title": string,
  "description": string,
  "impact": string,
  "suggestedInvestigation": [string],
  "labels": [string]
}
```

---

# 15. PII Masking Requirements

Implement `MaskingService`.

It must mask:

```text
- Card numbers
- CVV-like values
- IBAN
- TCKN-like 11-digit identifiers
- Phone numbers
- Customer names only if explicitly labeled
```

Examples:

```text
Card: 5521000012345678
→ Card: 5521 **** **** 5678
```

```text
IBAN: TR120006200000000006672315
→ IBAN: TR12 **** **** **** 2315
```

```text
TCKN: 12345678901
→ TCKN: *********01
```

```text
Phone: +90 532 123 45 67
→ Phone: +90 532 *** ** 67
```

```text
Customer Name: Ayşe Yılmaz
→ Customer Name: [MASKED_CUSTOMER]
```

Never send unmasked sensitive values to the LLM.

---

# 16. Sample Data

Include sample data so the app runs without company data.

## 16.1 Startup Loading Rule

If `AUTO_LOAD_SAMPLE_DATA=true`, on backend startup:

```text
1. Load sample_error_codes.json
2. Load sample_incidents.json
3. Auto-ingest sample_documents/error_codes.md
```

## 16.2 `sample_error_codes.json`

```json
[
  {
    "code": "05",
    "meaning": "Do Not Honor",
    "category": "authorization",
    "possibleCauses": [
      "Issuer declined the transaction",
      "Card limit issue",
      "Suspicious transaction rule triggered"
    ],
    "relatedServices": ["authorization-service", "issuer-gateway"],
    "severity": "medium",
    "suggestedActions": [
      "Check issuer response",
      "Verify transaction amount",
      "Review fraud/decline reason if available"
    ]
  },
  {
    "code": "91",
    "meaning": "Issuer or switch inoperative",
    "category": "authorization",
    "possibleCauses": [
      "Issuer unavailable",
      "Network timeout",
      "Switch response delay"
    ],
    "relatedServices": ["issuer-gateway", "switch-adapter"],
    "severity": "medium-high",
    "suggestedActions": [
      "Check issuer-gateway logs",
      "Review response time metrics",
      "Check retry policy and timeout configuration"
    ]
  }
]
```

## 16.3 `sample_incidents.json`

This file is used by the MVP lightweight similar incident search.

Matching can be simple:

```text
score +1 if paymentErrorCode matches
score +1 if service matches affectedService
score +1 if flow matches
score +1 if log keywords appear in symptoms
similarity = score / 4
```

```json
[
  {
    "incidentId": "INC-1042",
    "title": "Issuer response timeout during authorization",
    "symptoms": "Transactions failed with payment error code 91 and AUTH_RESPONSE_TIMEOUT logs.",
    "affectedService": "issuer-gateway",
    "flow": "authorization",
    "paymentErrorCode": "91",
    "rootCause": "Gateway timeout threshold was too low for a slow issuer response.",
    "resolution": "Retry timeout configuration was updated.",
    "severity": "medium-high"
  }
]
```

## 16.4 `sample_documents/error_codes.md`

```markdown
# Card Payment Error Codes

| Payment Error Code | Meaning | Possible Cause | Suggested Action |
|---|---|---|---|
| 05 | Do Not Honor | Issuer declined, limit issue, suspicious transaction | Check issuer response and transaction amount |
| 91 | Issuer or Switch Inoperative | Issuer unavailable, network timeout, switch response delay | Check issuer-gateway logs and retry policy |
```

---

# 17. Frontend Requirements

The UI can be simple.

## 17.1 Pages

```text
1. Dashboard
2. Document Management
3. Ask Documentation
4. Analyze Incident
```

Feedback is inline under answers and analyses. Do not create a standalone Feedback page in MVP.

## 17.2 Dashboard Page

Use:

```text
GET /api/v1/dashboard/stats
```

Show:

```text
- Number of documents
- Number of chunks
- Number of questions
- Number of answers
- Number of analyses
- Number of feedback items
- MOCK_LLM mode status
```

## 17.3 Document Management Page

Use:

```text
POST /api/v1/documents/ingest
GET /api/v1/documents
GET /api/v1/documents/{documentId}
GET /api/v1/documents/{documentId}/ingestion-status
```

Show:

```text
- Document title input
- documentType selector
- service selector
- flow selector
- content textarea
- Ingest button
- Documents list
- Detail link/button for each document
- Ingestion status
```

When the user clicks a document in the list, call `GET /api/v1/documents/{documentId}` and show:

```text
- Title
- documentType
- service
- flow
- contentPreview
- chunkCount
- ingestionStatus
```

## 17.4 Ask Documentation Page

Use:

```text
POST /api/v1/chat/ask
POST /api/v1/feedback
GET /api/v1/error-codes/{paymentErrorCode}
```

Routing rule:

```text
If the user input is only a direct payment error code pattern, call:
GET /api/v1/error-codes/{paymentErrorCode}

Examples:
- "91" → GET /api/v1/error-codes/91
- "05" → GET /api/v1/error-codes/05

Otherwise, call:
POST /api/v1/chat/ask

Examples:
- "91 hata kodu ne anlama geliyor?" → POST /api/v1/chat/ask
- "issuer gateway timeout olursa neye bakmalıyım?" → POST /api/v1/chat/ask
```

Suggested direct error-code pattern:

```text
^\d{2}$
```

Include:

```text
- Question input
- Optional filters using allowed values
- Ask button
- Answer card
- Sources list
- Confidence/self-support value
- Inline feedback buttons
```

## 17.5 Analyze Incident Page

Use:

```text
POST /api/v1/incidents/analyze
GET /api/v1/incidents/{analysisId}
POST /api/v1/tickets/draft
POST /api/v1/feedback
```

Include:

```text
- paymentErrorCode input
- Service input using allowed values
- Log message input
- Flow input using allowed values
- Additional context input
- Analyze button
- Parsed log display
- Payment error code explanation
- Similar incidents
- Likely root causes
- Suggested actions
- Sources
- Generate ticket draft button
- Inline feedback buttons
```

---

# 18. Tests

Implement basic tests.

Use these default test tools:

```text
Backend:
pytest

Frontend:
vitest or React Testing Library if tests are added

Minimum:
backend unit tests are required;
frontend tests are optional for MVP.
```

Required tests:

```text
- MaskingService masks card numbers, IBANs, TCKN, and phone numbers
- MaskingService masks customer names only when explicitly labeled, for example `Customer Name: Ayşe Yılmaz` → `Customer Name: [MASKED_CUSTOMER]`
- MaskingService does not blindly mask ordinary Turkish names in unrelated text unless they are explicitly labeled as customer/cardholder data
- RBAC blocks unauthorized role access
- Invalid X-Demo-Role returns INVALID_DEMO_ROLE
- Invalid enum value returns INVALID_ENUM_VALUE
- Log parser returns valid JSON
- Payment error code lookup works for 05 and 91
- Similar incident matching returns INC-1042 for paymentErrorCode=91 + issuer-gateway + authorization
- Chat endpoint returns sources
- Chat endpoint returns unsupported-question response when no evidence exists
- Incident analyze endpoint returns parsed log, suggested actions, similar incidents, and sources
- GET /api/v1/incidents/{analysisId} returns stored analysis
- Ticket draft works with analysisId
- Feedback works for answer and analysis targets
- MOCK_LLM mode works without API keys
- Standard error response uses errorCode for HTTP/application errors
- Health endpoint works without RBAC header
```

---

# 19. Acceptance Criteria

The MVP is complete when:

```text
1. The project runs locally.
2. Backend enables CORS for the React dev server.
3. MOCK_LLM=true works without external API keys.
4. AUTO_LOAD_SAMPLE_DATA=true loads sample data on startup.
5. Sample documents can be ingested manually.
6. GET /api/v1/documents returns ingested documents.
7. GET /api/v1/documents/{documentId}/ingestion-status works and uses ingestionStatus.
8. GET /api/v1/error-codes/91 works.
9. User can ask: "91 hata kodu ne anlama geliyor?"
10. The answer includes source citation.
11. Unsupported questions do not invent answers.
12. User can analyze:
    paymentErrorCode = 91
    service = issuer-gateway
    logMessage = AUTH_RESPONSE_TIMEOUT at issuer-gateway
13. The system returns parsed log, payment error code info, root cause hypotheses, similar incidents, suggested actions, and sources.
14. GET /api/v1/incidents/{analysisId} returns the stored analysis.
15. Ticket draft endpoint works with analysisId.
16. PII masking works.
17. Basic RBAC works with X-Demo-Role.
18. Feedback works for both answer and analysis.
19. README includes setup, run instructions, API examples, limitations, and demo flow.
```

---

# 20. README Requirements

Create a clear `README.md` with:

```text
- Project description
- Architecture
- Tech stack
- How to run
- Environment variables
- MOCK_LLM mode
- AUTO_LOAD_SAMPLE_DATA behavior
- Basic RBAC and X-Demo-Role usage
- API examples
- Demo flow
- Known limitations
- Future improvements
```

Include these limitations:

```text
Confidence values are model self-assessments based on retrieved evidence, not statistically calibrated probabilities.

Ingestion is synchronous in the MVP but exposes an ingestion-status endpoint for future async compatibility.

Document ingestion is text-based JSON in the MVP. Multipart file upload is out of scope.

The system uses synthetic/sample data only and must not process real cardholder or customer data.
```

---

# 21. Suggested Demo Flow

Use this flow for final demo:

```text
1. Start backend and frontend.
2. Confirm MOCK_LLM=true and AUTO_LOAD_SAMPLE_DATA=true.
3. Open Dashboard and show sample data loaded.
4. Open Document Management and show sample document/chunks.
5. Ask: "91 hata kodu ne anlama geliyor?"
6. Show answer, confidence, and sources.
7. Ask an unsupported question and show safe unsupported response.
8. Analyze incident:
   paymentErrorCode: 91
   service: issuer-gateway
   logMessage: AUTH_RESPONSE_TIMEOUT at issuer-gateway
   flow: authorization
9. Show parsed log, error code info, similar incident, likely root causes, suggested actions, and sources.
10. Generate ticket draft from analysisId.
11. Submit inline feedback.
12. Show README setup and tests.
```

---

# 22. Final Instruction

Build the MVP now.

If a component is unavailable in the environment, create a simple fallback and document it.

The final output must be a runnable project, not only documentation.
