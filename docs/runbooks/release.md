# Runbook: make a release

1. Merge the **Release X.Y.Z** PR in `zaikara-android` (opened by release-please). This creates tag `android-vX.Y.Z`.
2. The tag sends `repository_dispatch` to this repo and starts `release.yml`.
3. Open the run; approve the **`android-release`** environment gate when asked.
4. The run builds a signed AAB + APK, verifies the signature, creates a GitHub Release (APK, AAB, `SHA256SUMS`, changelog) and uploads the AAB to the Play **internal** track.
5. Install from the internal track on a real phone and run the release checklist (AND-08.4).
6. Promote with the **Promote** workflow: internal -> closed -> production at 5% -> 20% -> 50% -> 100%, approving each step.
   Stop and investigate if crash-free sessions fall below 99% or ANR rate exceeds 0.47%.

Manual run (no tag): Actions -> Release -> Run workflow, give the tag (must already exist in `zaikara-android`).

First release ever: Play requires the very first AAB to be uploaded by hand in Play Console (AND-07.1) before API uploads work.
