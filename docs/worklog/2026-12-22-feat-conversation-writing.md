---
title: "feat: hold conversations in writing"
date: 2026-12-22
branch: feat/conversation-writing
request-source: Claude Code chat, 2026-12-22
---

## Request

The second step of writing practice, after sentence patterns: hold a conversation on a topic in
writing. Going on with an earlier conversation from History was split off into the next PR.

## Changes

- **Mode of a conversation** (`db.py`, `history.py`): `conversations` has a `mode` column;
  conversations from before are kept as spoken. The mode is fixed from the first line, since the
  corrections and the summary depend on it.
- **Partner and corrections** (`conversation.py`): in writing the partner writes as in a
  messenger, and spelling, accents, capitals, spaces, and punctuation are corrected. A correction
  covers every mistake of the one sentence it quotes, so that a second misspelling does not go
  unmentioned. One that only adds the last mark is dropped. The prompt for speech is unchanged.
- **Summary** (`review.py`): knows whether the conversation was spoken or written.
- **Pages**: the Speaking | Writing switch on the home page and in a conversation, locked once
  something was said. In writing the partner's lines are shown at once and read aloud only on
  request. History marks each conversation 🎤 or ✏️.
- **Tidying first**, in commits of their own: the field to write in (`WritingField.vue`) and the
  comparison of written sentences are shared with pattern practice.
- The label counting the learner's lines said "times spoken" in 12 languages; it now fits both.
- Not included: corrections are still practised only by speaking; that is a later PR.

## Verification

- Backend tests, frontend tests, and the type check pass, with new tests for the mode, both
  prompts, dropped corrections, the migration, and the store.
- A new live LLM test passes: two misspellings in a message are both put right.
- A written conversation, its summary, and History were driven in headless Chrome on a copy of a
  database, at desktop and phone width.
- Not verified: the Android app, and composing Korean in the field by hand.
