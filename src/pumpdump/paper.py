"""Paper trading (`paper-v1`, docs/paper-trading.md): simulated shorts of candidates the crash model flagged.

No broker and no real money: every trade is worked out from Stage 3's daily bars (track/daily.csv, flag-time prices)
for candidates in the prospective log (model/predictions.csv), so each trade's signal was logged before its outcome
existed. The same rule runs on candidates the model didn't flag and on the flagged candidates' matched controls, the
two comparison groups. Outputs are rebuilt every run from those append-only inputs: paper/trades.csv and
paper/README.md. Trades enter as "paper" only once the crash model has passed its five robustness checks (the date is
kept in paper/state.json); before that they are "shadow" trades, shown but not judged.
"""

from __future__ import annotations

import json
import math
import statistics
from collections import defaultdict
from dataclasses import dataclass
from datetime import date

from .features import iso
from .market import SNAPSHOTS
from .model import HOLDOUT_MD, PREDICTIONS, ROBUST
from .store import Datastore
from .track import DAILY, OUTCOMES

PAPER_VERSION = "paper-v2"
TRADES = "paper/trades.csv"
README = "paper/README.md"
STATE = "paper/state.json"

RED_DAY_LAST = 5  # the red day falls in sessions 0-5 after the flag
MAX_STOP = 0.30  # skip if the stop is more than 30% above entry
TARGET = 0.30  # profit target 30% below entry
HOLD = 10  # cover at the close of the 10th session after entry (the entry session counts as the first)
SSR_DROP = 0.10
SSR_WAIT = 3  # paper-v2: wait at most this many sessions after the red day for SSR to lift
MIN_PRICE, MIN_DOLLAR_VOL = 1.0, 1_000_000
START_EQUITY, RISK, POS_CAP, ADV_CAP = 100_000.0, 0.005, 0.05, 0.01
MAX_OPEN, MAX_GROSS, BREAKER = 5, 0.25, 0.10
CASES = {"base": (0.02, 0.50), "stress": (0.03, 2.00), "heavy": (0.05, 2.00)}  # (round-trip slippage, borrow a year)
MIN_TRADES = 30
GROUPS = ("flagged", "unflagged", "controls")

TRADE_FIELDS = ["snapshot_id", "ticker", "group", "phase", "holdout", "flag_utc", "red_day", "entry_date", "entry",
                "stop", "target", "exit_date", "exit", "exit_reason", "days_held", "gross_ret",
                *[f"net_ret_{c}" for c in CASES], "taken", "skip_reason", "notional", "pnl_base", "paper_version"]


@dataclass
class Trade:
    snapshot_id: str
    ticker: str
    group: str
    holdout: bool
    flag_utc: str
    red_day: int
    entry_date: str
    entry: float
    stop: float
    adv: float
    exit_date: str = ""
    exit: float | None = None
    exit_reason: str = ""
    days_held: int = 0
    phase: str = "shadow"
    taken: str = ""
    skip_reason: str = ""
    notional: float = 0.0
    pnl_base: float | None = None

    @property
    def target(self) -> float:
        return self.entry * (1 - TARGET)

    @property
    def closed(self) -> bool:
        return self.exit is not None

    @property
    def gross(self) -> float | None:
        return None if self.exit is None else (self.entry - self.exit) / self.entry

    def net(self, case: str) -> float | None:
        if self.exit is None:
            return None
        slip, borrow = CASES[case]
        cal_days = max(1, (date.fromisoformat(self.exit_date) - date.fromisoformat(self.entry_date)).days)
        return self.gross - slip - borrow * cal_days / 365


def _f(v) -> float | None:
    try:
        x = float(v)
    except (TypeError, ValueError):
        return None
    return x if math.isfinite(x) else None


