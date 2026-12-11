---
title: "feat: level the sentence patterns by the official grammar lists behind each language's exam"
date: 2026-12-11
branch: feat/patterns-by-exam
request-source: Claude Code chat, 2026-12-11
---

## Request

After aligning the conversation topics and the level of the conversation with each language's exam, align the sentence patterns too, level by level, so that patterns, conversations, and a later mock exam agree. Work from first-hand, official sources.

## Changes

Each language's 100 patterns were checked against the official grammar list behind its exam. A pattern is placed at the level where that list first names the grammar it needs. A pattern the list does not name, or on which official sources disagree, keeps its level. Ids are kept, so saved progress is kept. The levels now hold different numbers of patterns.

- **English** (16 moved): the English Grammar Profile, checked against the grammar inventories of the A2 Key and B1 Preliminary handbooks and the Young Learners' grammar and structures list. For example, the passive, relative clauses, might, and question tags move to A2; should have, the third conditional, and the modal passive to B1; inversion with never and no sooner, and participle clauses, to B2; it-clefts to C2.
  - `wish` stays at B2, because its formula includes the past perfect, which the profile puts at B2.
  - Where the children's lists (Starters, Movers) put a structure lower than the profile, the pattern keeps its level.
- **German** (23 moved): the grammar inventories of the Goethe-Zertifikat A1 and A2 Prüfungsziele, the Goethe Wortlisten A1 to B1, and the structures of the Deutsch-Test für Zuwanderer.
  - For example, `würde gern` and `sollen` move to A1, and the passive to A2.
  - Futur I, `als` in the past, and the zu-infinitive move to B1. So do `je … desto`, `nicht nur … sondern auch`, `lassen`, `hätte … sollen/können`, `als ob`, and `Sollten Sie …`.
  - There is no official inventory above B1, so nothing moved above B1. `solange / sofern` stays at B2, because only `solange` is listed. The passive's example is now in the present tense, as the A2 inventory gives it.
- **Spanish** (43 moved): the Plan Curricular of the Instituto Cervantes, Gramática and Funciones inventories.
  - For example, `ir a`, `tener que`, `estar + gerundio`, the imperative, and the pretérito perfecto move to A2, as the PCIC first lists them there. `porque`, `para`, and `que` move to A1.
  - The conditional (`deberías`, `podría`) moves to B1, and the imperfect subjunctive to B2.
  - `aunque` + subjunctive, `ya que`, and `por mucho que` move down to B2.
  - Two examples were made to fit their new level: the reflexive at A1 and `me sorprende que` at B1.
- **Russian** (21 moved): the state standards and requirements of ТЭУ to ТРКИ-3, as the testing centre of Moscow State University publishes them.
  - For example, `потому что`, `поэтому`, `который`, `чтобы`, and the perfective future move to A1.
  - The conditional mood, gerunds, and participles move to B1.
  - The ТРКИ-3 standard names no constructions, and no ТРКИ-4 standard could be read, so C1 and C2 rest on the lower standards.
- **Korean** (34 moved): the grade list of the International Standard Curriculum of Korean (National Institute of Korean Language, 2020 revision), with 1급–6급 read as A1–C2.
  - For example, -어서, -지만, -(으)니까, and -(으)려고 move to A1.
  - -는 것 같다, -게 되다, -기 때문에, and the noun modifiers move to A2.
  - -곤 하다, -더라고요, and -을 만하다 move to C1, and -거니와 moves to B2.
- Each `patterns.py` names its source. README and README.ko say how the levels are set.

## Verification

- Every move was checked against the source's own entry, as the research reports quote it.
- Before moving a pattern, its formula and example were read, so that a move does not rest on only part of the pattern.
- `cd backend && uv run pytest`: 597 passed, including the run over the Android bridge. One test asserted the old level of `should-have` and now checks the new one.
