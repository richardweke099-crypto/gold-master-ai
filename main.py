import json
import os
import time
from datetime import datetime, timezone
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(
    title="GOLD MASTER AI API",
    version="2.2.0",
    description="Multi-market MT5 data receiver and USD economic calendar proxy."
)

# Allow GOLD MASTER AI Netlify dashboards to communicate with Render.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://curious-valkyrie-577aab.netlify.app",
        "https://merry-entremet-24ec12.netlify.app",
        "https://eloquent-parfait-ef8ae2.netlify.app"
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

# The free USD calendar has a daily request limit. Cache the upstream
# response for 15 minutes so dashboard refreshes do not hit the provider
# on every page load.
FXMACRODATA_CALENDAR_URL = "https://api.fxmacrodata.com/v1/calendar/usd"
CALENDAR_CACHE_SECONDS = 15 * 60
calendar_cache: dict[str, Any] = {
    "fetched_at_epoch": 0.0,
    "payload": None
}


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
        "version": "2.2.0",
        "message": "Multi-market API and USD calendar proxy are running."
    }


@app.get("/health")
def health():
    return {
        "ok": True,
        "status": "healthy",
        "markets_received": len(markets),
        "symbols": list(markets.keys()),
        "usd_calendar_cached": calendar_cache["payload"] is not None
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


@app.get("/api/news/usd-calendar")
def usd_calendar():
    """
    Server-side proxy for the public FXMacroData USD release calendar.

    The provider does not enable browser CORS, so the Netlify dashboard
    calls this Render endpoint instead of calling FXMacroData directly.
    The upstream free USD calendar supports no-key access, with a
    15-minute data delay and a 100-request daily limit.
    """
    now = time.time()
    cached_payload = calendar_cache["payload"]
    cache_age = now - float(calendar_cache["fetched_at_epoch"] or 0)

    if cached_payload is not None and cache_age < CALENDAR_CACHE_SECONDS:
        return {
            **cached_payload,
            "cached": True,
            "cache_age_seconds": int(cache_age)
        }

    query = urlencode({
        "timezone": "Africa/Lagos",
        "limit": 100
    })
    url = f"{FXMACRODATA_CALENDAR_URL}?{query}"

    request = Request(
        url,
        headers={
            "Accept": "application/json",
            "User-Agent": "GOLD-MASTER-AI/2.2"
        },
        method="GET"
    )

    try:
        with urlopen(request, timeout=20) as response:
            status_code = response.status
            raw_body = response.read().decode("utf-8")

        if status_code != 200:
            raise HTTPException(
                status_code=502,
                detail=f"USD calendar provider returned HTTP {status_code}."
            )

        upstream = json.loads(raw_body)

        if not isinstance(upstream, dict) or not isinstance(upstream.get("data"), list):
            raise HTTPException(
                status_code=502,
                detail="USD calendar provider returned an unexpected response."
            )

        events = upstream["data"]
        fetched_at = datetime.now(timezone.utc).isoformat()

        payload = {
            "ok": True,
            "available": True,
            "provider": "FXMacroData",
            "currency": upstream.get("currency", "USD"),
            "timezone": upstream.get("requested_timezone", "Africa/Lagos"),
            "fetched_at": fetched_at,
            "source_delay": "The free USD feed may be delayed by 15 minutes.",
            "event_count": len(events),
            "events": events,
            # Keep the provider's original response available for debugging.
            "calendar": upstream
        }

        calendar_cache["fetched_at_epoch"] = now
        calendar_cache["payload"] = payload

        return {
            **payload,
            "cached": False,
            "cache_age_seconds": 0
        }

    except HTTPException:
        raise
    except HTTPError as exc:
        raise HTTPException(
            status_code=502,
            detail=f"USD calendar provider HTTP error: {exc.code}"
        ) from exc
    except URLError as exc:
        # If the provider is temporarily unavailable, serve the last
        # successful cached calendar rather than showing a false empty list.
        if cached_payload is not None:
            return {
                **cached_payload,
                "cached": True,
                "stale": True,
                "warning": "Provider temporarily unavailable; showing last successful calendar."
            }

        raise HTTPException(
            status_code=502,
            detail=f"Could not reach USD calendar provider: {exc.reason}"
        ) from exc
    except (TimeoutError, json.JSONDecodeError, UnicodeDecodeError) as exc:
        if cached_payload is not None:
            return {
                **cached_payload,
                "cached": True,
                "stale": True,
                "warning": "Calendar refresh failed; showing last successful calendar."
            }

        raise HTTPException(
            status_code=502,
            detail="USD calendar response timed out or could not be decoded."
        ) from exc
