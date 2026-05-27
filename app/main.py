from datetime import UTC, datetime

from fastapi import FastAPI

from app.config import settings

app = FastAPI(
    title="argent ACPE API",
    description="Core platform for trust-oriented proof services.",
    version="0.1.0",
)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "environment": settings.environment}


@app.get("/")
def root() -> dict[str, str]:
    return {
        "company": settings.company_name,
        "motto": settings.motto,
        "service": "proof-platform",
        "timestamp_utc": datetime.now(UTC).isoformat(),
    }
