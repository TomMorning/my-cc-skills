#!/usr/bin/env python3
"""Thin Tushare Pro HTTP client for the serenity-supply-chain-cn skill.

Zero third-party deps (stdlib urllib). Token resolution order:
  1. TUSHARE_TOKEN env var
  2. .env file in the skill root (KEY=VALUE lines)
The token is never hardcoded here.

CLI:
  python3 tushare_cli.py <api_name> [k=v ...] [--fields a,b,c] [--limit N]
  python3 tushare_cli.py daily_basic ts_code=688981.SH start_date=20260501 --limit 5
  python3 tushare_cli.py index_member_all l2_code=801081.SI --fields ts_code,name

As a module:
  from tushare_cli import call
  rows = call("daily_basic", ts_code="688981.SH", start_date="20260501")
"""
from __future__ import annotations

import json
import os
import sys
import time
import urllib.error
import urllib.request

API_URL = "https://api.tushare.pro"
SKILL_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV_FILE = os.path.join(SKILL_ROOT, ".env")
TIMEOUT_SEC = 30
MAX_RETRY = 3
RETRY_WAIT_SEC = 8  # per-minute rate-limit backoff


def _load_token() -> str:
    token = os.environ.get("TUSHARE_TOKEN", "").strip()
    if token:
        return token
    if os.path.exists(ENV_FILE):
        with open(ENV_FILE, encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if line.startswith("#") or "=" not in line:
                    continue
                key, value = line.split("=", 1)
                if key.strip() == "TUSHARE_TOKEN":
                    return value.strip().strip('"').strip("'")
    raise RuntimeError(f"No Tushare token: set TUSHARE_TOKEN env var or add it to {ENV_FILE}")


def call(api_name: str, fields: str = "", **params) -> list[dict]:
    """Call a Tushare Pro interface; return list of row dicts. Raises on API error."""
    payload = json.dumps(
        {"api_name": api_name, "token": _load_token(), "params": params, "fields": fields}
    ).encode("utf-8")
    request = urllib.request.Request(
        API_URL, data=payload, headers={"Content-Type": "application/json"}
    )
    last_error = None
    for _ in range(MAX_RETRY):
        try:
            with urllib.request.urlopen(request, timeout=TIMEOUT_SEC) as resp:
                body = json.loads(resp.read().decode("utf-8"))
        except urllib.error.URLError as exc:
            last_error = f"network error: {exc}"
            time.sleep(RETRY_WAIT_SEC)
            continue
        if body.get("code") == 0:
            data = body.get("data") or {}
            columns = data.get("fields", [])
            return [dict(zip(columns, row)) for row in data.get("items", [])]
        msg = body.get("msg", "") or ""
        if any(token in msg for token in ("每分钟", "频繁")) or "minute" in msg.lower():
            last_error = f"rate-limited: {msg}"
            time.sleep(RETRY_WAIT_SEC)
            continue
        raise RuntimeError(f"Tushare error code={body.get('code')}: {msg}")
    raise RuntimeError(last_error or "unknown error after retries")


def _parse_args(argv: list[str]):
    if not argv:
        sys.exit(__doc__)
    api_name = argv[0]
    fields, limit, params = "", None, {}
    index = 1
    while index < len(argv):
        arg = argv[index]
        if arg == "--fields":
            fields = argv[index + 1]
            index += 2
        elif arg == "--limit":
            limit = int(argv[index + 1])
            index += 2
        elif "=" in arg:
            key, value = arg.split("=", 1)
            params[key] = value
            index += 1
        else:
            sys.exit(f"bad arg: {arg}")
    return api_name, fields, limit, params


def main() -> None:
    api_name, fields, limit, params = _parse_args(sys.argv[1:])
    try:
        rows = call(api_name, fields=fields, **params)
    except Exception as exc:  # CLI boundary: surface a clean message, no traceback
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
    if limit is not None:
        rows = rows[:limit]
    print(json.dumps(rows, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