def trade_path(snap: dict, bars: list[dict], done: bool) -> tuple[dict | None, str]:
    """The paper-v1 trade for one snapshot from its daily bars (sorted by k), or (None, why not)."""
    prev = _f(snap.get("last_close"))
    if snap.get("venue") != "listed":
        return None, "not listed"
    if (_f(snap.get("dollar_vol_20d")) or 0) < MIN_DOLLAR_VOL:
        return None, "20-day dollar volume under $1M"
    if not prev:
        return None, "no flag-time close"
    if not bars:
        return (None, "no bars") if done else (None, "waiting for bars")
    last_red = RED_DAY_LAST + int(bars[0].get("flag_in_session_1") == "1")
    red = None
    for i, b in enumerate(bars):
        if int(b["k"]) > last_red:
            break
        if b["close"] < prev:
            red = i
            break
        prev = b["close"]
    if red is None:
        return (None, "no red day") if bars[-1]["k"] >= last_red or done else (None, "waiting for a red day")
    # paper-v2: SSR is in force at a session's open if the session before fell 10% below its previous close
    closes = [_f(snap.get("last_close"))] + [b["close"] for b in bars]  # closes[i] is the close before bars[i]
    ei = red + 1
    while ei - 1 < len(bars) and bars[ei - 1]["low"] <= (1 - SSR_DROP) * closes[ei - 1]:
        ei += 1
        if ei - red > SSR_WAIT:
            return None, "SSR in force"
    if ei >= len(bars):
        return (None, "tracking ended") if done else (None, "waiting for entry")
    e = bars[ei]
    entry = e["open"]
    if entry * e["adj"] < MIN_PRICE:
        return None, "price under $1"
    stop = max(b["high"] for b in bars[:ei])
    if stop <= entry:
        return None, "opened above the run's high"
    if stop > entry * (1 + MAX_STOP):
        return None, "stop more than 30% above entry"
    out = {"red_day": int(bars[red]["k"]), "entry_date": e["session"], "entry": entry, "stop": stop}
    target = entry * (1 - TARGET)
    held = bars[ei: ei + HOLD]
    for n, b in enumerate(held, 1):
        fill = reason = None
        if n > 1 and b["open"] >= stop:
            fill, reason = b["open"], "stop (gap)"
        elif n > 1 and b["open"] <= target:
            fill, reason = b["open"], "target (gap)"
        elif b["high"] >= stop:
            fill, reason = stop, "stop"
        elif b["low"] <= target:
            fill, reason = target, "target"
        elif n == HOLD:
            fill, reason = b["close"], "time"
        if fill is not None:
            return {**out, "exit_date": b["session"], "exit": fill, "exit_reason": reason, "days_held": n}, ""
    if done:
        b = held[-1]
        return {**out, "exit_date": b["session"], "exit": b["close"], "exit_reason": "tracking ended",
                "days_held": len(held)}, ""
    return {**out, "days_held": len(held)}, ""  # still open


def simulate(trades: list[Trade]) -> dict:
    """Run the paper-v1 account (sizing, caps, circuit breaker) over the flagged trades, in date order; equity moves
    when a trade closes (base-case costs)."""
    equity = peak = START_EQUITY
    max_dd, open_, curve = 0.0, [], []
    for t in sorted(trades, key=lambda t: (t.entry_date, t.flag_utc)):
        for o in [o for o in open_ if o.closed and o.exit_date < t.entry_date]:
            equity += o.pnl_base
            peak = max(peak, equity)
            max_dd = max(max_dd, 1 - equity / peak)
            curve.append((o.exit_date, equity))
            open_.remove(o)
        stop_frac = (t.stop - t.entry) / t.entry
        t.notional = min(RISK * equity / stop_frac, POS_CAP * equity, ADV_CAP * t.adv)
        gross = sum(o.notional for o in open_)
        why = ("circuit breaker (10% below peak)" if equity < (1 - BREAKER) * peak else
               "5 shorts already open" if len(open_) >= MAX_OPEN else
               "already short this stock" if any(o.ticker == t.ticker for o in open_) else
               "would exceed 25% of equity short" if gross + t.notional > MAX_GROSS * equity else "")
        if why:
            t.taken, t.skip_reason, t.notional = "0", why, 0.0
            continue
        t.taken = "1"
        t.pnl_base = t.notional * t.net("base") if t.closed else None
        open_.append(t)
    for o in sorted([o for o in open_ if o.closed], key=lambda o: o.exit_date):
        equity += o.pnl_base
        peak = max(peak, equity)
        max_dd = max(max_dd, 1 - equity / peak)
        curve.append((o.exit_date, equity))
    return {"equity": equity, "max_dd": max_dd, "open": sum(1 for o in open_ if not o.closed), "curve": curve}


