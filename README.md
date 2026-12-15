<p align="center">
  <a href="https://github.com/Gruver87">
    <img src="https://raw.githubusercontent.com/Gruver87/Gruver87/main/assets/card-dup-market-radar.png" alt="dup-market-radar — Spot Market Cockpit & Mobile PWA" width="880" />
  </a>
</p>

# DUP Market Radar

**Watchlist и алерты для крипторынка: спот, фьючерсы (только наблюдение), мемы, стейблы, листинги, крупные принты. Локально на Windows · Linux · macOS.**

**Version:** 0.2.116 · [DUP Labs](https://github.com/Gruver87) · Uladzimir Dabranski

[![ci](https://github.com/Gruver87/dup-market-radar/actions/workflows/ci.yml/badge.svg)](https://github.com/Gruver87/dup-market-radar/actions/workflows/ci.yml)
[![release](https://img.shields.io/github/v/release/Gruver87/dup-market-radar?display_name=tag)](https://github.com/Gruver87/dup-market-radar/releases)

> Не финансовый совет. Не брокер. Полный текст: [`docs/DISCLAIMER.md`](docs/DISCLAIMER.md).

## Что делает

- **Watchlist** — спот, фьючерсы (watch-only), мемы, стейблы, листинги, whales (size proxy).
- **MTF** — короткие окна 15m / 1h / 4h для sampled top-N.
- **Дайджесты** — 1h movers, funding extremes, listings, status.
- **Алерты** — цена, ±%, funding/OI watch.
- **Dashboard** — веб-панель на localhost ([`docs/CONSOLE.md`](docs/CONSOLE.md)).
- **Telegram** — бот (`/watch`, `/price`, `/digest`, `/funding`, …) — [`docs/TELEGRAM.md`](docs/TELEGRAM.md).
- **PWA** — пульт на телефоне к хосту — [`docs/PWA.md`](docs/PWA.md).

| Русский | English |
|---------|---------|
| ![пульт RU](docs/console/console-ru.png) | ![console EN](docs/console/console-en.png) |

## Чего НЕ делает

- Не даёт сигналов и предсказаний прибыли.
- Не даёт финансовых советов.
- Не торгует автоматически, пока ты явно не включишь opt-in auto-trade (default **OFF**; нужны keys + `dry_run=false`; kill-switch).
- **Не торгует фьючерсами** — futures только наблюдение; futures auto **never**.

## Установка

```powershell
cd dup-market-radar
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
.\scripts\build_native.ps1   # optional; лучше для prod-like score
copy .env.example .env       # ключи — только если торгуешь
.\scripts\run_radar.ps1
```

Открой [http://127.0.0.1:8787/](http://127.0.0.1:8787/).

Docker (python-lab, без native wheel):

```powershell
docker compose up --build
```

Новичкам: [`docs/START_HERE.md`](docs/START_HERE.md).

## Быстрый старт

```powershell
.\scripts\run_radar.ps1
# → http://127.0.0.1:8787/  Watchlist · Markets · Ops · Help
```

## Ключевые CLI-команды

| Команда | Что делает |
|---------|------------|
| `.\scripts\run_radar.ps1` | Запустить Radar |
| `.\scripts\ops_board.ps1` | Статус-борд |
| `.\scripts\go_ready.ps1` | Ops-ready checklist |
| `.\scripts\verify.ps1 -Profile Quick` | Быстрая проверка |
| `.\scripts\verify.ps1 -Profile Full` | Полная проверка |

Остальные профили и скрипты: [`docs/ADVANCED_CLI.md`](docs/ADVANCED_CLI.md).

## Что Radar НЕ ловит

- Гарантий прибыли, «альфы», сигналов «купить завтра».
- Полного universe на всех биржах (MTF = sampled top-N / ensure_cap).
- Автоторговли фьючерсами (запрещена политикой).
- 48h soak без pack на диске (`approx_48h_claim_ok`).

Подробнее: [`docs/LIMITS.md`](docs/LIMITS.md).

## Документация

- [`docs/START_HERE.md`](docs/START_HERE.md) — быстрый старт
- [`docs/CONSOLE.md`](docs/CONSOLE.md) / [`docs/DASHBOARD.md`](docs/DASHBOARD.md) — панель
- [`docs/TELEGRAM.md`](docs/TELEGRAM.md) · [`docs/PWA.md`](docs/PWA.md)
- [`docs/OPS.md`](docs/OPS.md) · [`docs/CONFIG.md`](docs/CONFIG.md)
- [`docs/LIMITS.md`](docs/LIMITS.md) · [`docs/DISCLAIMER.md`](docs/DISCLAIMER.md)
- [`docs/TRADE.md`](docs/TRADE.md) · [`docs/LIVE_MONEY.md`](docs/LIVE_MONEY.md)
- Индекс: [`docs/README.md`](docs/README.md)

## Лицензия

MIT — [`LICENSE`](LICENSE). Using this software means you accept [`docs/DISCLAIMER.md`](docs/DISCLAIMER.md).
