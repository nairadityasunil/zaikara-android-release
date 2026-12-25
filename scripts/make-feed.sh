#!/usr/bin/env bash
# Writes latest.json, the feed the installed app reads to find a newer version.
# Usage: make-feed.sh <apk> <version> <build> <download-url> <notes>
set -euo pipefail
apk="$1"; version="$2"; build="$3"; url="$4"; notes="$5"
[ -s "$apk" ] || { echo "no APK at $apk" >&2; exit 1; }
[[ "$build" =~ ^[0-9]+$ ]] || { echo "build must be a number" >&2; exit 1; }
[[ "$url" == https://* ]] || { echo "url must be https" >&2; exit 1; }
sha="$(sha256sum "$apk" | cut -d' ' -f1)"
python3 -c 'import json,sys; v,b,u,s,n=sys.argv[1:]; print(json.dumps({"version":v,"build":int(b),"url":u,"sha256":s,"notes":n}))' \
  "$version" "$build" "$url" "$sha" "$notes"
