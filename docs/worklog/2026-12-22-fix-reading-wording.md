---
title: "fix(frontend): say that a reading is received"
date: 2026-12-22
branch: fix/reading-wording
request-source: Claude Code chat, 2026-12-22
---

## Request

Since there is a Writing page, the buttons "Write" and "Write on any topic" of the Reading page read as
if the learner were to write. Its topic field should also be as clear as that of the Writing page.

## Changes

- **Reading page**, in all 19 languages: the buttons are "Get a text" and "Get a text on any topic", like
  "Get a task" of the Writing page; the note while waiting says that the text is being prepared; the topic
  field gives examples instead of saying that any language will do (it still does). The Korean
  introduction is worded to match.
- **French texts of the Writing page**: "vous", as on all other pages, instead of "tu".
- The names of the buttons in `README.md` and `README.ko.md`.

Only texts change; the keys and what the buttons do stay as they were.

## Verification

- Frontend tests (every key in every language, the names to fill in) and the type check pass, and so
  do the backend's tests of the page texts.
- Looked at in headless Chrome, in Korean at desktop and phone width.
- Not verified: the translations by native speakers.
