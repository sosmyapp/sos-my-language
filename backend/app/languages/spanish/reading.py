"""What a Spanish text to read is like at each level: like the reading texts of the Instituto
Cervantes' DELE of the level, as its specifications (especificaciones) and sample papers show
them. The lengths are those the specifications give the main texts of the reading paper,
shortened at C1 and C2, where they run to 750 and 900 words. The kinds of text and the topics
are those of the specifications and the papers."""

from ..base import ReadingLevel

READING_LEVELS = {
    "A1": ReadingLevel(
        "As in the reading texts of the DELE A1: 100 to 175 words. Short sentences of about 8 words, "
        "in the present, with ir a + infinitive, hay, and estar; and now and then a clause with "
        "porque or que. Only the most common words of personal life.",
        kinds=(
            "a postcard or a short email",
            "short notes, signs, and notices",
            "short adverts",
            "a page of practical information (a timetable, a programme)",
        ),
        topics=(
            "oneself and one's family",
            "home",
            "daily routine",
            "food",
            "shopping",
            "free time",
            "the town",
            "travel",
        ),
    ),
    "A2": ReadingLevel(
        "As in the reading texts of the DELE A2: 200 to 300 words. Sentences of about 10 words, "
        "joined with y, pero, porque, cuando, and que. The present, the pretérito perfecto, the "
        "pretérito indefinido, and the imperfecto of common verbs; no subjunctive. Everyday words. "
        "Concrete, predictable information.",
        kinds=(
            "a personal letter or email",
            "short adverts and notices",
            "a recipe or a job offer",
            "a short biography",
            "a diary or blog entry",
            "a short news item",
        ),
        topics=(
            "daily life",
            "work and studies",
            "holidays and travel",
            "food and cooking",
            "housing",
            "health",
            "free time and culture",
            "shopping",
        ),
    ),
    "B1": ReadingLevel(
        "As in the reading texts of the DELE B1: 300 to 450 words. Sentences of about 15 words, a "
        "few up to 35, with relative, temporal, and causal clauses. All indicative tenses, the "
        "conditional, the pluscuamperfecto, the passive with se, and the subjunctive after common "
        "expressions (quiero que, para que, aunque, cuando + subjunctive). Words of familiar topics, "
        "a few less common ones the context makes clear, and a few common idioms.",
        kinds=(
            "an informative article",
            "an anecdote",
            "practical information from a travel guide",
            "a short biography",
            "advice or instructions",
            "a letter to the editor",
        ),
        topics=(
            "travel and tourism",
            "history and traditions",
            "family and celebrations",
            "work",
            "education",
            "health",
            "media and technology",
            "culture",
        ),
    ),
    "B2": ReadingLevel(
        "As in the reading texts of the DELE B2: 350 to 450 words. Sentences of about 20 words, some "
        "much longer, with the subjunctive in all its common uses, the imperfect subjunctive in "
        "conditions (si tuviera), the passive with se, and connectors such as sin embargo, por lo "
        "tanto, and a pesar de que. Common idioms. The writer's feelings and views, partly implied.",
        kinds=(
            "a complex informative article",
            "the views of four people on one subject",
            "an opinion piece",
            "a news story",
            "a letter to the editor",
            "a biography or a historical text",
        ),
        topics=(
            "society",
            "work and the economy",
            "science and technology",
            "the environment",
            "culture and the arts",
            "education",
            "health",
            "communication",
        ),
    ),
    "C1": ReadingLevel(
        "As in the reading texts of the DELE C1: 400 to 600 words. Long, complex sentences of 30 to "
        "60 words with all tenses and moods, nominalisation, and a formal register. Precise, "
        "abstract, and specialist words, idioms, and what is implied.",
        kinds=(
            "the rules of a contest or the terms of a service",
            "a press or literary text",
            "an essay with an implied opinion",
            "a specialised article",
            "short reviews of books",
        ),
        topics=(
            "science and technology",
            "culture and the arts",
            "society",
            "the economy",
            "language and communication",
            "psychology",
            "education",
        ),
    ),
    "C2": ReadingLevel(
        "As in the reading texts of the DELE C2: 450 to 650 words. Any structure a skilled writer "
        "uses. Rare and subtle words, wordplay, colloquial and cultured registers, and implicit "
        "meaning.",
        kinds=(
            "an essay",
            "a literary or specialised text",
            "academic abstracts",
            "a passage of literary prose",
            "a biography of a cultural figure",
        ),
        topics=(
            "literature",
            "language",
            "philosophy",
            "art",
            "history",
            "science and society",
        ),
    ),
}