def stats(rets: list[float]) -> dict:
    n = len(rets)
    wins, losses = sum(r for r in rets if r > 0), -sum(r for r in rets if r < 0)
    return {"n": n, "mean": statistics.fmean(rets) if n else None, "hit": sum(r > 0 for r in rets) / n if n else None,
            "pf": wins / losses if losses else (math.inf if wins else None),
            "sharpe": statistics.fmean(rets) / statistics.stdev(rets) if n > 2 and statistics.stdev(rets) else None}


def deflated_sharpe(rets: list[float], trial_srs: list[float]) -> float | None:
    """Probability that the per-trade Sharpe ratio beats the best of the cost cases tried by luck (Bailey & Lopez de
    Prado), with the number of trials = the cost cases."""
    n = len(rets)
    if n < 3 or len(trial_srs) < 2 or not statistics.stdev(rets):
        return None
    nd, g = statistics.NormalDist(), 0.5772156649
    sr = statistics.fmean(rets) / statistics.stdev(rets)
    k, v = len(trial_srs), statistics.pvariance(trial_srs)
    sr0 = math.sqrt(v) * ((1 - g) * nd.inv_cdf(1 - 1 / k) + g * nd.inv_cdf(1 - 1 / (k * math.e)))
    m, s = statistics.fmean(rets), statistics.pstdev(rets)
    skew = sum((r - m) ** 3 for r in rets) / n / s ** 3
    kurt = sum((r - m) ** 4 for r in rets) / n / s ** 4
    denom = 1 - skew * sr + (kurt - 1) / 4 * sr ** 2
    return nd.cdf((sr - sr0) * math.sqrt(n - 1) / math.sqrt(denom)) if denom > 0 else None


