# Secrets inventory (names only, never values)

All live in the GitHub Environment **`android-release`** of this repo (required reviewer: the owner).

| Name | What it is | Who creates it |
|---|---|---|
| `ANDROID_KEYSTORE_BASE64` | upload keystore, base64 | owner (generated on their own machine) |
| `ANDROID_KEYSTORE_PASSWORD` | keystore password | owner |
| `ANDROID_KEY_ALIAS` | key alias | owner |
| `ANDROID_KEY_PASSWORD` | key password | owner |
| `GOOGLE_SERVICES_JSON_BASE64` | Firebase config for the app (push) | owner (Firebase console) |
| `PLAY_SERVICE_ACCOUNT_JSON` | Google Play API service account | owner (Google Cloud + Play Console) |
| `APP_REPO_READ_TOKEN` | read-only token for `zaikara-android` (if that repo is private) | owner |

Repository **variables** (not secret): `ANDROID_RELEASE_ENABLED` (`true` to switch the build/sign/upload jobs on),
`ANDROID_APP_REPO` (default `nairadityasunil/zaikara-android`), `ANDROID_PACKAGE_NAME` (the permanent application id).

Backend (Render, not this repo): `FIREBASE_SERVICE_ACCOUNT_JSON`.

## Rules
- Back up the keystore and its passwords offline (password manager). Losing the upload key is recoverable only through Play support.
- Rotate `APP_REPO_READ_TOKEN` and the Play service account yearly or when someone leaves.
- Secrets are never echoed in logs; `scripts/verify-env.sh` prints names only.
