# Backend

Synthetic demo-only FastAPI backend for CardPay AI Incident Assistant.

## Run

```bash
pip install -r requirements.txt
pytest
uvicorn app.main:app --reload
```

## Key endpoints

- `GET /api/v1/health`
- `GET /api/v1/dashboard/stats`
- `POST /api/v1/documents/ingest`
- `GET /api/v1/documents`
- `GET /api/v1/error-codes/91`
- `POST /api/v1/chat/ask`
- `POST /api/v1/incidents/analyze`
- `GET /api/v1/incidents/{analysisId}`
- `POST /api/v1/tickets/draft`
- `POST /api/v1/feedback`

## Notes

- `MOCK_LLM=true` behavior is implemented with deterministic mock responses.
- `AUTO_LOAD_SAMPLE_DATA=true` loads synthetic error codes, incidents, and documentation on startup.
- Confidence values are self-assessed support scores, not calibrated probabilities.
