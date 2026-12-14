from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session
from app.database.connection import get_db

app = FastAPI(
    title="API serwera Honeypot",
    description="Symulacja panelu sterowania serwerem firmowym",
    version="0.1.0",
)

@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "application": "server-honeypot",
    }

@app.get("/health/database")
def database_health_check(db: Session = Depends(get_db)):
    try:
        db.execute(text("Select 1"))

        return {
            "status": "ok",
            "database": "connected"
        }
    except Exception:
        raise HTTPException(
            status_code = 503,
            detail = "Database connection failed"
        )


@app.get("/")
def root():
    return {
        "message": "API serwera Honeypot"
    }