from fastapi import FastAPI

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

@app.get("/")
def root():
    return {
        "message": "API serwera Honeypot"
    }