# Advanced CLI / scripts

Команды вне главного README. Не финансовые советы. Futures auto never.

## Verify profiles

```powershell
.\scripts\verify.ps1 -Profile List
.\scripts\verify.ps1 -Profile Lab
.\scripts\verify.ps1 -Profile Quick
.\scripts\verify.ps1 -Profile Full
.\scripts\verify.ps1 -Profile PreSoak
.\scripts\verify.ps1 -Profile Soak48h
```

`Quick` / `Full` / `Lab` ≠ 48h soak. Soak claims only with on-disk packs (`approx_48h_claim_ok`).

## Ops / readiness

```powershell
.\scripts\ops_board.ps1
.\scripts\go_ready.ps1
.\scripts\go_live_money.ps1   # checklist only — does not invent keys
```

See [`OPS.md`](OPS.md), [`OPS_READY.md`](OPS_READY.md), [`LIVE_MONEY.md`](LIVE_MONEY.md).

## Native / Docker

```powershell
.\scripts\build_native.ps1
.\verify_native.ps1
docker compose up --build
```

Compose = python-lab (`RADAR_NATIVE_PREFER=0`) — not the same as `ci-native.yml`. Details: [`OPS.md`](OPS.md).

## Radar process

```powershell
.\scripts\run_radar.ps1              # stable
.\scripts\run_radar.ps1 -Reload      # dev only
.\scripts\install_autostart.ps1
.\scripts\uninstall_autostart.ps1
```

## Evidence / metrics

```powershell
python scripts/package_radar_evidence.py
python scripts/radar_gate.py
# Grafana / Prometheus scrape — docs/grafana/README.md
```

## Agent skills / MCP companion

[`AGENT_SKILLS.md`](AGENT_SKILLS.md) · sibling [`dup-agent-skills`](https://github.com/Gruver87/dup-agent-skills) · `.\scripts\link_agent_skills.ps1`.

## Telegram / PWA

[`TELEGRAM.md`](TELEGRAM.md) · [`PWA.md`](PWA.md).
