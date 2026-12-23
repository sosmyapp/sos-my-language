---
title: "fix(android): offer and install new versions"
date: 2026-12-23
branch: fix/android-update-offer
request-source: repo-maintenance, 2026-12-23
---

## Request

The Android app never shows an update dialog, so updating it is laborious. In `sos-my-feed` it works: compare the two and fix it.

## Changes

- **Cause**: nothing was broken; the Android app had no updater. It never looked for a release as it opened, and Settings only linked to the release's page. `sos-my-feed` has an updater of its own, which this brings over.
- **Android**: `Updates.kt` decides which release is an update and checks the download against the SHA-256 GitHub reports; `Updater.kt` looks for it, downloads it, checks its package and version, and opens Android's installer. The manifest gains `REQUEST_INSTALL_PACKAGES` and a `FileProvider` for the downloaded file alone. `MainActivity` answers the pages' `update` messages; the pages cannot say which file is downloaded.
- **Pages**: `UpdateDialog` offers a new version as the app opens and closes with the phone's back button. In Settings, **Check for updates** installs from there too. The texts are in every language of the pages.
- The desktop app and the browser keep `checkForUpdate` in `version.ts`; the new store is for the Android app only.
- Both READMEs and the release notes describe it. Versions up to 0.17.0 lack the updater, so the first version with it has to be installed by hand once.

## Verification

- `UpdatesTest` and `update.test.ts` were added first and seen to fail without the code.
- Passed: backend `pytest`, frontend `npm test` and `npm run build`, desktop `npm test` and `tsc --noEmit`, Android `testDebugUnitTest lintDebug`.
- On a phone with Android 13, a temporary build with another application id, which called itself 0.16.0 and accepted the released app's package, offered 0.17.0 as it opened, showed the download's progress, and opened Android's installer, which asked to allow the app to install others. The back button closed the dialog.
- Not tried: confirming the installation, which needs a build signed with the release key, and the buttons in Settings on the phone.
