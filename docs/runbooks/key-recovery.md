# Runbook: signing key problems

The app is signed twice: Google holds the **app signing key** (Play App Signing); we hold only the **upload key**.

| Situation | What to do |
|---|---|
| Upload keystore or password lost | Play Console -> App integrity -> App signing -> *Request upload key reset*. Generate a new upload keystore, send the new certificate (`.pem`), wait for Google to approve (about 2 days), then replace the secrets. |
| Upload key leaked | Same reset flow, immediately; rotate `ANDROID_KEYSTORE_*` secrets; review recent Play uploads. |
| Play service-account JSON leaked | Delete the key in Google Cloud, create a new one, update `PLAY_SERVICE_ACCOUNT_JSON`. |
| `google-services.json` exposed | It is not a secret by itself, but restrict the Firebase API key to the app package and SHA-256 in Google Cloud. |

Generate an upload keystore (owner, on their own machine, never in CI):

```
keytool -genkeypair -v -keystore zaikara-upload.jks -alias zaikara-upload \
  -keyalg RSA -keysize 2048 -validity 10000
base64 -w0 zaikara-upload.jks   # paste into ANDROID_KEYSTORE_BASE64
```

Back up the `.jks` and both passwords offline. Do not email or chat them.
