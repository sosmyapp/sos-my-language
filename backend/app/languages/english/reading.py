"""What an English text to read is like at each level: like the reading texts of Cambridge
English's exams of the level, as their handbooks' sample papers show them. The lengths are those
of the main texts of a paper, shortened a little at B2 and above, where a paper's texts run to
600 words and more; the words at A2 and B1 those of the exams' vocabulary lists."""

from ..base import ReadingLevel

READING_LEVELS = {
    "A1": ReadingLevel(
        "Like the reading texts of Cambridge English A1 Movers: a short factual text, message, or "
        "story. 60 to 120 words. Sentences of 5 to 12 words: the present and past simple, "
        "comparatives, and now and then a clause with when, because, or which. Only the most common "
        "concrete words of family, home, school, food, animals, and places. No idioms."
    ),
    "A2": ReadingLevel(
        "Like the reading texts of Cambridge English A2 Key: an email, a short blog post, or a "
        "magazine article about a person. 120 to 250 words. Sentences of 8 to 15 words: the past "
        "simple, the present perfect, going to, simple relative clauses, and when, while, as soon "
        "as. Only the words of the A2 Key vocabulary list: everyday life, family, hobbies, jobs, "
        "travel. No idioms."
    ),
    "B1": ReadingLevel(
        "Like the reading texts of Cambridge English B1 Preliminary: a magazine interview, a "
        "first-person story, a review, or a blog post. 200 to 350 words. Sentences of 12 to 25 "
        "words: used to and would for the past, the past perfect, the passive, first and second "
        "conditionals, relative clauses. The words of the B1 Preliminary vocabulary list, mostly "
        "concrete, with a few common phrasal verbs and informal phrases (be into, take up)."
    ),
    "B2": ReadingLevel(
        "Like the reading texts of Cambridge English B2 First: a magazine or newspaper feature, an "
        "interview, or an extract of an autobiography. 350 to 500 words. Sentences of 15 to 30 "
        "words: all tenses, participle clauses, reported speech, and fronting for emphasis. Mostly "
        "concrete words with some abstract ones, and clear idioms (taken aback, hold your own)."
    ),
    "C1": ReadingLevel(
        "Like the reading texts of Cambridge English C1 Advanced: a review, a magazine feature, or "
        "an opinion piece. 400 to 550 words. Long sentences of 25 to 45 words, with embedded clauses, "
        "asides, cleft and concessive structures, and nominalisation. Abstract and academic words "
        "(corroborate, serendipity) and idioms (run out of steam). Stance and implied meaning."
    ),
    "C2": ReadingLevel(
        "Like the reading texts of Cambridge English C2 Proficiency: a novel extract, a newspaper "
        "feature, or an essay. 450 to 600 words. Any structure a skilled writer uses, free indirect "
        "speech and irony among them. Literary and rare words (anodyne, derisively), and idioms."
    ),
}
