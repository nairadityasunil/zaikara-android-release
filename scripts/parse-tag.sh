#!/usr/bin/env bash
# Validate a release tag and print its version.
#   usage: parse-tag.sh android-v1.2.3   ->  prints 1.2.3
# Accepts android-vMAJOR.MINOR.PATCH with an optional -rc.N / -beta.N suffix.
set -euo pipefail

tag="${1:-}"
if [[ -z "$tag" ]]; then
  echo "usage: parse-tag.sh <tag>" >&2
  exit 2
fi

if [[ "$tag" =~ ^android-v([0-9]+)\.([0-9]+)\.([0-9]+)(-(rc|beta)\.[0-9]+)?$ ]]; then
  echo "${tag#android-v}"
else
  echo "invalid tag '$tag' (expected android-vX.Y.Z[-rc.N|-beta.N])" >&2
  exit 1
fi
