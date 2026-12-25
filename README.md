# zaikara-android-release

Release machinery for the **Zaikara Android app**. The app itself lives in
[`zaikara-android`](https://github.com/nairadityasunil/zaikara-android); this repo only builds, signs and
publishes tagged versions of it.

| | |
|---|---|
| App source | `zaikara-android` (Capacitor project, native plugins, PR checks) — **no secrets** |
| Release (this repo) | build → sign → GitHub Release → Google Play, store listing, changelogs, runbooks |

## How a release happens

```
tag android-vX.Y.Z in zaikara-android
  -> repository_dispatch (tag, sha) to this repo
  -> release.yml: validate tag, versionCode, build signed AAB/APK, verify signature,
                 GitHub Release (APK, AAB, latest.json, SHA256SUMS); Play upload only if ANDROID_PLAY_ENABLED=true
  -> installed apps read releases/latest/download/latest.json and offer the update in the app
  -> promote.yml (manual, owner approval): internal -> closed -> production (1/5/20/50/100 %)
```

Signing and Play steps run in the GitHub Environment **`android-release`**, which needs the owner's approval.

## Status

Scaffold only. The build/sign/upload jobs are switched off until the prerequisites exist
(repository variable `ANDROID_RELEASE_ENABLED=true`):

1. `zaikara-android` repo with a buildable Capacitor project (AND-01.2)
2. Play Console app + first manual upload + Play App Signing (AND-07.1)
3. Secrets added to the `android-release` environment (AND-06.3)

## Security notes (this repository is public)

- **Never commit** keystores, `google-services.json`, service-account JSON, passwords or tokens. `.gitignore` blocks the common ones.
- Secrets live only in GitHub Environment secrets. Names are listed in `docs/secrets.md` (names only, never values).
- Workflows trigger only on `repository_dispatch`, `workflow_dispatch` and `push` to `main` for checks — **never** `pull_request_target`, so forks cannot reach secrets.
- Third-party actions are pinned to a major tag today; pin to commit SHAs before the first real release.

## Layout

```
.github/workflows/   release.yml, promote.yml, checks.yml
docs/                secrets.md, runbooks/{release,rollback,key-recovery}.md
scripts/             parse-tag.sh, version-code.sh, verify-env.sh
store/               Play listing text (en-IN) and screenshot notes
changelog/           generated per release
```

Planning and task tracking: Zaikara MCP project, epics AND-06 (this repo), AND-07 (Play launch).
