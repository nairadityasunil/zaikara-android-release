#!/usr/bin/env bash
# Compute the Android versionCode for a release.
#   usage: version-code.sh <run_number> [offset]
# versionCode must only ever increase and never be reused, so it is the CI run number plus a fixed
# offset (default 1000, leaving room for builds uploaded by hand before automation started).
# Play accepts values up to 2,100,000,000.
set -euo pipefail

run="${1:-}"
offset="${2:-1000}"

if ! [[ "$run" =~ ^[0-9]+$ ]] || ! [[ "$offset" =~ ^[0-9]+$ ]]; then
  echo "usage: version-code.sh <run_number> [offset]  (both must be non-negative integers)" >&2
  exit 2
fi

code=$((run + offset))
if (( code > 2100000000 )); then
  echo "versionCode $code exceeds the Play limit" >&2
  exit 1
fi
echo "$code"
