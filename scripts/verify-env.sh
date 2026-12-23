#!/usr/bin/env bash
# Fail fast, before building, if a required secret is missing. Prints NAMES only, never values.
#   usage: verify-env.sh NAME1 NAME2 ...
set -euo pipefail

missing=()
for name in "$@"; do
  if [[ -z "${!name:-}" ]]; then
    missing+=("$name")
  fi
done

if (( ${#missing[@]} > 0 )); then
  echo "Missing required secrets/variables: ${missing[*]}" >&2
  exit 1
fi
echo "All ${#} required values are present."
