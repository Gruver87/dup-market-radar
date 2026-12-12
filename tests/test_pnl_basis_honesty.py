"""P0 honesty: exchange-fill PnL vs estimated_mark; entry VWAP; daily loss brake."""

from __future__ import annotations

import time

from radar.trade.auto_engine import (
    AutoTradeEngine,
    _ENTRY_FILL,
    _PNL_ESTIMATED,
    _PNL_EXCHANGE_FILL,
)
from radar.trade.kucoin_manual import KuCoinManualTrader


def test_fill_entry_vwap():
    # 10 USDT micros / 1e8 base → price_i = 1e9? 
    # price = funds * 1e10 / qty; funds=10_000_000 (10 USDT), qty=1_000_000 (0.01 @ 1e8)
    # = 10e6 * 1e10 / 1e6 = 1e11
    assert AutoTradeEngine._fill_entry_price_i(10_000_000, 1_000_000) == 100_000_000_000
    assert AutoTradeEngine._fill_entry_price_i(0, 1) == 0


def test_attach_sell_pnl_exchange_fill_no_double_fee():
    eng = AutoTradeEngine(KuCoinManualTrader(), lambda: {})
    cfg = {"fee_bps_per_side": 10}
    ev: dict = {}
    result = {
        "ok": True,
        "deal_funds_micros": 10_500_000,
        "size_basis": "kucoin_fill",
    }
    eng._attach_sell_pnl(
        ev,
        cost_m=10_000_000,
        proceeds_m=10_500_000,
        result=result,
        cfg=cfg,
        dry=False,
    )
    assert ev["pnl_basis"] == _PNL_EXCHANGE_FILL
    assert ev["realized_pnl_usdt_micros"] == 500_000
    assert ev["fee_usdt_micros"] == 0
    assert ev.get("fee_modeled") is False
    assert "unrealized_estimate_pnl_usdt_micros" not in ev


def test_attach_sell_pnl_estimated_mark_no_realized():
    eng = AutoTradeEngine(KuCoinManualTrader(), lambda: {})
    cfg = {"fee_bps_per_side": 10}
    ev: dict = {}
    result = {
        "ok": True,
        "quote_usdt_micros": 10_500_000,
        "size_basis": "estimated_mark",
    }
    eng._attach_sell_pnl(
        ev,
        cost_m=10_000_000,
        proceeds_m=10_500_000,
        result=result,
        cfg=cfg,
        dry=False,
    )
    assert ev["pnl_basis"] == _PNL_ESTIMATED
    assert "realized_pnl_usdt_micros" not in ev
    assert isinstance(ev.get("unrealized_estimate_pnl_usdt_micros"), int)
    # modeled fee reduces estimate vs raw 500k
    assert ev["unrealized_estimate_pnl_usdt_micros"] < 500_000
    assert ev.get("fee_modeled") is True


def test_risk_brake_on_daily_realized_loss(tmp_path, monkeypatch):
    import radar.trade.auto_engine as ae

    monkeypatch.setattr(ae, "POS_PATH", tmp_path / "auto_positions.json")
    monkeypatch.setattr(ae, "STATE_PATH", tmp_path / "auto_trade_state.json")
    monkeypatch.setattr(ae, "LOG_PATH", tmp_path / "auto_trade_log.jsonl")
    monkeypatch.setattr(ae, "DECISION_LOG_PATH", tmp_path / "decision_log.jsonl")

    eng = AutoTradeEngine(KuCoinManualTrader(), lambda: {})
    eng._persist_ok = True
    cfg = {
        "max_daily_realized_loss_usdt_micros": 1_000_000,  # 1 USDT
        "risk_brake_pause_sec": 3600,
        "loss_streak_pause_buys": 0,
    }
    sell_ev = {
        "pnl_basis": _PNL_EXCHANGE_FILL,
        "realized_pnl_usdt_micros": -1_500_000,
    }
    with eng._lock:
        eng._note_sell_pnl_locked(-1_500_000, cfg, sell_ev=sell_ev)
    paused, msg = eng._buys_paused()
    assert paused is True
    assert "risk_brake" in msg
    st = eng.status()
    assert st["risk_brake"].get("reason") == "max_daily_realized_loss"
    assert int(st["pause_buys_until"]) > int(time.time())


def test_entry_basis_constant():
    assert _ENTRY_FILL == "fill_vwap"
