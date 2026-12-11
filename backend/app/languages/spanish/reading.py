"""What a Spanish text to read is like at each level: like the reading texts of the Instituto
Cervantes' DELE of the level, as its specifications (especificaciones) and sample papers show
them. The lengths are those the specifications give the main texts of the reading paper,
shortened at C1 and C2, where they run to 750 and 900 words."""

from ..base import ReadingLevel

READING_LEVELS = {
    "A1": ReadingLevel(
        "Like the reading texts of the DELE A1: a postcard or a short email, or a notice or an "
        "advert. 100 to 175 words. Short sentences of about 8 words, in the present, with ir a + "
        "infinitive, hay, and estar; and now and then a clause with porque or que. Only the most "
        "common words of personal life: family, home, food, times, shopping, the town."
    ),
    "A2": ReadingLevel(
        "Like the reading texts of the DELE A2: a personal letter or email, a very short and simple "
        "magazine article, a blog post, or a short story. 200 to 300 words. Sentences of about 10 "
        "words, joined with y, pero, porque, cuando, and que. The present, the pretérito perfecto, "
        "the pretérito indefinido, and the imperfecto of common verbs; no subjunctive. Everyday words "
        "of work, studies, free time, travel, and health. Concrete, predictable information."
    ),
    "B1": ReadingLevel(
        "Like the reading texts of the DELE B1: an informative text, a travel guide, an anecdote, "
        "news, a biography, or a letter to the editor. 300 to 450 words. Sentences of about 15 "
        "words, with relative, temporal, and causal clauses. All indicative tenses, the conditional, "
        "the pluscuamperfecto, and the present subjunctive after common expressions (quiero que, es "
        "importante que, cuando + subjunctive). Words of familiar topics, a few less common ones the "
        "context makes clear."
    ),
    "B2": ReadingLevel(
        "Like the reading texts of the DELE B2: a complex informative text, people's opinions on "
        "one subject, an opinion piece, news, or a biography. 350 to 450 words. Sentences of about "
        "20 words, some much longer, with the subjunctive in all its common uses, the imperfect "
        "subjunctive in conditions (si tuviera), the passive with se, and connectors such as sin "
        "embargo, por lo tanto, and a pesar de que. Words of society, work, culture, and the "
        "environment, and common idioms. The writer's feelings and views, partly implied."
    ),
    "C1": ReadingLevel(
        "Like the reading texts of the DELE C1: a formal or specialised text, an essay, a "
        "literary or academic text, or people's reviews and opinions. 400 to 600 words. Long, "
        "complex sentences with all tenses and moods, nominalisation, and a formal register. "
        "Precise, abstract, and specialist words, idioms, and what is implied."
    ),
    "C2": ReadingLevel(
        "Like the reading texts of the DELE C2: literary prose, an academic or specialised text, "
        "or an essay, with its style and implicit meaning. 450 to 650 words. Any structure a skilled "
        "writer uses. Rare and subtle words, wordplay, colloquial and cultured registers."
    ),
}
