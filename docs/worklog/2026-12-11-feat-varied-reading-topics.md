---
title: "feat: suggest varied topics to read about, from the exam's areas or from any area, and write on a topic left to chance"
date: 2026-12-11
branch: feat/varied-reading-topics
request-source: Claude Code chat session, 2026-12-11
---

## Request

On the Reading page, "Suggest topics" kept giving much the same topics (family weekends, hobbies, school subjects, food). Make the suggestions varied. Also add a way to read about random topics that have nothing to do with the exam, so that a wide vocabulary grows naturally, besides the topics for the exam.

## Changes

- **Why the topics were alike**:
  - Every request named the same list of the level's areas, and the model picked the most obvious of them.
  - Topics suggested a moment ago were not excluded, only those written about.
  - Nothing asked for concrete topics, so most were general and about the learner ("my favourite …").
- **Areas and angles at random** (`readings.py`): each request takes five areas at random, each with an angle taken at random from `ANGLES`, and asks for one topic per line. The angles are a person, a place, an event, a surprising fact, how something works, a question people disagree about, a short story, the past, life elsewhere, and a practical problem. The prompt asks for concrete topics (a particular person, place, event, or thing) and at most one about the learner's own life.
- **Not the ones just shown**: the page sends the topics it suggested while the app is open (the newest 40, `shown`), and the model is told to suggest others.
- **Beyond the exam**: `scope` is "exam" (the level's areas from the exam's reading texts, as before) or "any" (`ANY_AREAS`, 46 areas of life and knowledge, such as animals, space, history, inventions, and music). The level still sets how hard the text is.
- **Page**: "Exam topics / Any topic" next to "Suggest topics", and "Write on any topic", which takes a topic from any area at random and writes the text at once. Texts in every language of the pages; README and README.ko describe them.

## Verification

- `cd backend && uv run pytest`: 600 passed. New tests:
  - five of the level's areas are named, each with an angle;
  - the areas change from one request to the next;
  - "any" takes its areas from `ANY_AREAS` and does not mention the exam;
  - the topics just shown are passed on.
- `cd frontend && npm test`: 347 passed; `npm run build` succeeded. New tests:
  - the topics shown are sent with the next request, with the scope;
  - "Write on any topic" asks for topics from any area and writes on one.
- With the real model, in a temporary data folder, English A2, six requests with the learner's language set to Korean:
  - three under "Exam topics" gave, for example, the unexpected origin of French fries, a library with cats in Tokyo, a day on a space station, the Portobello Road market, and how a plane flies;
  - three under "Any topic" gave, for example, how bees make honey, life in a Mongolian ger, the night the Titanic hit the iceberg, and children's way to school in a Kenyan village;
  - none repeated.
