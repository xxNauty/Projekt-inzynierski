from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session
from app.core.exceptions import general_exception_handler
from app.database import engine

app = FastAPI(
    title="API serwera Honeypot",
    description="Symulacja panelu sterowania serwerem firmowym",
    version="0.1.0",
)

app.add_exception_handler(
    Exception,
    general_exception_handler
)

@app.get("/")
def root():
    return {
        "message": "API serwera Honeypot"
    }

@app.get("/health")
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


