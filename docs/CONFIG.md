# Config

Primary file: [`config/default.yaml`](../config/default.yaml).

## What lives there

- Venues (KuCoin first), thresholds, `top_n`
- Ingest walls (`max_kline_gets`, `secondary_http_timeout_ms`, …)
- `auto_trade` (validated fail-closed: **no futures** in `allowed_sectors`)
- Telegram settings

## Auto-execute (opt-in)

- `auto_trade.enabled_default: false`
- Lab default `dry_run: true`
- Enable from dashboard (**Автоисполнение**) or `POST /api/trade/auto` after keys
- Live money: `RADAR_PROFILE=live-money` + [`LIVE_MONEY.md`](LIVE_MONEY.md)
- Default sizing `equal_sleeves` (free USDT across spot_alts/memes/listings) — **not** a profit claim
- Kill-switch, daily/cooldown rails — [`TRADE.md`](TRADE.md)

## Env

Copy [`.env.example`](../.env.example) → `.env`. **Never commit `.env`.**

Profiles overview: [`PROFILES.md`](PROFILES.md).