def build(ds: Datastore, now: float) -> dict:
    snaps = {s["snapshot_id"]: s for s in ds.read_csv(SNAPSHOTS)}
    bars: dict[str, list[dict]] = defaultdict(list)
    for r in ds.read_csv(DAILY):
        o, h, lo, c, adj = (_f(r.get(k)) for k in ("open", "high", "low", "close", "adj_factor"))
        if None in (o, h, lo, c):
            continue
        bars[r["snapshot_id"]].append({"k": int(r["k"]), "session": r["session"], "open": o, "high": h, "low": lo,
                                       "close": c, "adj": adj or 1.0})
    flag_in_1 = {r["snapshot_id"]: r.get("flag_in_session_1", "") for r in ds.read_csv(OUTCOMES)}
    done = {r["snapshot_id"]: r.get("status") not in ("active", "", None) for r in ds.read_csv(OUTCOMES)}
    for sid, bs in bars.items():
        bs.sort(key=lambda b: b["k"])
        if bs:
            bs[0]["flag_in_session_1"] = flag_in_1.get(sid, "")

    # each candidate's first crash score in the prospective log
    groups: dict[str, str] = {}
    for p in ds.read_csv(PREDICTIONS):
        if p["target"] != "crash" or p["snapshot_id"] in groups or p.get("score", "") == "":
            continue
        groups[p["snapshot_id"]] = "flagged" if p.get("flagged") == "1" else "unflagged"
    flagged = {sid for sid, g in groups.items() if g == "flagged"}
    for sid, s in snaps.items():
        if s.get("role") == "control" and s["episode_id"] in flagged:
            groups[sid] = "controls"

    state = json.loads(ds.path(STATE).read_text()) if ds.path(STATE).exists() else {}
    robust = json.loads(ds.path(ROBUST).read_text()) if ds.path(ROBUST).exists() else {}
    if robust.get("crash") and not state.get("gate_passed_on"):
        state["gate_passed_on"] = iso(now)[:10]
    ds.write_text(STATE, json.dumps(state, indent=1) + "\n")
    gate = state.get("gate_passed_on")
    holdout_open = ds.path(HOLDOUT_MD).exists()

    trades, skipped = [], defaultdict(lambda: defaultdict(int))
    for sid, g in groups.items():
        s = snaps.get(sid)
        if not s:
            continue
        hold = s.get("as_of_utc", "") >= "2027-01-04"
        if hold and not holdout_open:
            continue  # hold-out trades stay unread until the model's hold-out evaluation exists
        path, why = trade_path(s, bars.get(sid, []), done.get(sid, False))
        if path is None:
            skipped[g][why] += 1
            continue
        t = Trade(sid, s["ticker"], g, hold, s.get("as_of_utc", ""), path["red_day"], path["entry_date"],
                  path["entry"], path["stop"], _f(s.get("dollar_vol_20d")) or 0.0)
        for k in ("exit_date", "exit", "exit_reason", "days_held"):
            if k in path:
                setattr(t, k, path[k])
        t.phase = "paper" if gate and t.entry_date >= gate else "shadow"
        trades.append(t)

    accounts = {}
    for phase in ("shadow", "paper"):
        accounts[phase] = simulate([t for t in trades if t.group == "flagged" and not t.holdout and t.phase == phase])
    rows = [{"snapshot_id": t.snapshot_id, "ticker": t.ticker, "group": t.group, "phase": t.phase,
             "holdout": int(t.holdout), "flag_utc": t.flag_utc, "red_day": t.red_day, "entry_date": t.entry_date,
             "entry": f"{t.entry:.6g}", "stop": f"{t.stop:.6g}", "target": f"{t.target:.6g}", "exit_date": t.exit_date,
             "exit": "" if t.exit is None else f"{t.exit:.6g}", "exit_reason": t.exit_reason or "open",
             "days_held": t.days_held, "gross_ret": _r(t.gross), **{f"net_ret_{c}": _r(t.net(c)) for c in CASES},
             "taken": t.taken, "skip_reason": t.skip_reason, "notional": f"{t.notional:.2f}" if t.notional else "",
             "pnl_base": "" if t.pnl_base is None else f"{t.pnl_base:.2f}", "paper_version": PAPER_VERSION}
            for t in sorted(trades, key=lambda t: (t.entry_date, t.snapshot_id))]
    ds.write_csv(TRADES, TRADE_FIELDS, rows)
    ds.write_text(README, render(trades, accounts, skipped, gate, robust, now))
    closed = [t for t in trades if t.closed]
    return {"trades": len(trades), "closed": len(closed), "gate": gate or "",
            "flagged_closed": sum(1 for t in closed if t.group == "flagged")}


def _r(v) -> str:
    return "" if v is None else f"{v:.6g}"


def _pct(v) -> str:
    return "-" if v is None else f"{v:+.1%}" if abs(v) < 10 else f"{v:+.0%}"


def _share(v) -> str:
    return "-" if v is None else f"{v:.0%}"


def _num(v) -> str:
    return "-" if v is None else "inf" if v == math.inf else f"{v:.2f}"


def verdict(trades: list[Trade]) -> str:
    def rets(g, case):
        return [t.net(case) for t in trades if t.group == g and t.phase == "paper" and not t.holdout and t.closed
                and (g != "flagged" or t.taken == "1")]
    f = rets("flagged", "stress")
    if len(f) < MIN_TRADES:
        return f"not enough data yet: {len(f)} closed paper trades (needs {MIN_TRADES})"
    m = statistics.fmean(f)
    others = {g: rets(g, "stress") for g in ("unflagged", "controls")}
    beats = all(o and m > statistics.fmean(o) for o in others.values())
    return ("**profitable** under the stress costs and better than both comparison groups" if m > 0 and beats else
            "**not profitable**" + ("" if m > 0 else ": negative expectancy under the stress costs") +
            ("" if beats else "; doesn't beat both comparison groups"))


