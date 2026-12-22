---
title: "feat: dictation of video sentences"
date: 2026-12-22
branch: feat/dictation
request-source: Claude Code chat, 2026-12-22
---

## Request

The last step of writing practice: what is practised by saying a sentence after a video is also
practised by writing it down.

## Changes

- **Video page**: the 🎤 / ✏️ switch of the other pages. In writing the sentences are hidden and
  "Dictation" takes the place of "Say it after": the sentence is played and written down. Words
  that are not right are marked as on the Corrections page; the sentence is shown once it is right
  or on request, and Enter goes on to the next one.
- **Checking** (`corrections.py`): spelling counts; capitals, punctuation, hyphens, and whether a
  number is written as a figure do not, as they are not heard (automatic subtitles get them wrong,
  too). Where spaces are not heard (Korean), letters are compared.
- **Scores** (`db.py`): `written` and `best_written` of a sentence, apart from those of shadowing.
- **Corrections page**: a sentence not written right joins those not said right, and the switch now
  works on their tab, which is for dictation in writing.
- Texts in all 19 languages; `README.md` and `README.ko.md`.

## Verification

- Backend tests, frontend tests, and the type check pass, with new tests for checking, scores, the
  kept sentences, the migration, and the store.
- Driven in headless Chrome with a real YouTube video: a wrong try, a right one, going on with
  Enter, showing the answer, phone width, and writing a kept sentence on the Corrections page.
- Not verified: the Android app, and composing Korean in the field by hand.
