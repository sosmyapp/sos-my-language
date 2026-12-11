---
title: "chore: release v0.13.0"
date: 2026-12-11
branch: chore/release-v0.13.0
request-source: Claude Code chat session, 2026-12-11
---

## Request

Release what was merged since v0.12.0 as v0.13.0.

## Changes

- The version is raised from `0.12.0` to `0.13.0` in `backend/pyproject.toml`,
  `frontend/package.json`, and `desktop/package.json`, with their lock files. It is a MINOR
  release, because the commits since v0.12.0 include `feat`:
    - Varied topics to read about: five areas and angles taken at random each time, concrete
      topics, none of those just shown; topics from the exam's areas or from any area of life and
      knowledge; and "Write on any topic", which writes a text on a topic left to chance (#42).
    - A test of those suggestions that failed about one run in five counts the areas by their
      whole line (#44); the app is unchanged by it.
- Saved data: unchanged.
- Packages: none new.

## Verification

- `.github/scripts/check-version.sh v0.13.0`: all packages are at 0.13.0.
- `cd backend && uv run pytest`: 600 passed, 18 live tests deselected.
- `cd frontend && npm test`: 347 passed. `npm run build` succeeded.
- `cd desktop && npm test`: 54 passed. `npx tsc --noEmit` succeeded.
- `cd android && ./gradlew testDebugUnitTest lintDebug`: succeeded.
- Not verified:
    - The installed apps of this version, which the release workflow builds after the tag is
      pushed.
    - Updating an installed v0.12.0 app to this version.
