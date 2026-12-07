import json
from datetime import date, timedelta

import pytest

from pumpdump import paper as p
from pumpdump.market import SNAPSHOT_FIELDS, SNAPSHOTS
from pumpdump.model import PREDICTIONS, PREDICTION_FIELDS, ROBUST
from pumpdump.store import Datastore
from pumpdump.track import DAILY, DAILY_FIELDS, OUTCOME_FIELDS, OUTCOMES

SNAP = {"venue": "listed", "dollar_vol_20d": "5000000", "last_close": "10"}


def days(n, start=date(2026, 11, 2)):
    out, d = [], start
    while len(out) < n:
        if d.weekday() < 5:
            out.append(d.isoformat())
        d += timedelta(days=1)
    return out


def bars(ohlc, flag_in_1=""):
    out = [{"k": i + 1, "session": d, "open": o, "high": h, "low": lo, "close": c, "adj": 1.0}
           for i, (d, (o, h, lo, c)) in enumerate(zip(days(len(ohlc)), ohlc))]
    out[0]["flag_in_session_1"] = flag_in_1
    return out


RUN = [(10, 12, 10, 11.5), (11.5, 13, 11, 12.5), (12.5, 13, 11.5, 12)]  # up, up, red day (12 < 12.5, low > 0.9 x 12.5)


def test_short_after_first_red_day_stop_and_time_exit():
    flat = [(11, 11.5, 10.8, 11)] * 10
    path, why = p.trade_path(SNAP, bars(RUN + flat), done=True)
    assert why == ""
    assert (path["red_day"], path["entry"], path["stop"]) == (3, 11, 13)  # stop = highest high through the red day
    assert (path["exit_reason"], path["exit"], path["days_held"]) == ("time", 11, 10)

    up = [(11, 13.5, 11, 13)]  # entry day trades through the stop
    path, _ = p.trade_path(SNAP, bars(RUN + up + flat), done=True)
    assert (path["exit_reason"], path["exit"]) == ("stop", 13)

    gap = [(11, 11.5, 10.8, 11), (14, 14, 13.8, 14)]  # day 2 opens above the stop: filled at the open
    path, _ = p.trade_path(SNAP, bars(RUN + gap + flat), done=True)
    assert (path["exit_reason"], path["exit"]) == ("stop (gap)", 14)

    both = [(11, 13.5, 7, 8)]  # stop and target the same day: the stop counts
    assert p.trade_path(SNAP, bars(RUN + both + flat), done=True)[0]["exit_reason"] == "stop"

    down = [(11, 11, 7.5, 8)]
    path, _ = p.trade_path(SNAP, bars(RUN + down + flat), done=True)
    assert (path["exit_reason"], path["exit"]) == ("target", pytest.approx(7.7))


def test_skips_and_waits():
    ssr = [(10, 12, 10, 11.5), (11.5, 11.5, 10, 10.2)]  # red day falls 13% below the close before it
    calm = [(10, 10.2, 9.9, 10)]
    path, _ = p.trade_path(SNAP, bars(ssr + calm * 12), True)  # SSR on the next day: enter one session later
    assert (path["red_day"], path["entry_date"], path["stop"]) == (2, days(4)[3], 12)
    falling = [(10, 10, 9.0, 9.0), (9, 9, 8.0, 8.0), (8, 8, 7.0, 7.0)]  # 10%+ falls day after day
    assert p.trade_path(SNAP, bars(ssr + falling + calm * 3), True) == (None, "SSR in force")
    assert p.trade_path({**SNAP, "venue": "otc"}, bars(RUN), True)[1] == "not listed"
    assert p.trade_path({**SNAP, "dollar_vol_20d": "10"}, bars(RUN), True)[1] == "20-day dollar volume under $1M"
    assert p.trade_path(SNAP, bars(RUN), False) == (None, "waiting for entry")
    green = [(10 + i, 11 + i, 10 + i, 10.5 + i) for i in range(6)]
    assert p.trade_path(SNAP, bars(green), True) == (None, "no red day")
    assert p.trade_path(SNAP, bars(green[:5], flag_in_1="1"), False) == (None, "waiting for a red day")  # sessions 0-5
    far = [(10, 20, 10, 15), (15, 15, 14, 14.5), (14, 14, 14, 14)]
    assert p.trade_path(SNAP, bars(far), True) == (None, "stop more than 30% above entry")
    path, _ = p.trade_path(SNAP, bars(RUN + [(11, 11.5, 10.8, 11)] * 3), done=False)
    assert "exit" not in path  # still open


