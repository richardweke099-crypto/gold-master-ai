
import os
import hmac
from datetime import datetime, timezone
from typing import Any

from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(
    title="GOLD MASTER AI API",
    version="1.0.0",
    description="Read-only MT5 market-data receiver.",
)

# Allow the dashboard to read market data.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["GET"],
    allow_headers=["*"],
)

API_TOKEN = os.getenv("API_TOKEN", "").strip()

_latest_payload: dict[str, Any] | None = None
_last_received_at: str | None = None


class MarketData(BaseModel):
    app: str
    version: str = "1.0"
    broker: str
    platform: str
    symbol: str
    time: int
    bid: float
    ask: float
    last: float = 0.0
    timeframes: dict[str, list[dict[str, Any]]] = Field(
        default_factory=dict
    )


@app.get("/")
def root():
    return {
        "service": "GOLD MASTER AI API",
        "status": "online",
        "mode": "read-only",
        "note": "Receives MT5 market data. Does not place trades.",
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/api/mt5/market-data")
def receive_market_data(
    payload: MarketData,
    authorization: str | None = Header(default=None),
):
    global _latest_payload, _last_received_at

    if API_TOKEN:
        expected = f"Bearer {API_TOKEN}"
        if authorization is None or not hmac.compare_digest(
            authorization, expected
        ):
            raise HTTPException(
                status_code=401,
                detail="Invalid or missing API token",
            )

    if payload.app != "GOLD_MASTER_AI":
        raise HTTPException(
            status_code=400,
            detail="Unexpected app",
        )

    if payload.platform != "MT5":
        raise HTTPException(
            status_code=400,
            detail="Unexpected platform",
        )

    if not payload.symbol:
        raise HTTPException(
            status_code=400,
            detail="Missing symbol",
        )

    if payload.ask < payload.bid:
        raise HTTPException(
            status_code=400,
            detail="Ask price is below bid price",
        )

    _latest_payload = payload.model_dump()
    _last_received_at = datetime.now(timezone.utc).isoformat()

    return {
        "ok": True,
        "message": "Market data received",
        "symbol": payload.symbol,
        "received_at": _last_received_at,
        "read_only": True,
        "signal": None,
        "note": "Analysis engine is not connected yet.",
    }


@app.get("/api/mt5/latest-data")
def latest_market_data():
    if _latest_payload is None:
        return {
            "ok": True,
            "available": False,
            "message": "No MT5 data received yet",
        }

    return {
        "ok": True,
        "available": True,
        "received_at": _last_received_at,
        "market_data": _latest_payload,
    }
    
