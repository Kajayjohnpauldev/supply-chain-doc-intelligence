"""FastAPI application entry point.

Step 1 (now): a minimal app with a /health check so the skeleton is runnable.
Step 7 (later): the real endpoints get wired here:
    POST /extract            -> PDF in, structured JSON out
    POST /process            -> extract + validate + save to MySQL
    GET  /documents          -> list saved documents
    GET  /documents/{id}     -> fetch one saved document
"""

from fastapi import FastAPI

app = FastAPI(
    title="Supply Chain Document Intelligence Agent",
    version="0.1.0",
    description="Reads a supply-chain PDF, extracts structured fields with an LLM, "
    "and flags discrepancies against the expected record.",
)


@app.get("/health")
def health() -> dict:
    """Liveness check. Returns ok so we can confirm the server is up."""
    return {"status": "ok"}
