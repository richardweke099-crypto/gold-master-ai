
import os
import hmac
from datetime import datetime, timezone
from typing import Any, Optional

from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="GOLD MASTER AI API",
    version="1.0.0",
    description="Read-only MT5 market-data receiver.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)

API_TOKEN = os.getenv("API_TOKEN", "").strip()

_latest_payload: Optional[dict[str, Any]] = None
_received_at: Optional[str] = None


@app.get("/")
def home():
    return {
        "ok": True,
        "app": "GOLD MASTER AI",
        "message": "API is running."
    }


@app.get("/health")
def health():
    return {
        "ok": True,
        "status": "healthy",
        "app": "GOLD MASTER AI"
    }


@app.post("/api/mt5/market-data")
def receive_market_data(
    payload: dict[str, Any],
    authorization: Optional[str] = Header(default=None)
):
    global _latest_payload, _received_at

    if API_TOKEN:
        expected = f"Bearer {API_TOKEN}"

        if not authorization or not hmac.compare_digest(
            authorization.strip(), expected
        ):
            raise HTTPException(
                status_code=401,
                detail="Invalid or missing API token"
            )

    symbol = str(payload.get("symbol", "")).strip()

    if not symbol:
        raise HTTPException(
            status_code=400,
            detail="Missing market symbol"
        )

    _latest_payload = payload
    _received_at = datetime.now(timezone.utc).isoformat()

    return {
        "ok": True,
        "message": "MT5 market data received",
        "symbol": symbol,
        "received_at": _received_at
    }


@app.get("/api/mt5/latest-data")
def latest_market_data():
    if _latest_payload is None:
        return {
            "ok": True,
            "available": False,
            "message": "No MT5 data received yet"
        }

    return {
        "ok": True,
        "available": True,
        "received_at": _received_at,
        "market_data": _latest_payload
    }
    
