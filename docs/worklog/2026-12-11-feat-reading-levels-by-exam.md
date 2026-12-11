---
title: "feat: write texts to read like the reading texts of each language's exams"
date: 2026-12-11
branch: feat/reading-levels-by-exam
request-source: Claude Code session, 2026-12-11
---

## Request

The texts of the Reading page came out above the level asked for. Calibrate the levels on the
reading parts of real exams: German first, on the Goethe-Institut's sample papers (Modellsätze
A1 to C1), then the other languages on their own exams' samples, or like German where none can be
found. Also reflect the kinds of text and the topics the exams often use, and draw on official
word lists such as the Goethe A2 Wortliste.

## Changes

- **Measured the exams.** The Goethe Modellsätze A1–C1 were converted to Markdown and their reading
  texts measured:
  - A1 letter: 83 words, 8.3 words a sentence.
  - A2 email: 257 words, 10.3.
  - B1 blog: 338 words, 16.9.
  - B2 article: 407 words, 19.4.
  - C1 article: 442 words, 21.0.
  The other exams were read from their official samples and specifications: Cambridge English
  (A1 Movers to C2 Proficiency), the DELE specifications and models, ТРКИ/TORFL demo tests, and
  TOPIK past papers (levels 1–6 linked to A1–C2 by NIIED). None of these materials is added to the
  repository.
- **What a level's text is like now belongs to the language** (`backend/app/languages/<language>/reading.py`).
  For each level a `ReadingLevel` gives:
  - **guide:** the exam, the length, sentence length and grammar, and the words. The words are
    named by the exam's list and its size, e.g. "the words of the Goethe A2 word list, about 1300".
  - **kinds:** the kinds of text the exam has at that level. They are taken in turn, replacing
    the one list shared by every level.
  - **topics:** what the exam's texts are often about. "Suggest topics" draws on these instead of
    the app's topic categories.
  A language without its own guide falls back to one taken from the German exams.
- **Prompt.** It no longer asks for "a broad range of words, not only the most basic ones". It now
  asks for:
  - a text the learner understands without a dictionary, using the words and grammar of the
    level and below;
  - a simpler, shorter text when in doubt;
  - words to learn that belong to the level itself.
- **Lengths** follow the exams' main texts, with two adjustments:
  - shortened where a paper's texts are very long: English from B2, Spanish C1–C2, Russian A1–A2;
  - lengthened where they are very short: Korean, whose TOPIK texts are a few sentences.
- **Word lists analysed.** The Goethe lists for A1, A2 and B1 (Goethe publishes none above B1)
  and the TOPIK beginner and intermediate lists were analysed.
  - Goethe: about 650, 1300 and 2400 words. Each level repeats about 80% of the one below.
  - Goethe's example sentences average 5.6, 6.4 and 7.3 words; the Perfekt, subordinate clauses
    and zu-infinitives grow with the level.
  - TOPIK: 1560 words and 110 grammar items for levels 1–2; 2870 more words and 187 grammar
    items for levels 3–4.
  - What went into the app:
    - the German guide states the list sizes and takes its A1 topics from the A1 list's
      inventory;
    - the Korean guide keeps A1–A2 to the beginner list's grammar, B1 to the easier
      intermediate items, and B2 to the whole intermediate list.
- **TOPIK–CEFR link.** NIIED's TOPIK–CEFR table (2023) officially links levels 1–6 to A1–C2.
  - It confirms the mapping first taken from a research paper.
  - Its level descriptions set the length of a Korean text in paragraphs: one short paragraph at
    level 1, up to a long text of several paragraphs at level 6.
  - They also set the kind of subject: personal and daily life at level 1, up to unfamiliar
    abstract and social subjects at levels 5–6.
- **CEFR.** The prompt says what a reader of the level can read, from the CEFR's overall reading
  comprehension scale (Companion Volume, 2020). It is in our own words: the volume forbids
  reproduction without written permission.
- **No word list is copied.** The Goethe Wortliste, for instance, forbids storing it; its size and
  scope were only used to word the guide.
- **Two structural commits come first** (Tidy First): the level guide moved into `Language`, then
  the kinds moved into `ReadingLevel`.
- **Not done here:**
  - Calibrating the sentence patterns on the exams: a separate change.
  - Attaching the CEFR text itself: its terms forbid reproduction.

## Verification

- `cd backend && uv run pytest`: 564 passed. New tests:
  - every language has a guide, at least three kinds of its own, and five topics for each level;
  - a German A2 prompt names the Goethe-Zertifikat A2;
  - the kinds of a level are taken in turn;
  - suggestions draw on the topics of the level's exam;
  - the prompt says what a reader of the level can read.
- A German A2 and B1 text were written once with the live model on the same topic:
  - A2: 129 words, 6.1 words a sentence, Perfekt only.
  - B1: 193 words, 12.9 words a sentence, with weil/dass/obwohl clauses and the Konjunktiv II.
  Both are a little under the exam figures, the direction asked for.
