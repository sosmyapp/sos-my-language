---
title: "feat: go on with a saved conversation"
date: 2026-12-22
branch: feat/continue-conversation
request-source: Claude Code chat, 2026-12-22
---

## Request

Go on with an earlier conversation from History, spoken or written, instead of always starting a
new one. Split off from the PR that added conversations in writing.

## Changes

- **Continue this conversation** on a saved conversation's page opens it on the practice page
  (`/history/<id>/continue`) where it was left. The backend already took further lines for a saved
  conversation, so only the frontend changes.
- It goes on in the language, mode, and level it was held in, whatever is chosen now, so the
  switch shows that mode and is locked. "Start over" is not shown there; "Practice this topic
  again" on the conversation's page starts a new one.
- Its summary is shown until more is said, as during a conversation. A reply that was missing when
  the conversation was left can be asked for.
- A conversation whose topic was deleted can be continued too: it keeps its own title, situation,
  and background. The card of an exam task is shown again while the topic exists.
- **Scrolling**: the newest line of a conversation is no longer covered by the bar at the bottom of
  the window, which grew with the field to write in.
- **CI on `main`**: the test of the conversations' migration, merged with the previous PR, failed
  on CI. It made the older table with `DROP COLUMN`, which the SQLite there refuses when a comment
  precedes the last column. The test now creates that table as it was. The app itself only adds
  the column and was not affected.
- Not changed: History stays in the order the conversations were started.

## Verification

- Backend tests, frontend tests, and the type check pass, with new tests for the store: the mode,
  the summary, a missing reply, a removed topic, and the card of an exam task.
- Driven in headless Chrome on a copy of a database: a written conversation continued while the
  setting was speaking (the lines went into the same conversation), one with a removed topic and a
  missing reply, and an unknown id.
- The CI failure was reproduced on SQLite 3.43, where the migration itself works.
- Not verified: continuing a spoken conversation with a microphone, and the Android app.
