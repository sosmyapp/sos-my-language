"""What an English text to read is like at each level: like the reading texts of Cambridge
English's exams of the level, as their handbooks' sample papers show them. The lengths are those
of the main texts of a paper, shortened a little at B2 and above, where a paper's texts run to
600 words and more; the words at A2 and B1 those of the exams' vocabulary lists. The kinds of
text and the topics are those of the papers."""

from ..base import ReadingLevel

READING_LEVELS = {
    "A1": ReadingLevel(
        "As in the reading texts of Cambridge English A1 Movers: 60 to 120 words. Sentences of 5 to "
        "12 words: the present and past simple, comparatives, and now and then a clause with when, "
        "because, or which. Only the most common concrete words. No idioms.",
        kinds=(
            "a short factual text about an animal or a place",
            "a short story",
            "a message or a note",
            "a short dialogue",
        ),
        topics=(
            "animals",
            "family and friends",
            "school",
            "food and drink",
            "home",
            "hobbies and toys",
            "the weather",
            "places in town",
        ),
    ),
    "A2": ReadingLevel(
        "As in the reading texts of Cambridge English A2 Key: 120 to 250 words. Sentences of 8 to 15 "
        "words: the past simple, the present perfect, going to, simple relative clauses, and when, "
        "while, as soon as. Only the words of the A2 Key vocabulary list. No idioms.",
        kinds=(
            "an email to a friend",
            "a short blog post",
            "a magazine article about a person",
            "a short factual text",
            "notices and messages",
        ),
        topics=(
            "family and friends",
            "hobbies and leisure",
            "sport",
            "travel and holidays",
            "food and drink",
            "school and studying",
            "shopping",
            "work and jobs",
        ),
    ),
    "B1": ReadingLevel(
        "As in the reading texts of Cambridge English B1 Preliminary: 200 to 350 words. Sentences of "
        "12 to 25 words: used to and would for the past, the past perfect, the passive, first and "
        "second conditionals, relative clauses. The words of the B1 Preliminary vocabulary list, "
        "mostly concrete, with a few common phrasal verbs and informal phrases (be into, take up).",
        kinds=(
            "a magazine interview",
            "a first-person story",
            "short descriptions of places to visit",
            "a review",
            "a blog post",
            "a short encyclopedia text",
        ),
        topics=(
            "travel and places",
            "sport and hobbies",
            "entertainment and media",
            "education",
            "the natural world",
            "technology",
            "work",
            "health",
        ),
    ),
    "B2": ReadingLevel(
        "As in the reading texts of Cambridge English B2 First: 350 to 500 words. Sentences of 15 to "
        "30 words: all tenses, participle clauses, reported speech, and fronting for emphasis. "
        "Mostly concrete words with some abstract ones, and clear idioms (taken aback, hold your own).",
        kinds=(
            "a magazine feature",
            "an interview",
            "an extract of an autobiography",
            "a newspaper article",
            "short texts by several people on one subject",
        ),
        topics=(
            "the arts and performance",
            "science and discovery",
            "work and careers",
            "sport and challenges",
            "the environment",
            "technology",
            "travel and adventure",
            "lifestyle",
        ),
    ),
    "C1": ReadingLevel(
        "As in the reading texts of Cambridge English C1 Advanced: 400 to 550 words. Long sentences "
        "of 25 to 45 words, with embedded clauses, asides, cleft and concessive structures, and "
        "nominalisation. Abstract and academic words (corroborate, serendipity) and idioms (run out "
        "of steam). Stance and implied meaning.",
        kinds=(
            "a review of two books",
            "short opinion pieces by several experts on one question",
            "a magazine feature",
            "an article by an expert",
            "an essay",
        ),
        topics=(
            "psychology",
            "science and research",
            "culture and the arts",
            "education",
            "technology and society",
            "work",
            "history",
            "the environment",
        ),
    ),
    "C2": ReadingLevel(
        "As in the reading texts of Cambridge English C2 Proficiency: 450 to 600 words. Any structure "
        "a skilled writer uses, free indirect speech and irony among them. Literary and rare words "
        "(anodyne, derisively), and idioms.",
        kinds=(
            "an extract of a novel",
            "the introduction to a book",
            "an article on research",
            "an opinion article in sections",
            "an extract of a biography",
        ),
        topics=(
            "literature",
            "art",
            "archaeology and history",
            "everyday life looked at closely",
            "science",
            "media and journalism",
        ),
    ),
}
