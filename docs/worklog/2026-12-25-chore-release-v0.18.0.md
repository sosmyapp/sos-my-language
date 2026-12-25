---
title: "chore: release v0.18.0"
date: 2026-12-25
branch: chore/release-v0.18.0
request-source: Claude Code chat, 2026-12-25
---

## Request

Release what was merged since v0.17.1, the backup, as v0.18.0.

## Changes

- The version is raised from `0.17.1` to `0.18.0` in `backend/pyproject.toml`,
  `frontend/package.json`, and `desktop/package.json`, with their lock files. It is a MINOR
  release, because the commits since v0.17.1 include `feat`:
    - Everything the learner keeps can be moved to another device in a file (#61).
- Saved data: nothing changes.
- Packages: none new.
- Both devices need this version to move data between them.

## Verification

- `.github/scripts/check-version.sh v0.18.0`: all packages are at 0.18.0.
- Backend, frontend, and desktop tests and type checks pass.
- `cd android && ./gradlew testDebugUnitTest lintDebug`: succeeded.
- Not verified: the installed apps of this version, which the release workflow builds after the
  tag is pushed.
