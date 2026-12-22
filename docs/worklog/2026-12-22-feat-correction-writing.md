---
title: "feat: practise corrections in writing"
date: 2026-12-22
branch: feat/correction-writing
request-source: Claude Code chat, 2026-12-22
---

## Request

The third step of writing practice, after sentence patterns and conversations: practise the
corrections by writing, with the better sentence hidden so that it is not merely copied.

## Changes

- **Switch** on the Corrections page, shared with the other pages. It applies to the expressions;
  the sentences of videos are only said (dictation is a possible next step), so the switch is
  locked on their tab.
- **Hidden answer**: in writing the learner sees only the crossed-out sentence (and, for a
  pattern, the sentence asked for). The explanation often names the answer, so it is a hint shown
  on request. The answer is shown on request or once it was written right, and hidden again to
  write it once more. Where the explanation quotes the whole answer, that is blanked out too.
- **Checking** (`corrections.py`): letter by letter, without an LLM; only the mark at the very end
  may differ. Words that are not right are marked, and a label shows where words are missing,
  which names them once the answer is shown. After the answer is shown, a sentence that is right in another way can be counted
  by hand, as for speech that was misheard.
- **Counts** (`db.py`): a new `written` column, apart from `practiced`, in the three tables a
  correction can be in. A new wrong try at a pattern sentence resets both.
- Texts in all 19 languages; `README.md` and `README.ko.md`.

## Verification

- Backend tests, frontend tests, and the type check pass, with new tests for checking and marking,
  separate counts, the migration, the store, and the blanked explanation.
- Driven in headless Chrome on a copy of a database: a wrong try, showing the answer, writing it
  again from memory, and going back to speaking.
- Not verified: the Android app, and composing Korean in the field by hand.
