#!/usr/bin/env python3
"""Run adrisin~funded-hiring-leads synchronously and export JSON + CSV."""

import csv
import json
import os
import pathlib
import sys
import urllib.error
import urllib.request

ACTOR_ID = "adrisin~funded-hiring-leads"
ROOT = pathlib.Path(__file__).resolve().parents[2]


def serialize_cell(v):
    if v is None:
        return ""
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, list):
        if any(isinstance(x, (dict, list)) for x in v):
            return json.dumps(v, separators=(",", ":"), ensure_ascii=False)
        return "; ".join(map(str, v))
    if isinstance(v, dict):
        return json.dumps(v, separators=(",", ":"), ensure_ascii=False)
    return v


def main() -> int:
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        print("Error: set APIFY_TOKEN in your environment.", file=sys.stderr)
        return 1

    api_base = os.environ.get("APIFY_API_BASE", "https://api.apify.com").rstrip("/")
    out_dir = pathlib.Path(os.environ.get("OUTPUT_DIR", str(ROOT)))
    out_dir.mkdir(parents=True, exist_ok=True)

    payload = (ROOT / "data" / "sample-input.json").read_bytes()
    url = f"{api_base}/v2/acts/{ACTOR_ID}/run-sync-get-dataset-items?maxTotalChargeUsd=0.50"
    req = urllib.request.Request(
        url,
        data=payload,
        method="POST",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
    )

    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            if resp.status < 200 or resp.status >= 300:
                print(f"HTTP error {resp.status}", file=sys.stderr)
                return 1
            items = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        print(f"HTTP {exc.code}: {body}", file=sys.stderr)
        return 1
    except Exception as exc:
        print(f"Request failed: {exc}", file=sys.stderr)
        return 1

    if not isinstance(items, list):
        print("Error: expected JSON array from Apify dataset items endpoint.", file=sys.stderr)
        return 1

    json_path = out_dir / "results-python.json"
    json_path.write_text(json.dumps(items, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    csv_path = out_dir / "results-python.csv"
    if items:
        fieldnames = list(items[0].keys())
        with csv_path.open("w", newline="", encoding="utf-8") as fh:
            writer = csv.DictWriter(fh, fieldnames=fieldnames, extrasaction="ignore")
            writer.writeheader()
            for row in items:
                writer.writerow({k: serialize_cell(row.get(k)) for k in fieldnames})
    else:
        csv_path.write_text("", encoding="utf-8")

    print(f"Saved {len(items)} items to {json_path} and {csv_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
