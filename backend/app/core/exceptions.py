from fastapi import Request
from fastapi.responses import JSONResponse

async def general_exception_handler(
    request: Request,
    exc: Exception
):
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal Server Error",
            "message": "Wystapil nieoczekiwany blad serwera",
            "path": request.url.path
        }
    )