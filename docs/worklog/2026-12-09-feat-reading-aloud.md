---
title: "feat: read a text aloud sentence by sentence"
date: 2026-12-09
branch: feat/reading-aloud
request-source: Claude Code, 2026-12-09
---

## Request

The first of the follow-ups left out of the reading PR (#32): hear a text read aloud. Marking the words of the learner's list in a text and comprehension questions follow in their own PRs.

## Changes

- A text's page has "Read aloud" next to the hint on tapping words. It reads the text one sentence after another with the voice the partner's lines use. On the desktop that is the local voice, or the browser's while it is being downloaded; on Android it is the phone's own voice.
- The sentence being read is marked and scrolled into view. The button becomes "Stop", and leaving the page stops the reading too.
- The order is kept in `useReadAloud` (`readAloud.ts`). It starts the next sentence when `useSpeech` says the one before has been said (`speaking` turns false). It does not wait on a timer.
- One new page text, `reading.readAloud`, in all 19 languages; "Stop" reuses `common.stop`.

## Verification

- `readAloud.test.ts` was run first without the code and failed. It checks the order, starting from a sentence, and stopping.
- Frontend `npm test` (320 passed) and `npm run build` passed.
- In a headless Chrome at 411×836, against the development servers: on a saved A2 text, "Read aloud" turned into "Stop", marked the second sentence, and some seconds later another sentence further on.
- Not checked: hearing it on the desktop and on a phone. Headless Chrome plays no sound, and on Android the next sentence starts when the phone's voice reports the one before as done.
