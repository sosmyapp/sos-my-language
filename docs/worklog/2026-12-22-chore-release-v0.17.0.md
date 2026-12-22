---
title: "chore: release v0.17.0"
date: 2026-12-22
branch: chore/release-v0.17.0
request-source: Claude Code chat, 2026-12-22
---

## Request

Release what was merged since v0.16.0, the Writing page, as v0.17.0.

## Changes

- The version is raised from `0.16.0` to `0.17.0` in `backend/pyproject.toml`,
  `frontend/package.json`, and `desktop/package.json`, with their lock files. It is a MINOR
  release, because the commits since v0.16.0 include `feat`:
    - Writing tasks like those of the exams, with feedback and corrections (#55).
    - Free writing beside the exam tasks (#57).
    - Clearer wording of the Reading page (#56).
- Saved data: two tables are added for the texts written; nothing there before is changed, and
  nothing has to be done by hand.
- Packages: none new.

## Verification

- `.github/scripts/check-version.sh v0.17.0`: all packages are at 0.17.0.
- A database made by the code of v0.16.0 and a copy of a real one were both brought up to date by
  the new code, with the number of rows in every table unchanged, and the pages' requests answered.
- Backend, frontend, and desktop tests and type checks pass.
- `cd android && ./gradlew testDebugUnitTest lintDebug`: succeeded.
- Not verified: the installed apps of this version, which the release workflow builds after the
  tag is pushed, and the Writing page in the Android app by hand.
