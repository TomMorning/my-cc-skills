#!/usr/bin/env python3
"""SW industry valuation-percentile screen — Phase -1 主题 sourcing for serenity-supply-chain-cn.

Ranks 申万 (SW2021) industries by current PE/PB vs their own multi-year percentile,
surfacing UNDERVALUED (out-of-favour) industries to then hunt capacity bottlenecks in.
Rationale (validated across 4 themes): cheap + hard chokepoint + not-yet-re-rated is the
only combination that yields BUY rather than HOLD. A真 chokepoint in an already-expensive
industry (semis/rare-earth) only earns HOLD; this screen flips the funnel.

Rank by PB percentile, NOT PE: PE distorts at cyclical troughs (EPS->0 inflates PE) and
peaks (high EPS deflates it). Low PB percentile = cheap vs own history = candidate ground.

Data: Tushare sw_daily (industry pe/pb + history) + index_classify, via tushare_cli.call.

CLI:
  python3 industry_screen.py                                  # L1, 31 industries, PB-pctile asc
  python3 industry_screen.py --level L2                       # all L2 sub-industries
  python3 industry_screen.py --level L2 --parent 基础化工,医药生物,交通运输
  python3 industry_screen.py --years 5 --max-pctile 30        # only PB pctile <= 30
  python3 industry_screen.py --end 20260529                   # pin the as-of date
"""
from __future__ import annotations

import argparse
import os
import sys
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tushare_cli import call  # noqa: E402


def _num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def _percentile(values, current):
    vals = sorted(v for v in (_num(v) for v in values) if v and v > 0)
    if not vals or not current or current <= 0:
        return None
    return round(100 * sum(1 for v in vals if v <= current) / len(vals))


def screen(level="L1", parents=None, years=5, end_date=None):
    """Return industry rows sorted by PB percentile ascending (cheapest-vs-own-history first)."""
    end = end_date or date.today().strftime("%Y%m%d")
    start = (date.today() - timedelta(days=365 * years + 30)).strftime("%Y%m%d")
    l1 = call("index_classify", src="SW2021", level="L1")
    l1name = {r.get("industry_code"): r["industry_name"] for r in l1}

    if level == "L1":
        inds = [(r["index_code"], r["industry_name"], r["industry_name"]) for r in l1]
    else:
        members = call("index_classify", src="SW2021", level=level)
        inds = [(r["index_code"], r["industry_name"], l1name.get(r.get("parent_code"))) for r in members]
        if parents:
            inds = [x for x in inds if x[2] in parents]

    rows = []
    for code, name, parent in inds:
        try:
            hist = call("sw_daily", ts_code=code, start_date=start, end_date=end, fields="trade_date,pe,pb")
        except Exception:
            continue
        hist = [x for x in hist if x.get("trade_date")]
        hist.sort(key=lambda x: x["trade_date"])
        if not hist:
            continue
        cur_pb, cur_pe = _num(hist[-1].get("pb")), _num(hist[-1].get("pe"))
        rows.append({
            "l1": parent, "name": name, "code": code,
            "pb": cur_pb, "pb_pctile": _percentile([x.get("pb") for x in hist], cur_pb),
            "pe": cur_pe, "pe_pctile": _percentile([x.get("pe") for x in hist], cur_pe),
        })
    rows.sort(key=lambda r: r["pb_pctile"] if r["pb_pctile"] is not None else 999)
    return rows


def main():
    parser = argparse.ArgumentParser(description="SW industry valuation-percentile screen (Phase -1).")
    parser.add_argument("--level", default="L1", choices=["L1", "L2", "L3"])
    parser.add_argument("--parent", default="", help="comma-separated L1 names to restrict L2/L3 to")
    parser.add_argument("--years", type=int, default=5)
    parser.add_argument("--max-pctile", type=int, default=100, help="only show PB percentile <= this")
    parser.add_argument("--end", default=None, help="as-of date YYYYMMDD (default: today)")
    args = parser.parse_args()
    parents = [p.strip() for p in args.parent.split(",") if p.strip()] or None

    rows = screen(level=args.level, parents=parents, years=args.years, end_date=args.end)
    print(f"{'L1':<8}{'行业':<12} PB(分位 | 提示)         PE(分位)")
    for r in rows:
        if r["pb_pctile"] is None or r["pb_pctile"] > args.max_pctile:
            continue
        pb = f"{r['pb']:.1f}" if r["pb"] else "NA"
        pbp = f"{r['pb_pctile']}%" if r["pb_pctile"] is not None else "NA"
        pe = f"{r['pe']:.0f}" if r["pe"] and r["pe"] > 0 else "亏/NA"
        pep = f"{r['pe_pctile']}%" if r["pe_pctile"] is not None else "NA"
        hint = " ⚠cyclical?PE失真" if (r["pb_pctile"] is not None and r["pb_pctile"] <= 20 and (not r["pe"] or r["pe"] <= 0 or (r["pe_pctile"] or 0) >= 70)) else ""
        l1 = r["l1"] or ""
        print(f"{l1:<8}{r['name']:<12} PB={pb}({pbp}{hint})   PE={pe}({pep})")


if __name__ == "__main__":
    main()
