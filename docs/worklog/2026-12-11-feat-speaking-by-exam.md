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
  - Each language package gets a `speaking.py` (`SpeakingLevel`) that gives, for every level, the exam's parts as the exam names them, how the examiner speaks, and the exam's tasks in the order of its parts, each with the examiner's first line at that level, on a theme the exam of the level would give.
  - Every level was checked against first-hand sources, at the request to work from primary sources:
    - German: the Goethe-Institut's model papers (Modellsätze) A1 to C2. This put "Negotiating a decision" at C1 (Teil 2: Aushandeln einer Entscheidung), not a discussion.
    - Spanish: the Instituto Cervantes' DELE specifications (2018) and model papers. This gave A1 no picture role play, B2 Tarea 2 no role play, and C2 Tarea 3 an open conversation on press headlines rather than a negotiation.
    - Russian: the demo versions and typical tests of the ТЭУ, ТБУ, and ТРКИ-1 to ТРКИ-4. B1 Задание 4 tells about one's interests; B2 has an account of a video clip and no retelling of a text; C1 Задание 13 is a reasoned monologue; C2 is reactions, role plays, an explanation of a concept, and a radio talk.
    - English: Cambridge English's own exam format pages (A1 Movers to C2 Proficiency). This made A2 Key Part 2 a discussion of likes and dislikes, not a picture task.
    - Korean: NIIED's own pages on topik.go.kr: six questions, 1–2 for beginners, 3–4 intermediate, 5–6 advanced, with their times, official samples, and the descriptions of 1급–6급. Every candidate answers all six and gets one grade, so each CEFR level practises the questions of its band (1–2급 = A1–A2, 3–4급 = B1–B2, 5–6급 = C1–C2, by the TOPIK–CEFR alignment). This removed the picture story from A2 and the data question from B2.
  - DELE A1 has three tasks, as the local specification says. The official site could not be reached to confirm the current version, but the snippets of its official PDFs agree.
  - A figure in a first line that is not from a real survey is framed as an imagined one.
- **Topics and conversations**
  - A topic now has `levels`: the levels its language's exam asks it at, and none for other topics.
  - An exam task also lists how it goes at each level (`tasks`: the exam, the part, the time, the first line, and the card), and a conversation at a level opens with that first line.
  - A conversation keeps the level it was started at in a new `conversations.level` column, added to existing databases at startup.
  - A conversation's level is the one chosen for an exam task, otherwise the learner's level from Settings, otherwise none.
  - The tutor prompt now speaks at the conversation's CEFR level and adds the exam guide of that level. It holds an exam task as the exam does. With no level it stays "slightly above the learner's", as before.
- **Cards of the exam**: a task whose exam shows something (a picture, figures, a text, a card of points) shows it on a card next to the conversation, since the app has no pictures.
  - "Describing a picture" became "Describing a scene", and the situations of it, "Explaining data", and "Talking about a text" say the learner looks at a card; a database from before gets the new title and situations.
  - A scene is written in English and shown in the learner's own language (`POST /api/topics/scene`, kept while the app runs), so the words in the language practised are the learner's to find; figures, texts, and points are in the language practised, as the exam prints them. The tutor is told what the card shows.
  - Each level names its exam (`SpeakingLevel.exam`) and each task its part and, where the exam's papers say, how long the learner speaks (`ExamTask`). The home page shows the exam under the level tabs and, on each task, its part, time, and first line; the practice page shows them above the card.
  - Figures, texts, quotes, and headlines on the cards are written for the app, not copied from the exams' papers; figures that are not real are marked as imagined.
- **Android**: `plain.py`, which stands in for Pydantic on Android, now reads and writes `dict` fields, for the topics' first lines by level.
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
