"""What a Russian text to read is like at each level: like the reading texts of the state test of
Russian as a foreign language (ТРКИ / TORFL) of the level, as its demo and sample tests show them.
The A1 and A2 tests have a story of about 400 words; these are shorter, as their other texts are.
The words are those of the test's lexical minimum (780 at A1, 1300 at A2, 2300 at B1)."""

from ..base import ReadingLevel

READING_LEVELS = {
    "A1": ReadingLevel(
        "Like the reading texts of the ТРКИ elementary level (ТЭУ, A1): notices, a TV listing, and "
        "a simple story told in the first person. 80 to 200 words. Sentences of 5 to 12 words: the "
        "present, past, and future, both aspects of common verbs, and now and then a clause with "
        "когда, потому что, or который. No participles or gerunds. Only the words of the A1 lexical "
        "minimum, about 780: family, home, food, times, the town."
    ),
    "A2": ReadingLevel(
        "Like the reading texts of the ТРКИ basic level (ТБУ, A2): a notice, the plot of a film, or "
        "the story of a person's life. 150 to 300 words. Sentences of 8 to 15 words, with который, "
        "чтобы, если, and когда clauses; a few short passive participles at most, and no active "
        "participles or gerunds. Only the words of the A2 lexical minimum, about 1300: everyday life, "
        "work and studies, free time, travel, culture."
    ),
    "B1": ReadingLevel(
        "Like the reading texts of ТРКИ-1 (B1): a text from a guidebook, a short biography, or a "
        "popular-science text. 200 to 350 words. Sentences of 15 to 25 words, with active and "
        "passive participles and gerunds (не получив, собранную). The words of the B1 lexical "
        "minimum, about 2300, with a few words of the topic the context makes clear."
    ),
    "B2": ReadingLevel(
        "Like the reading texts of ТРКИ-2 (B2): an essay, a press report, or a passage of a story, "
        "with the writer's own view. 300 to 500 words. Sentences of 20 to 35 words with several "
        "clauses and participle and gerund phrases. Evaluative and abstract words."
    ),
    "C1": ReadingLevel(
        "Like the reading texts of ТРКИ-3 (C1): a discussion between experts, an interview, an "
        "official text, or classic literary prose. 400 to 600 words. Long sentences of any structure, "
        "abstract, specialist, and official words, and what is implied."
    ),
    "C2": ReadingLevel(
        "Like the reading texts of ТРКИ-4 (C2): unadapted essays, memoirs, and literary prose on "
        "any subject. 500 to 700 words. Long periodic sentences, dense imagery, and colloquial, "
        "archaic, and rare words."
    ),
}
