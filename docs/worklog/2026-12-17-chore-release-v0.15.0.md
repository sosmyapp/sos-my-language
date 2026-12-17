---
title: "chore: release v0.15.0"
date: 2026-12-17
branch: chore/release-v0.15.0
request-source: Claude Code chat session, 2026-12-17
---

## Request

Release what was merged since v0.14.0 as v0.15.0, so the arm64 Linux packages can be tried from
a release.

## Changes

- The version is raised from `0.14.0` to `0.15.0` in `backend/pyproject.toml`,
  `frontend/package.json`, and `desktop/package.json`, with their lock files. It is a MINOR
  release, because the commits since v0.14.0 include `feat`:
    - The Linux packages are built for 64-bit ARM too (`-arm64.deb`, `-arm64.AppImage`), and the
      deb asks for `libasound2t64` before `libasound2`, so apt on Ubuntu 24.04 does not install an
      OSS emulation that Electron cannot start with (#47).
- Saved data: unchanged.
- Packages: none new.

## Verification

- `.github/scripts/check-version.sh v0.15.0`: all packages are at 0.15.0.
- `cd backend && uv run pytest`: 600 passed, 18 live tests deselected.
- `cd frontend && npm test`: 347 passed. `npm run build` succeeded.
- `cd desktop && npm test`: 65 passed. `npx tsc --noEmit` succeeded.
- `cd android && ./gradlew testDebugUnitTest lintDebug`: succeeded.
- Not verified:
    - The installed apps of this version, which the release workflow builds after the tag is
      pushed; the arm64 Linux packages are to be tried by hand on Ubuntu from this release.
