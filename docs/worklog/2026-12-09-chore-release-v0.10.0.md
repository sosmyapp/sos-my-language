---
title: "chore: release v0.10.0"
date: 2026-12-09
branch: chore/release-v0.10.0
request-source: Antigravity session, 2026-12-09
---

## Request

Release what was merged since v0.9.0 as v0.10.0: reading practice at the learner's level and reading texts aloud sentence by sentence.

## Changes

- The version is raised from `0.9.0` to `0.10.0` in `backend/pyproject.toml`,
  `frontend/package.json`, and `desktop/package.json`, with their lock files. It is a MINOR
  release, because the commits since v0.9.0 include `feat`:
    - Reading practice written at the learner's CEFR level, with per-language level setting, topic
      suggestions, words to learn, and links from saved words back to their reading (#32).
    - Reading a text aloud sentence by sentence, marking and scrolling the current sentence (#33).
- Saved data: two new tables (`readings` and `reading_sentences`), a nullable column
  `saved_words.reading_line` added to existing databases at startup, and per-language level
  settings (`level.<code>`).
- Packages: none new.

## Verification

- `.github/scripts/check-version.sh v0.10.0`: all packages are at 0.10.0.
- `cd backend && uv run pytest`: 555 passed, 18 live tests deselected.
- `cd frontend && npm test`: 320 passed. `npm run build` succeeded.
- `cd desktop && npm test`: 54 passed. `npx tsc --noEmit` succeeded.
- `cd android && ./gradlew testDebugUnitTest lintDebug`: succeeded.
- Not verified:
    - The installed apps of this version, which the release workflow builds after the tag is
      pushed.
    - Updating an installed v0.9.0 app and its database to this version.
