---
title: "feat: practise sentence patterns in writing"
date: 2026-12-22
branch: feat/pattern-writing
request-source: Claude Code chat, 2026-12-22
---

## Request

Add writing practice: what can be practised by speaking should be possible in writing too. Agreed
approach: no separate "Writing" menu, but a Speaking | Writing switch on the existing pages, one
page per PR. This is the first: sentence patterns.

## Changes

- **Switch** (`ModeSwitch.vue`): on the Patterns page and in a round. The choice is the new `mode`
  setting, so later pages can share it. Within a round it is locked from the first try to the end,
  so a round's score is all speaking or all writing.
- **Judging** (`patterns.py`): the check takes a `mode`. In writing, spelling, accents, capitals,
  spaces, and punctuation count; for speech they are still ignored, as they are the recognizer's.
  A missing mark at the very end alone is not a mistake. The model answer typed exactly needs no
  LLM request.
- **Progress** (`db.py`): `pattern_progress` has `mode` in its key, so the two are counted apart.
  SQLite cannot change a key, so an older table is made anew in one transaction, its rows kept as
  speaking. An older version of the app cannot save pattern progress in a migrated database.
- **Field**: Enter checks the sentence, except while a syllable is being composed; browser spell
  checking and autocorrection are off.
- Texts in all 19 languages; `README.md` and `README.ko.md`.
- Not included: a sentence got wrong in writing is kept under Corrections, where it is still
  practised by speaking. Practising corrections in writing is a later PR.

## Verification

- Backend tests, frontend tests, and the type check pass. New tests cover judging per mode,
  separate progress, the migration, the remembered mode, and the written round.
- A new live LLM test passes: the same misspelling is right as speech and wrong in writing.
- A whole written round was driven in headless Chrome on a copy of a database.
- Not verified: the Android app, and composing Korean in the field by hand.
