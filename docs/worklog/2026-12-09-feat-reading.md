---
title: "feat: read texts written at your level"
date: 2026-12-09
branch: feat/reading
request-source: Claude Code, 2026-12-09
---

## Request

Add reading practice. The app writes texts to read at the level the learner set. Each text is saved automatically so it can be read again. The topics vary, so the learner meets many different words. Tapping a word, or holding it on a phone, opens the word card and can save the word. Topics fitting each level are suggested, and the learner can also type their own. A saved word leads back to the text it came from. Comprehension questions, reading aloud, and marking the saved words in a text come in a later PR.

## Changes

- **Your level**: `PUT /api/settings` takes `level` (A1–C2, or empty). It is kept for each language being learned, under `level.<code>`. Settings has a "Your level" card. When the language changes, the level of the new language is loaded.
- **Readings** (`readings.py`, also on the bridge for Android):
  - `POST /api/readings` takes a topic (any language, up to 300 characters) and a level. The LLM writes the text, which is kept in `readings`, one row per sentence in `reading_sentences`.
  - `GET /api/readings` lists the texts newest first. `GET /api/readings/{id}` and `DELETE /api/readings/{id}` read and delete one, within the current language.
  - `POST /api/readings/suggestions` asks for five topics for a level. They come in the learner's own language, from varied areas of life, and leave out the last 30 topics read.
- **Variety**: the prompt describes what a text of each level is like: its length, sentences, tenses, and words. The kind of text is taken in turn from ten kinds, counted for each language: a story, a news article, an email, a dialogue, and so on.
- **Words to learn**: with each text the model returns 8–12 words of it worth learning at its level. Only those actually in the text are kept, each once. The words of the last ten texts are sent with the next request, to be avoided.
  - Considered: bundling a published word list for each level. Rejected because Oxford 3000/5000, English Vocabulary Profile, and the Goethe lists may not be copied. The openly published lists differ from language to language, and a frequency list does not match CEFR levels. A list for a language can still be added later under `languages/`.
- **Word → reading link**: `saved_words.reading_line` points to the sentence of a reading. Existing databases get the column at startup. `POST /api/words` takes `reading_line` and keeps it only when the sentence belongs to a reading of the current language and its text matches. Saved again without one, the word keeps its link. A deleted reading leaves its words without a link, as a deleted video does.
- **Pages**:
  - The **Reading** page (in the menu after Videos) has the level, the topic, "Write", and "Suggest topics"; a suggestion fills in the topic. Below it are the texts, each deleted with a second press.
  - A text's page lists "Words to learn" as buttons, which open the word card, and underlines them in the text (`findWords` in `words.ts` finds phrases too). Every word can be tapped or held, through `LookupText`.
  - The Words page links a word to its text. The text opens with that sentence marked and in view.
  - The new texts of the pages are in all 19 languages. Outside English and Korean they are AI translations.
- **Tidying** (separate commits): one list of levels (`LEVELS` in the settings store, also used by the videos). `lookUp` takes where a word is from as one object instead of a trailing `line`.

## Verification

- TDD: each test was run before its code and failed for the expected reason. New tests: `test_readings.py`, `test_word_reading.py`, the level tests in `test_settings.py`, `readings.test.ts`, the `findWords` tests in `words.test.ts`, and the reading line in `lookup.test.ts`.
- Backend `uv run pytest`: 555 passed, including all the request tests over the bridge as on Android. Frontend `npm test`: 317 passed. `npm run build` passed.
- Android: `./gradlew testDebugUnitTest lintDebug` passed.
- With a real model, on a temporary data folder (not `backend/data`):
  - Five B1 topics were suggested in Korean.
  - An English B1 text came out at 187 words with 12 words to learn, all of them in the text.
  - A German A1 text came out at 66 words, shorter than the 80–120 asked for, but in A1-level language.
- The built pages in a headless Chrome at 411×836 and 1100×800: the Settings level card, suggestions, a text with its words underlined, the word card from a word in the text, saving the word, the link on the Words page, and back to the text with the sentence marked.
- Not checked: the pages on a real phone, and an installed desktop app's database being updated.
