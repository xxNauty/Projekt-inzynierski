from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session
from app.core.exceptions import general_exception_handler
from app.database import engine, SessionLocal
from contextlib import asynccontextmanager
from app.services.account_sync import synchronize_accounts
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded

async def lifespan(app: FastAPI):
    db = SessionLocal()

    try:
        result = synchronize_accounts(db)
        print(f"Account synchronization: {result}")
    finally:
        db.close()

    yield


app = FastAPI(
    title="API serwera Honeypot",
    description="Symulacja panelu sterowania serwerem firmowym",
    version="0.1.0",
    lifespan = lifespan
)

app.add_exception_handler(
    Exception,
    general_exception_handler
)

@app.get("/", tags=['main'])
def root():
    return {
        "message": "API serwera Honeypot"
    }

@app.get("/health", tags=['main'])
async def health():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "ok",
            "database": "connected"
        }

    except Exception:
        raise HTTPException(
            status_code=503,
            detail={
                "status": "error",
                "database": "disconnected"
            }
        )

# @app.get("/test-error")
# async def test_error():
#     raise RuntimeError("Test exception")


