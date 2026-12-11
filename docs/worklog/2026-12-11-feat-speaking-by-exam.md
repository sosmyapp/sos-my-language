---
title: "feat: practise the speaking tasks of each language's exam, level by level"
date: 2026-12-11
branch: feat/speaking-by-exam
request-source: Claude Code chat session, 2026-12-11
---

## Request

Align the conversation topics and the level of the conversation with each language's exam (Goethe-Zertifikat, Cambridge English, DELE, ТРКИ, TOPIK), level by level. A mock exam is planned later, so the same description of each exam should serve both. Re-levelling the sentence patterns to the exams is a separate, later change.

## Changes

- **Exam tasks**
  - `db.EXAM_TASKS` holds 13 tasks of the speaking parts of the exams, worded so that every language can share them: questions about you, asking and answering on a theme, making requests, telling about your life, describing a picture, planning something together, a role play, quick replies, giving a short talk, discussing a question, explaining data, talking about a text, and negotiating a decision.
  - They are built-in topics under a new category, "Exam". Sharing them keeps the page texts to translate at 27, not one set for each language.
- **Per-language `speaking.py`**
  - Each language package gets a `speaking.py` (`SpeakingLevel`) that gives, for every level:
    - the exam's parts as the exam names them;
    - how the examiner speaks;
    - which of the shared tasks the exam asks at that level.
  - It also has the opening line of each task in that language.
  - Sources:
    - German: the Goethe model papers.
    - Spanish: the DELE specifications.
    - Russian: the ТРКИ typical tests.
    - Korean: the TOPIK speaking questions 1–6, with the TOPIK–CEFR alignment.
    - English: the published Cambridge formats, since the materials could not be downloaded.
- **Topics and conversations**
  - A topic now has `levels`: the levels its language's exam asks it at, and none for other topics.
  - A conversation keeps the level it was started at in a new `conversations.level` column, added to existing databases at startup.
  - A conversation's level is the one chosen for an exam task, otherwise the learner's level from Settings, otherwise none.
  - The tutor prompt now speaks at the conversation's CEFR level and adds the exam guide of that level. It holds an exam task as the exam does. With no level it stays "slightly above the learner's", as before.
- **Frontend**
  - The home page shows the Exam category one level at a time, at the learner's level to begin with.
  - The practice page starts the conversation at the level chosen and shows it as a badge.
  - The 27 new texts are in every `content.<language>.json`.
- **Docs**: README and README.ko (topics, Conversation, Adding a language).

## Verification

- Backend: `cd backend && uv run pytest`. The new `tests/test_speaking_levels.py` checks:
  - every language describes every level;
  - every task has an opening line in every language;
  - a topic's levels;
  - the level a conversation is held at and the prompt it gets.
- Frontend: `cd frontend && npm test` (store tests for the levels of the exam tasks and the level sent when a conversation starts), and `npm run build`.
- Desktop: `cd desktop && npm test` and `npx tsc --noEmit`.
- Live check: the real model, asked as the German partner of "Planning something together", answered in simpler sentences at A2 than at B1.
