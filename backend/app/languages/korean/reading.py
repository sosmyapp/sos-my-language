"""What a Korean text to read is like at each level: like the reading texts of TOPIK of the level
(TOPIK I for levels 1 and 2, TOPIK II for 3 to 6, taken as A1 to C2), as its past papers show
them. A TOPIK text is short, at most about 500 characters; these are longer, so that a text is
worth reading, but keep the sentences, the grammar, and the words of the level. The kinds of
text and the topics are those of the papers."""

from ..base import ReadingLevel

READING_LEVELS = {
    "A1": ReadingLevel(
        "As in the reading texts of TOPIK I at level 1: 4 to 8 sentences, 100 to 200 characters. "
        "Sentences of 15 to 30 characters in -습니다/-ㅂ니다 (or -아요/-어요 in a message), with the "
        "basic particles; a clause with -고 at most. Only concrete words of daily life.",
        kinds=(
            "a notice or a poster",
            "a short text message",
            "a few sentences about oneself or one's day",
            "a short advert",
        ),
        topics=(
            "family",
            "school",
            "food",
            "the weather",
            "shopping",
            "hobbies",
            "the weekend",
            "birthdays",
        ),
    ),
    "A2": ReadingLevel(
        "As in the reading texts of TOPIK I at level 2: 200 to 400 characters. Sentences of 20 to 40 "
        "characters in -습니다, joined with -고, -아서/-어서, -는데, -(으)면, -(으)ㄹ 때, and 그래서, "
        "with -고 싶다, -아/어 보다, -아/어 주다, and short noun-modifying clauses. Everyday words, "
        "a few common Sino-Korean ones (박물관, 방학).",
        kinds=(
            "a short account of something that happened",
            "a simple paragraph that explains a thing",
            "a notice or a guide",
            "a short diary entry",
        ),
        topics=(
            "everyday experiences",
            "pets and animals",
            "travel",
            "Korean culture",
            "learning Korean",
            "seasons and holidays",
            "shops and services",
        ),
    ),
    "B1": ReadingLevel(
        "As in the reading texts of TOPIK II at level 3: 300 to 600 characters. The written style "
        "-다/-ㄴ다/-는다. Sentences of 30 to 50 characters, with -거나, -지만, -기 때문에, "
        "-(으)ㄴ/는 것, and -다고 하다. Words of general topics with more Sino-Korean nouns (정책, "
        "열량); a few new words the context makes clear.",
        kinds=(
            "a poster for an event",
            "a short informational text",
            "a personal essay",
            "a text about what a survey found",
        ),
        topics=(
            "events in the neighbourhood",
            "health and food",
            "jobs and careers",
            "the environment",
            "technology in daily life",
            "culture",
        ),
    ),
    "B2": ReadingLevel(
        "As in the reading texts of TOPIK II at level 4: 500 to 800 characters. The written style. "
        "Sentences of 50 to 80 characters with several clauses, nominalisation with -음/-기, -다면, "
        "반면, 또한, and the passive. Abstract Sino-Korean words (분류, 장기적) and some idiomatic "
        "verbs (앞장서다).",
        kinds=(
            "an explanatory text about science",
            "a short biography",
            "a text about money and saving",
            "a newspaper article",
            "an advice column",
        ),
        topics=(
            "science",
            "money and saving",
            "famous people",
            "society",
            "health",
            "education",
        ),
    ),
    "C1": ReadingLevel(
        "As in the reading texts of TOPIK II at level 5: 700 to 1000 characters. The written style. "
        "Sentences of 40 to 90 characters with long noun-modifying clauses, -다가, -(으)며, and "
        "hedged endings (-(으)ㄹ 것으로 보인다, -(으)ㄹ 수 있을 것이다). Dense abstract and specialist "
        "Sino-Korean words and idiomatic verbs (떠넘기다, 퇴색되다). The writer's stance, partly implied.",
        kinds=(
            "an editorial",
            "a book review",
            "a text on a social issue",
            "an academic text",
            "a passage of a novel",
        ),
        topics=(
            "public policy",
            "animals and ethics",
            "the economy",
            "culture and the arts",
            "psychology",
            "technology and society",
        ),
    ),
    "C2": ReadingLevel(
        "As in the hardest reading texts of TOPIK II, at level 6: 900 to 1200 characters. Any "
        "structure a skilled writer uses. Rare and subtle words, four-character idioms (사자성어), "
        "and what is meant without being said.",
        kinds=(
            "an academic text",
            "an editorial",
            "a passage of a novel",
            "a newspaper column",
        ),
        topics=(
            "philosophy",
            "society",
            "history",
            "literature",
            "science",
            "language",
        ),
    ),
}
