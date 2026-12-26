# GOLD MASTER AI — MT5 receiver server

This is the first backend component for the read-only MT5 bridge.

## What it does
- Accepts the JSON payload sent by `GOLD_MASTER_BRIDGE.mq5`.
- Receives symbol, Bid/Ask/Last and M15/M30/H1/H4 candle data.
- Keeps the latest payload in memory for a simple app/API read.
- Supports Bearer-token authentication through the `API_TOKEN` environment variable.
- Does **not** place, modify or close trades.
- Does **not** generate BUY/SELL signals yet. The analysis engine is a separate next step.

## Deploy on Render
1. Upload the contents of this folder into a new `server` folder in your existing GitHub repository.
2. In Render, create a new **Web Service** and connect the GitHub repository.
3. Set the Root Directory to `server` if you uploaded this folder as `server/`.
4. Render can use `render.yaml`; confirm the service settings and deploy.
5. Copy the deployed HTTPS service URL.

## Connect the MT5 EA
After deployment, set these EA inputs:
- `InpSymbol`: `XAUUSDm` (must exactly match the symbol in Exness Market Watch).
- `InpEndpoint`: `https://YOUR-RENDER-SERVICE.onrender.com/api/mt5/market-data`
- `InpApiToken`: the generated `API_TOKEN` value from the Render environment settings.

Then in MT5:
1. Open Tools → Options → Expert Advisors.
2. Enable **Allow WebRequest for listed URL**.
3. Add only the base URL of your deployed service, e.g. `https://YOUR-RENDER-SERVICE.onrender.com`.
4. Keep the EA's trading permission disabled; this EA is read-only.

## API checks
- `GET /health` returns server health.
- `GET /api/mt5/latest-data` returns the most recently received MT5 payload.
- `POST /api/mt5/market-data` receives the EA payload.

## Important limitations
The latest payload is stored in process memory, so it can reset when the service restarts and is not a permanent history database. A free hosting plan may sleep or have usage limits. This receiver alone does not provide 24/5 monitoring or AI signals. Add persistent storage, a market-structure analysis engine, news/calendar integration and notification delivery before describing the complete product as operational.
