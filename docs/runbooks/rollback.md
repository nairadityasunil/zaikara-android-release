# Runbook: something is wrong with a release

Fastest first, escalate only if needed.

1. **Stop the spread**: Play Console -> Production -> Releases -> *Halt rollout*.
2. **Block the bad build** for existing installs: raise the minimum supported version in the backend version policy (`/api/app/android/version-policy`, AND-04.2). Users on the bad build see "Update required".
3. **Go back**: run Promote with the previous good build (a build already on Play can be re-promoted).
4. **Hotfix**: fix in `zaikara-android`, release-please makes `android-vX.Y.(Z+1)`; release as usual.

Rules: never delete tags, never reuse a versionCode, never edit a published GitHub Release's binaries.
The app loads the live website, so a bad **web** change can look like an app bug: also check recent `zaikara` (Cloudflare) deployments and roll that back first if it matches the timing.
