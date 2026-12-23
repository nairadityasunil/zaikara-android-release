#!/usr/bin/env python3
"""Promote the newest release on one Play track to another (optionally as a staged rollout).

    promote.py --package in.example.app --from-track internal --to-track production --fraction 0.05

Credentials: the Play service-account JSON is read from the PLAY_SERVICE_ACCOUNT_JSON environment
variable (never from a file in the repo, never printed).

NOT YET RUN AGAINST GOOGLE PLAY. Dry-run it with --dry-run first once the app exists in Play Console.
Requires: pip install google-api-python-client google-auth
"""
import argparse
import json
import os
import sys

TRACKS = {"internal", "alpha", "beta", "production"}  # alpha = closed testing, beta = open testing


def pick_release(releases):
    """Newest release by highest version code, ignoring halted ones."""
    usable = [r for r in releases if r.get("status") in ("completed", "inProgress", "draft") and r.get("versionCodes")]
    if not usable:
        return None
    return max(usable, key=lambda r: max(int(c) for c in r["versionCodes"]))


def build_release(source, to_track, fraction):
    release = {"versionCodes": source["versionCodes"], "releaseNotes": source.get("releaseNotes", [])}
    if "name" in source:
        release["name"] = source["name"]
    if to_track == "production" and 0 < fraction < 1:
        release["status"] = "inProgress"
        release["userFraction"] = fraction
    else:
        release["status"] = "completed"
    return release


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--package", required=True)
    p.add_argument("--from-track", required=True, choices=sorted(TRACKS))
    p.add_argument("--to-track", required=True, choices=sorted(TRACKS))
    p.add_argument("--fraction", type=float, default=1.0, help="rollout fraction for production, 0 < f <= 1")
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args(argv)

    if args.from_track == args.to_track:
        print("from-track and to-track must differ", file=sys.stderr)
        return 2
    if not 0 < args.fraction <= 1:
        print("fraction must be > 0 and <= 1", file=sys.stderr)
        return 2

    raw = os.environ.get("PLAY_SERVICE_ACCOUNT_JSON")
    if not raw:
        print("PLAY_SERVICE_ACCOUNT_JSON is not set", file=sys.stderr)
        return 2

    from google.oauth2 import service_account
    from googleapiclient.discovery import build

    creds = service_account.Credentials.from_service_account_info(
        json.loads(raw), scopes=["https://www.googleapis.com/auth/androidpublisher"]
    )
    api = build("androidpublisher", "v3", credentials=creds, cache_discovery=False).edits()

    edit = api.insert(packageName=args.package, body={}).execute()
    edit_id = edit["id"]
    src_track = api.tracks().get(packageName=args.package, editId=edit_id, track=args.from_track).execute()
    source = pick_release(src_track.get("releases", []))
    if source is None:
        print(f"no promotable release on track '{args.from_track}'", file=sys.stderr)
        return 1

    release = build_release(source, args.to_track, args.fraction)
    print(f"Promote versionCodes {release['versionCodes']} {args.from_track} -> {args.to_track} "
          f"(status={release['status']}, fraction={release.get('userFraction', 1)})")
    if args.dry_run:
        print("dry run: nothing committed")
        return 0

    api.tracks().update(
        packageName=args.package, editId=edit_id, track=args.to_track,
        body={"track": args.to_track, "releases": [release]},
    ).execute()
    api.commit(packageName=args.package, editId=edit_id).execute()
    print("committed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
