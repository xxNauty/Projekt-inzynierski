from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, HTTPException
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from sqlalchemy import text
from sqlalchemy.orm import Session
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.api.routes.auth import router as auth_router
from app.core.exceptions import general_exception_handler
from app.core.rate_limit import limiter
from app.database import engine, SessionLocal
from app.services.account_sync import synchronize_accounts

async def lifespan(application: FastAPI):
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


@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": "HTTP Error",
            "message": str(exc.detail),
            "path": request.url.path,
        },
        headers=exc.headers,
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):
    return JSONResponse(
        status_code=422,
        content={
            "error": "Validation Error",
            "message": "Invalid request data",
            "details": exc.errors(),
            "path": request.url.path,
        },
    )


app.state.limiter = limiter

app.add_exception_handler(
    RateLimitExceeded,
    _rate_limit_exceeded_handler,
)

app.include_router(auth_router)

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


