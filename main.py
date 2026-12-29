
import os
from datetime import datetime, timezone
from typing import Any

from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(
    title="GOLD MASTER AI API",
    version="2.1.0",
    description="Multi-market MT5 data receiver for GOLD MASTER AI."
)

# Allow the Netlify dashboard to communicate with Render.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://curious-valkyrie-577aab.netlify.app"
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)

API_TOKEN = os.getenv("API_TOKEN", "").strip()

ALLOWED_SYMBOLS = {
    "XAUUSDm",
    "EURUSDm",
    "GBPUSDm",
    "USDJPYm",
    "USDCHFm",
    "AUDUSDm",
    "USDCADm"
}

# Store the latest data separately for every symbol.
markets: dict[str, dict[str, Any]] = {}


class MarketData(BaseModel):
    app: str
    broker: str
    platform: str
    symbol: str
    time: int
    bid: float
    ask: float
    timeframes: dict[str, Any]


def check_token(authorization: str | None):
    if not API_TOKEN:
        return

    expected = f"Bearer {API_TOKEN}"

    if authorization != expected:
        raise HTTPException(
            status_code=401,
            detail="Invalid API token"
        )


@app.get("/")
def home():
    return {
        "ok": True,
        "app": "GOLD MASTER AI",
        "version": "2.1.0",
        "message": "Multi-market API is running."
    }


@app.get("/health")
def health():
    return {
        "ok": True,
        "status": "healthy",
        "markets_received": len(markets),
        "symbols": list(markets.keys())
    }


@app.post("/api/mt5/market-data")
def receive_market_data(
    data: MarketData,
    authorization: str | None = Header(default=None)
):
    check_token(authorization)

    symbol = data.symbol.strip()

    if symbol not in ALLOWED_SYMBOLS:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported symbol: {symbol}"
        )

    market_payload = data.model_dump()

    markets[symbol] = {
        "received_at": datetime.now(timezone.utc).isoformat(),
        "market_data": market_payload
    }

    return {
        "ok": True,
        "message": "Market data received successfully.",
        "symbol": symbol,
        "markets_received": len(markets)
    }


@app.get("/api/mt5/latest-data")
def latest_data():
    if not markets:
        return {
            "ok": True,
            "available": False,
            "message": "No MT5 data received yet."
        }

    latest_symbol = max(
        markets,
        key=lambda symbol: markets[symbol]["received_at"]
    )

    latest = markets[latest_symbol]
    market_payload = latest["market_data"]

    return {
        "ok": True,
        "available": True,
        "received_at": latest["received_at"],

        # Both names are provided for compatibility.
        "market_data": market_payload,
        "data": market_payload,

        "markets_received": len(markets),
        "symbols": list(markets.keys())
    }


@app.get("/api/mt5/all-data")
def all_market_data():
    return {
        "ok": True,
        "available": bool(markets),
        "markets_received": len(markets),
        "markets": markets
    }


@app.get("/api/mt5/latest-data/{symbol}")
def symbol_data(symbol: str):
    symbol = symbol.strip()

    if symbol not in markets:
        return {
            "ok": True,
            "available": False,
            "symbol": symbol,
            "message": "No data received for this symbol yet."
        }

    latest = markets[symbol]
    market_payload = latest["market_data"]

    return {
        "ok": True,
        "available": True,
        "received_at": latest["received_at"],
        "symbol": symbol,
        "market_data": market_payload,
        "data": market_payload
    }
