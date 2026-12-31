# Funded Startups Hiring Leads API (Python, JavaScript & cURL)

Run the hosted [Funded Startups Hiring Actor on Apify](https://apify.com/adrisin/funded-hiring-leads?utm_source=github&utm_medium=satellite_repo&utm_campaign=funded_hiring_leads) to discover companies that recently filed SEC Form D / D/A funding rounds and are actively hiring on public Greenhouse, Lever or Ashby boards — with a 0–100 `signalScore`, `whyNow` summary and persistent `onlyNew` delta tracking.

## Pricing & $5 monthly free credit

- **Pay-Per-Event:** `$0.00005` one-time start + **`$0.015` per delivered lead** (`$15.00` per 1,000 leads).
- **3-lead test:** `$0.04505` · **25-lead batch:** `$0.37505`.
- Apify's Free plan provides **$5/month in prepaid usage** with no credit card required (unused credit expires each cycle). Only delivered leads are billed; run duration varies with SEC rate limits (≤5 req/s).

## Illustrative sample format

See [`data/sample-output.json`](data/sample-output.json) and [`data/sample-output.csv`](data/sample-output.csv) (synthetic schema example — not a live commercial lead list).

## Run without code

Follow [`docs/no-code-guide.md`](docs/no-code-guide.md) to run from the Apify web UI and export CSV/Excel or schedule daily `onlyNew: true` deltas.

## Quick start for developers

```bash
export APIFY_TOKEN="apify_api_..."
python3 examples/python/run_actor.py
node examples/javascript/run-actor.mjs
bash examples/curl/run-actor.sh
```
