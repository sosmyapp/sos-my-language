---
title: "chore: release v0.16.0"
date: 2026-12-22
branch: chore/release-v0.16.0
request-source: Claude Code chat, 2026-12-22
---

## Request

Release what was merged since v0.15.0, practising in writing, as v0.16.0.

## Changes

- The version is raised from `0.15.0` to `0.16.0` in `backend/pyproject.toml`,
  `frontend/package.json`, and `desktop/package.json`, with their lock files. It is a MINOR
  release, because the commits since v0.15.0 include `feat`:
    - Sentence patterns in writing (#49), conversations in writing (#50), and going on with a
      saved conversation (#51).
    - Corrections in writing, with the better sentence hidden (#52).
    - Dictation of the sentences of videos (#53).
- **Fix found while preparing the release** (`db.py`): the app did not start with a database of
  v0.15.0. Two of the changes to the database (#49, #53) each began a transaction, and the second
  one failed when both were made in one start. They now share one. Each change had been tested
  only on its own; a new test makes several at once.
- Saved data: columns are added and the progress of patterns is moved to a table with a mode; what
  is there counts as speaking. Nothing has to be done by hand. An older version of the app does
  not know the new table's mode, so going back to v0.15.0 is not tested.
- Packages: none new.

## Verification

- `.github/scripts/check-version.sh v0.16.0`: all packages are at 0.16.0.
- A database made by the code of v0.15.0 and a copy of a real one from before writing were both
  brought up to date with their data kept.
- Backend, frontend, and desktop tests and type checks pass.
- `cd android && ./gradlew testDebugUnitTest lintDebug`: succeeded.
- Not verified: the installed apps of this version, which the release workflow builds after the
  tag is pushed, and writing in the Android app by hand.
