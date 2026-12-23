# What `zaikara-android` must provide for this pipeline

The release workflow builds the app repo at a tag. For that to work the app repo must:

1. Have `package.json` (with a `version` equal to the tag version) and a committed `package-lock.json`.
2. Be a Capacitor project with `android/` committed; `npx cap sync android` must succeed with no extra setup.
3. Accept Gradle properties `-PversionName=<x.y.z>` and `-PversionCode=<int>` and use them for the app version.
4. Read signing settings **only** from environment variables, and fall back to unsigned/debug when they are absent (so PR builds need no secrets):
   `ANDROID_KEYSTORE_PATH`, `ANDROID_KEYSTORE_PASSWORD`, `ANDROID_KEY_ALIAS`, `ANDROID_KEY_PASSWORD`.
5. Produce `android/app/build/outputs/bundle/release/*.aab` and `android/app/build/outputs/apk/release/*.apk` from `bundleRelease` / `assembleRelease`.
6. Read the Firebase config from `android/app/google-services.json` (injected at build time; not committed there). Its absence must not break debug/PR builds.
7. Send `repository_dispatch` `android-release` with `{ "tag": "...", "sha": "..." }` to this repo when a tag `android-v*` is pushed (needs a token limited to this one repo).

Application id is set in `android/app/build.gradle` / `capacitor.config.ts` and mirrored here as the repository variable `ANDROID_PACKAGE_NAME`.
