---
title: "chore: release v0.17.1"
date: 2026-12-23
branch: chore/release-v0.17.1
request-source: Claude Code chat, 2026-12-23
---

## Request

Release the updates of the Android app, merged since v0.17.0.

## Changes

- The version is raised from `0.17.0` to `0.17.1` in `backend/pyproject.toml`,
  `frontend/package.json`, and `desktop/package.json`, with their lock files. It is a PATCH
  release, because the commits since v0.17.0 include `fix` and no `feat`:
    - The Android app offers new versions as it opens and installs them (#59).
- Saved data: nothing changes.
- Packages: none new in the apps; the unit tests of the Android app add `org.json`.
- The Android app of v0.17.0 and earlier does not offer this version: it is installed over them
  by hand once.

## Verification

- `.github/scripts/check-version.sh v0.17.1`: all packages are at 0.17.1.
- Backend, frontend, and desktop tests and type checks pass.
- `cd android && ./gradlew testDebugUnitTest lintDebug`: succeeded.
- Not verified: the installed apps of this version, which the release workflow builds after the
  tag is pushed. That the Android app updates to a signed release can only be seen from this
  version to the next.
