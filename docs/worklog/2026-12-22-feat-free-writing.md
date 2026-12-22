---
title: "feat: free writing beside the exam tasks"
date: 2026-12-22
branch: feat/free-writing
request-source: Claude Code chat, 2026-12-22
---

## Request

The Reading page offers topics from any area of life beside those of the exams. The Writing page should
have something like it too: writing that has nothing to do with an exam, in six kinds.

## Changes

- **Writing page**: "Exam tasks | Free writing" at the top. Free writing offers a diary entry, a story, an
  opinion, an explanation, a review, and anything, with a length suggested for the level and no timer.
- **Ideas and topics**: "Get an idea" has the LLM give one, on the learner's topic or on an area taken at
  random from the wide list of the Reading page; "Suggest topics" (`POST /writings/suggestions`) gives
  five that suit the kind.
- **Anything** opens an empty page without asking the LLM, for texts the learner needs anyway. Such a text
  has no title of its own; it is named after its first line wherever it is listed.
- **Feedback** on free writing has its own prompt: it judges the language, not whether a task was done or
  how long the text is, and ends with the learner's own text put more naturally instead of an example
  answer. The corrections join the Corrections page as before.
- **The kinds are the same for every language** (`FREE_KINDS`), so a new language needs nothing for them.
  Lengths are given in words and, for Korean, in characters; they are the app's own.
- **Database**: `writings.free`, added to databases from before; the texts in them are exam tasks.

## Verification

- Backend tests, also over the bridge Android uses; frontend tests and type check; Android unit tests and
  lint.
- Live LLM test of the topics, an idea, and the feedback in German; ideas and topics of all five kinds
  read through at different levels. The first try ran the lines of a letter together in the rewritten
  text; the prompt now keeps the paragraphs.
- In headless Chrome with the real model, in Korean: every step from the choice to the feedback, at
  desktop and phone width, without overflow or errors.
- Not verified: an Android device, the translations by native speakers, and the ideas in languages other
  than German.
