# Границы

Не PASS. Не soak без pack на диске. Не финансовый совет — [`DISCLAIMER.md`](DISCLAIMER.md).

## Продукт

- Scores / labels (`buy-watch`, `fade-watch`, …) — **эвристики**, не гарантия прибыли и не сигнал.
- MTF — **sampled top-N / ensure_cap**, не весь order book всех бирж.
- Whales — notional size proxy; **не** labeled smart money.
- Futures на доске — **watch-only**. Futures **auto never** (policy).
- Auto-trade spot (opt-in) default **OFF**; fail-closed на `ok=false` / degraded / native-prefer+python backend; kill-switch; stop-only если открыты bags.

## CI / Docker

- `ci.yml` — python-lab (`RADAR_NATIVE_*=0`), full pytest.
- `ci-native.yml` — maturin + score parity (`RADAR_NATIVE_*=1`).
- Docker compose image = python-lab (без wheel) — **не** то же, что ci-native.
- CI green ≠ 48h soak. Soak только с evidence pack (`approx_48h_claim_ok=true`, `hard_fails=0`).

## Ops

- `elapsed_ok` в smoke — evidence, не hard fail gate.
- Открытый `:8787` в интернет без reverse-proxy + API key — operator negligence.
- Live scan wall-clock зависит от RTT площадок (KuCoin `allTickers` часто доминирует ingest).
- Self-recovery **не** включает trade автоматически — [`RECOVERY.md`](RECOVERY.md).

## Граница с L1

Standalone spot cockpit. **Не** pin `dup-protocol` / mainnet trading stack.