def trade(i, entry_date, stop=11.0, exit_date=None, exit_=10.0, ticker=None):
    t = p.Trade(f"S{i}", ticker or f"T{i}", "flagged", False, "", 1, entry_date, 10.0, stop, 1e9)
    if exit_date:
        t.exit_date, t.exit = exit_date, exit_
    return t


def test_account_sizing_and_limits():
    d = days(12)
    ts = [trade(i, d[0]) for i in range(6)]  # six on one day: the sixth is refused
    acc = p.simulate(ts)
    assert [t.taken for t in ts] == ["1"] * 5 + ["0"] and ts[5].skip_reason == "5 shorts already open"
    assert ts[0].notional == pytest.approx(5000)  # 0.5% risk / 10% stop = 5% of equity, the position cap
    assert acc["open"] == 5

    same = [trade(1, d[0], ticker="X"), trade(2, d[1], ticker="X")]
    p.simulate(same)
    assert same[1].skip_reason == "already short this stock"

    wide = [trade(i, d[0], stop=13.0) for i in range(3)]  # 0.5% / 30% = 1.67% each
    p.simulate(wide)
    assert wide[0].notional == pytest.approx(100_000 * 0.005 / 0.3)

    # losses big enough to trip the circuit breaker before the last entry
    losers = [trade(i, d[i], exit_date=d[i], exit_=30.0) for i in range(6)] + [trade(9, d[10])]
    acc = p.simulate(losers)
    assert losers[-1].skip_reason == "circuit breaker (10% below peak)" and acc["max_dd"] > 0.10


def test_build_marks_shadow_until_the_gate(tmp_path):
    ds = Datastore(tmp_path)
    snap = dict.fromkeys(SNAPSHOT_FIELDS, "")
    snap.update(snapshot_id="A-1", role="candidate", episode_id="A-1", ticker="A", as_of_utc="2026-11-01T12:00:00Z",
                venue="listed", dollar_vol_20d="5e6", last_close="10")
    ds.append_csv(SNAPSHOTS, SNAPSHOT_FIELDS, [snap, {**snap, "snapshot_id": "A-1/B", "role": "control",
                                                      "ticker": "B"}])
    pred = dict.fromkeys(PREDICTION_FIELDS, "")
    pred.update(snapshot_id="A-1", target="crash", score="0.5", flagged="1")
    ds.append_csv(PREDICTIONS, PREDICTION_FIELDS, [pred])
    rows = []
    for sid in ("A-1", "A-1/B"):
        for b in bars(RUN + [(11, 11.5, 10.8, 11)] * 10):
            rows.append({**dict.fromkeys(DAILY_FIELDS, ""), "snapshot_id": sid, "k": b["k"], "session": b["session"],
                         "open": b["open"], "high": b["high"], "low": b["low"], "close": b["close"], "adj_factor": 1})
    ds.append_csv(DAILY, DAILY_FIELDS, rows)
    ds.append_csv(OUTCOMES, OUTCOME_FIELDS, [{**dict.fromkeys(OUTCOME_FIELDS, ""), "snapshot_id": s, "status": "done"}
                                             for s in ("A-1", "A-1/B")])
    ds.write_text(ROBUST, json.dumps({"crash": False}))
    s = p.build(ds, 1_800_000_000)
    assert s == {"trades": 2, "closed": 2, "gate": "", "flagged_closed": 1}
    tr = {r["snapshot_id"]: r for r in ds.read_csv(p.TRADES)}
    assert tr["A-1"]["phase"] == "shadow" and tr["A-1"]["taken"] == "1" and tr["A-1/B"]["group"] == "controls"
    assert float(tr["A-1"]["net_ret_base"]) == pytest.approx(-0.02 - 0.5 * 13 / 365)
    assert "shadow" in ds.path(p.README).read_text()

    ds.write_text(ROBUST, json.dumps({"crash": True}))
    s = p.build(ds, 1_800_000_000)  # 2027-01-15: the gate passes now; earlier entries stay shadow
    assert s["gate"] == "2027-01-15"
    assert {r["phase"] for r in ds.read_csv(p.TRADES)} == {"shadow"}
