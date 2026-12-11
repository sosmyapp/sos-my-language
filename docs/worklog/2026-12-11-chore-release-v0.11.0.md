---
title: "chore: release v0.11.0"
date: 2026-12-11
branch: chore/release-v0.11.0
request-source: Claude Code chat session, 2026-12-11
---

## Request

Release what was merged since v0.10.0 as v0.11.0. Aligning conversation patterns and topics with each language's exam is left for the next version.

## Changes

- The version is raised from `0.10.0` to `0.11.0` in `backend/pyproject.toml`,
  `frontend/package.json`, and `desktop/package.json`, with their lock files. It is a MINOR
  release, because the commits since v0.10.0 include `feat`:
    - Texts to read written like the reading texts of each language's exam of the level (Goethe,
      Cambridge, DELE, ТРКИ, TOPIK): length, sentences, kinds of text, and topics (#35).
    - A translation of each sentence of a text to read, shown under it as on a video's page,
      with the meanings of its words to learn. Exporting a text as Markdown or PDF, or printing
      it, with the whole translation and each sentence with its own. Reading aloud with
      previous, play the sentence, next, and play on, going on from where it paused (#36).
- Saved data: two new tables, `reading_translations` and `reading_word_meanings`, made at
  startup. Existing tables are unchanged.
- Packages: none new.

## Verification

- `.github/scripts/check-version.sh v0.11.0`: all packages are at 0.11.0.
- `cd backend && uv run pytest`: 572 passed, 18 live tests deselected.
- `cd frontend && npm test`: 333 passed. `npm run build` succeeded.
- `cd desktop && npm test`: 54 passed. `npx tsc --noEmit` succeeded.
- `cd android && ./gradlew testDebugUnitTest lintDebug`: succeeded.
- Not verified:
    - The installed apps of this version, which the release workflow builds after the tag is
      pushed.
    - Updating an installed v0.10.0 app and its database to this version.