def render(trades: list[Trade], accounts: dict, skipped: dict, gate: str | None, robust: dict, now: float) -> str:
    gate_line = (f"Paper trading started on {gate}, when the crash model first passed its five robustness checks."
                 if gate else
                 "**The crash model hasn't passed its five robustness checks yet**, so every trade below is a *shadow* "
                 "trade: worked out by the same rule, shown so the machinery can be checked, but not part of the "
                 "verdict.")
    lines = ["# Paper trading", "",
             f"Updated {iso(now)}. Rule `{PAPER_VERSION}` (docs/paper-trading.md on the code branch), written down before "
             "any model was trained. Simulated shorts only: no broker, no money. Each trade: short at the open after the "
             "first red day (later if the short-sale restriction is in force) within 5 sessions of a crash-model flag, stop at the run's high (at most 30% above entry), "
             "target 30% below, cover after 10 sessions; risk 0.5% of equity per trade.", "", gate_line, "",
             f"Verdict: {verdict(trades)}.", ""]
    for phase in ("paper", "shadow"):
        ph = [t for t in trades if t.phase == phase and not t.holdout]
        if not ph:
            continue
        lines += [f"## {phase.capitalize()} trades", "",
                  "Per trade, net of costs; the flagged row counts only trades the account took. Base: 2% slippage, "
                  "50% a year borrow; stress: 3% and 200%; heavy: 5% and 200%.", "",
                  "| Group | Closed | Open | Costs | Mean net | Hit rate | Profit factor | Sharpe per trade | Deflated |",
                  "|---|---|---|---|---|---|---|---|---|"]
        for g in GROUPS:
            gt = [t for t in ph if t.group == g and (g != "flagged" or t.taken == "1")]
            closed = [t for t in gt if t.closed]
            srs = [s for s in (stats([t.net(c) for t in closed])["sharpe"] for c in CASES) if s is not None]
            for c in CASES:
                st = stats([t.net(c) for t in closed])
                dsr = deflated_sharpe([t.net(c) for t in closed], srs)
                lines.append(f"| {g if c == 'base' else ''} | {st['n'] if c == 'base' else ''} | "
                             f"{(len(gt) - len(closed)) if c == 'base' else ''} | {c} | {_pct(st['mean'])} | "
                             f"{_share(st['hit'])} | {_num(st['pf'])} | "
                             f"{_num(st['sharpe'])} | {_share(dsr)} |")
        acc = accounts[phase]
        skipped_n = sum(1 for t in ph if t.group == "flagged" and t.taken == "0")
        lines += ["", f"Account (flagged, base costs, from ${START_EQUITY:,.0f}): equity ${acc['equity']:,.0f} "
                  f"({acc['equity'] / START_EQUITY - 1:+.1%}), worst drawdown {acc['max_dd']:.1%}, {acc['open']} "
                  f"open, {skipped_n} skipped by the account's limits.", ""]
        recent = sorted([t for t in ph if t.group == "flagged"], key=lambda t: t.entry_date)[-15:]
        if recent:
            lines += ["| Entry | Ticker | Entry price | Stop | Exit | Reason | Net (base) | Taken |",
                      "|---|---|---|---|---|---|---|---|"]
            lines += [f"| {t.entry_date} | {t.ticker} | {t.entry:.4g} | {t.stop:.4g} | "
                      f"{'' if t.exit is None else format(t.exit, '.4g')} | {t.exit_reason or 'open'} | {_pct(t.net('base'))} "
                      f"| {'yes' if t.taken == '1' else t.skip_reason} |" for t in reversed(recent)]
            lines.append("")
    lines += ["## No trade", "", "Scored candidates (and controls) for which the rule gave no trade, and why.", "",
              "| Group | Reason | Count |", "|---|---|---|"]
    lines += [f"| {g} | {why} | {n} |" for g in GROUPS for why, n in sorted(skipped[g].items(), key=lambda x: -x[1])]
    hold = [t for t in trades if t.holdout]
    if hold:
        lines += ["", "## Hold-out (flags from 2027-01-04)", ""]
        for g in GROUPS:
            st = stats([t.net("stress") for t in hold if t.group == g and t.closed])
            lines.append(f"- {g}: {st['n']} closed, mean net (stress) {_pct(st['mean'])}")
    return "\n".join(lines) + "\n"
