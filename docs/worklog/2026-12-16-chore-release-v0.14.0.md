---
title: "chore: release v0.14.0"
date: 2026-12-16
branch: chore/release-v0.14.0
request-source: Claude Code chat session, 2026-12-16
---

## Request

Release what was merged since v0.13.0 as v0.14.0, so the Linux packages can be tried from a
release.

## Changes

- The version is raised from `0.13.0` to `0.14.0` in `backend/pyproject.toml`,
  `frontend/package.json`, and `desktop/package.json`, with their lock files. It is a MINOR
  release, because the commits since v0.13.0 include `feat`:
    - The desktop app is built for 64-bit Linux as an AppImage and a Debian package, which the
      release workflow adds to each release; the packaged app keeps the caches of the backend's
      libraries (onnxruntime's on Linux) in its own folder (#45).
- Saved data: unchanged.
- Packages: none new.

## Verification

- `.github/scripts/check-version.sh v0.14.0`: all packages are at 0.14.0.
- `cd backend && uv run pytest`: 600 passed, 18 live tests deselected.
- `cd frontend && npm test`: 347 passed. `npm run build` succeeded.
- `cd desktop && npm test`: 63 passed. `npx tsc --noEmit` succeeded.
- `cd android && ./gradlew testDebugUnitTest lintDebug`: succeeded.
- Not verified:
    - The installed apps of this version, which the release workflow builds after the tag is
      pushed; the Linux packages are to be tried by hand on Ubuntu from this release.
    - Updating an installed v0.13.0 app to this version.
