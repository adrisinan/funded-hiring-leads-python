#!/usr/bin/env bash
set -euo pipefail

: "${APIFY_TOKEN:?Set APIFY_TOKEN in your environment}"

ACTOR_ID="adrisin~funded-hiring-leads"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "${SCRIPT_DIR}/../.." && pwd)"
API_BASE="${APIFY_API_BASE:-https://api.apify.com}"
API_BASE="${API_BASE%/}"
OUT_DIR="${OUTPUT_DIR:-${ROOT_DIR}}"

mkdir -p "${OUT_DIR}"

curl -fsS -X POST \
  "${API_BASE}/v2/acts/${ACTOR_ID}/run-sync-get-dataset-items?maxTotalChargeUsd=0.50" \
  -H "Authorization: Bearer ${APIFY_TOKEN}" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json" \
  --data-binary "@${ROOT_DIR}/data/sample-input.json" \
  -o "${OUT_DIR}/results-curl.json"

echo "Saved response to ${OUT_DIR}/results-curl.json"
