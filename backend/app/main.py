from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[2] / '.env')

import os
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api.chat import router as chat_router
from app.api.dashboard import router as dashboard_router
from app.api.documents import router as documents_router
from app.api.error_codes import router as error_codes_router
from app.api.feedback import router as feedback_router
from app.api.health import router as health_router
from app.api.incidents import router as incidents_router
from app.api.tickets import router as tickets_router
from app.services.error_utils import build_error
from app.services.storage_service import storage


app = FastAPI(title="CardPay AI Incident Assistant", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


origins = [origin.strip() for origin in os.getenv("CORS_ORIGINS", "http://localhost:5173").split(",") if origin.strip()]


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    if isinstance(exc.detail, dict) and "errorCode" in exc.detail:
        return JSONResponse(status_code=exc.status_code, content=exc.detail)
    return JSONResponse(
        status_code=exc.status_code,
        content=build_error("VALIDATION_ERROR", str(exc.detail), request),
    )


@app.exception_handler(Exception)
async def generic_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content=build_error(
            "INTERNAL_SERVER_ERROR",
            "Unexpected server error.",
            request,
            {"error": str(exc)},
        ),
    )


@app.on_event("startup")
def startup():
    if os.getenv("AUTO_LOAD_SAMPLE_DATA", "true").lower() == "true":
        storage.load_sample_data()


# Make sample data available even in tests that instantiate TestClient without lifespan context.
if os.getenv("AUTO_LOAD_SAMPLE_DATA", "true").lower() == "true":
    storage.load_sample_data()


app.include_router(health_router)
app.include_router(dashboard_router)
app.include_router(documents_router)
app.include_router(error_codes_router)
app.include_router(chat_router)
app.include_router(incidents_router)
app.include_router(tickets_router)
app.include_router(feedback_router)
