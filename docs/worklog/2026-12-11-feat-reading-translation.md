---
title: "feat: translate, export, and read aloud a text to read as a video's sentences"
date: 2026-12-11
branch: feat/reading-translation
request-source: Claude Code chat session, 2026-12-11
---

## Request

On the Reading page:

- show the translation of each sentence under it, with a view like the video page's translation;
- export a text as Markdown or PDF (or print it), as a video's text can be exported. When the translation is included, the file has the whole text, the whole translation, each sentence with its translation, and the meanings of the words to learn;
- read a text aloud as a video's sentences are played (previous, play the sentence, next, play on), so that a pause keeps the place instead of starting again from the beginning.

## Changes

- **Translation**
  - `POST /api/readings/{id}/translations` translates a text's sentences into the feedback language. It works as the video route does: chunks and rounds, with the translations kept in `reading_translations` for each language, and the sentences left out counted.
  - The same request asks what each word to learn means in the text. The meanings are kept in `reading_word_meanings`. For a text translated before the words were asked for, only the missing meanings are asked for, in a request of their own.
  - The round loop is shared with the video route (`_fill`), and so are the texts of a translation (`translation.*` keys).
- **Reading page translation view**
  - A "Translation" toggle, as on a video's page, shows each sentence's translation under it in small grey text.
  - With the toggle on, the word buttons show their meanings.
  - It has the same translating, error and "Try again", and untranslated-count states as the video page.
- **Export** ("Export the text", not on Android)
  - A text can be saved as Markdown, saved as a PDF (desktop), or printed.
  - The parts are chosen with checkboxes: the words to learn, the text, and, once the translation is on the page, the whole translation and the sentence-by-sentence translation.
  - Exporting never sends anything to the LLM.
  - The Markdown helpers and the file name are shared with the video export (`markdown.ts`).
- **Read aloud**
  - `useReadAloud` now keeps a place and has "‹ Previous", "Play the sentence"/"Pause", "Next ›" and a "Play on" toggle, as on a video's page.
  - Pausing keeps the place. A text opened from a saved word starts at that word's sentence.
  - Tapping a sentence does not move the place, because tapping a word looks the word up.
- **Other**
  - The video's sentence-control texts were renamed to shared `play.*` keys.
  - New texts were added to every language file.
  - README and README.ko were updated: the Reading section, the feature list, and the privacy note that turning on a text's translation sends its sentences.

## Verification

- Backend: `cd backend && uv run pytest`, 572 passed. The new translation tests also passed over the Android bridge (`SOS_MY_LANGUAGE_PLAIN=1`).
- Frontend: `cd frontend && npm test`, 333 passed, and `npm run build` (type check).
- Desktop: `cd desktop && npm test` and `npx tsc --noEmit`.
- In the desktop app:
  - an English C2 text was translated into Korean, with all 13 sentences and 12 word meanings;
  - the translation, export, and read-aloud controls were checked by hand.
