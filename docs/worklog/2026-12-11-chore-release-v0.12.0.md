---
title: "chore: release v0.12.0"
date: 2026-12-11
branch: chore/release-v0.12.0
request-source: Claude Code chat session, 2026-12-11
---

## Request

Release what was merged since v0.11.0 as v0.12.0. Showing the startup update notice in the page, in the learner's language, instead of a dialog is left for a later version.

## Changes

- The version is raised from `0.11.0` to `0.12.0` in `backend/pyproject.toml`,
  `frontend/package.json`, and `desktop/package.json`, with their lock files. It is a MINOR
  release, because the commits since v0.11.0 include `feat`:
    - The tasks of the speaking part of each language's exam (Goethe, Cambridge, DELE, ТРКИ,
      TOPIK) as topics under "Exam", level by level, held at that level as the exam holds them,
      each with the exam's name, its part, its time, and its first line. What the exam shows the
      learner is on a card next to the conversation: a scene in the learner's own language,
      figures, a short text, or points. "Describing a picture" is now "Describing a scene" (#38).
    - The app's version in Settings, with a button that checks for updates and says what it
      found in the learner's language; the desktop app updates and restarts from there (#39).
    - The sentence patterns placed at the levels where the official grammar list behind each
      language's exam first names their grammar (#40).
- Saved data: conversations get a `level` column, added at startup. The built-in exam topics are
  renamed and their situations refreshed at startup. Pattern ids are unchanged, so progress is kept.
- Packages: none new.

## Verification

- `.github/scripts/check-version.sh v0.12.0`: all packages are at 0.12.0.
- `cd backend && uv run pytest`: 597 passed, 18 live tests deselected.
- `cd frontend && npm test`: 345 passed. `npm run build` succeeded.
- `cd desktop && npm test`: 54 passed. `npx tsc --noEmit` succeeded.
- `cd android && ./gradlew testDebugUnitTest lintDebug`: succeeded.
- Not verified:
    - The installed apps of this version, which the release workflow builds after the tag is
      pushed.
    - Updating an installed v0.11.0 app and its database to this version.
