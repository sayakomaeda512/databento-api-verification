#!/usr/bin/env bash
set -euo pipefail

if [[ -z "${DATABENTO_API_KEY:-}" ]]; then
  echo " Error: DATABENTO_API_KEY is not set."
  echo " Please run: export DATABENTO_API_KEY=\"your_api_key\""
  exit 1
fi

export DB_DATASET="XNAS.ITCH"
export DB_SYMBOL="AAPL"
export DB_SCHEMA="ohlcv-1d"
export DB_START_DATE="2024-01-02"
export DB_END_DATE="2024-01-05"

python3 fetch_data.py


