---
title: "feat: writing tasks like those of the exams"
date: 2026-12-22
branch: feat/writing-tasks
request-source: Claude Code chat, 2026-12-22
---

## Request

A Writing menu next to Reading, where the learner can try something like the writing part of the
exam of each language, going by exam papers.

## Changes

- **Tasks** (`languages/*/writing.py`, `WritingLevel` and `WritingTask` in `base.py`): what is
  written in the exam at each level: the kind of text, the situation, the points, what is given, the
  length, and the time. From the model papers and specifications of Goethe, DELE, and ТРКИ, the exam
  pages of Cambridge English, and TOPIK II. Only the form is taken, never a task. Where the exam has no
  (or hardly any) writing (TOPIK I, A1 Movers) the tasks are the app's own, and the page says so.
- **Backend** (`writings.py`, tables `writings` and `writing_mistakes`): makes a task, keeps the draft,
  and gives feedback once: a verdict of three steps for each point, the structure, tone, vocabulary,
  and grammar, corrections, and an example answer. No score, as an LLM's would not hold. Corrections
  that do not quote the text are dropped.
- **Corrections page**: the fixes to texts are practised with the others. They outlive the text.
- **Pages**: a list with the form for a new task, and the page of a task with a length counter, an
  optional timer, and a draft saved as it is written. Texts in all 19 languages.
- **After a first look**: tasks of one level no longer share a name (German B1 had two emails, Russian
  B2 three letters; a test keeps it so), and the topic field says what it is for and that it may be left empty.
- **Menu**: with nine links the row no longer fits at 1024 px in most languages, so it folds below
  1152 px, and the bar is as wide as that.
- `README.md` and `README.ko.md`.

Left for later: writing a text again after the feedback and comparing the two, and a whole mock exam.

## Verification

- Backend tests (also over the Android bridge), frontend tests, the type check, the Android unit tests
  and lint, and the live tests with a real model pass, with new tests for the tasks of every language,
  making a task, drafts, feedback, the corrections kept, and the store.
- Driven in headless Chrome with a real model: a German B1 task from choosing it to the feedback, the
  draft after a reload, the correction on the Corrections page, and phone width; one task made in each
  of the five languages; the menu in 17 languages of the pages at 1024, 1151, 1152, and 1280 px.
- Sources: the papers of Goethe A1 to C2, DELE, and ТРКИ at hand; Goethe's modular C1 paper and
  Cambridge's format pages read online. The form of TOPIK II questions 53 and 54, that TOPIK I has no
  writing, and what A1 Movers asks for were checked against secondary sources only.
- Not verified: the pages on an Android device, and the translations by native speakers.
