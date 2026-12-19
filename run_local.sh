#!/bin/sh
set -eu
cd "$(dirname "$0")"
temp=$(mktemp -d)
trap 'rm -f "$temp/metrics.duckdb" "$temp/profiles.yml" "$temp/.user.yml"; rmdir "$temp"' EXIT
sed "s|':memory:'|'$temp/metrics.duckdb'|" dbt/profiles.example.yml > "$temp/profiles.yml"
(cd dbt && DBT_SEND_ANONYMOUS_USAGE_STATS=false ../.venv/bin/dbt build --target local --profiles-dir "$temp")
(cd dbt && ../.venv/bin/python ../scripts/forecast.py "$temp/metrics.duckdb")
