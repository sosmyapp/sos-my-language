"""What a Korean text to read is like at each level: like the reading texts of TOPIK of the level
(TOPIK I for levels 1 and 2, TOPIK II for 3 to 6), as its past papers show them. NIIED links the
levels 1 to 6 to A1 to C2 (TOPIK-CEFR table, 2023), and its description of each level says how
many paragraphs a learner of it reads and of what kind. A TOPIK text is short, at most about 500 characters; these are longer, so that a text is
worth reading, but keep the sentences, the grammar, and the words of the level. The words and
the grammar are those of the TOPIK vocabulary lists published by NIIED: the beginner list
(levels 1 and 2: about 1560 words, 110 grammar items) and the intermediate one (levels 3 and 4:
about 2870 more words, 187 grammar items). The kinds of text and the topics are those of the
papers."""

from ..base import ReadingLevel

READING_LEVELS = {
    "A1": ReadingLevel(
        "As in the reading texts of TOPIK I at level 1: one short paragraph of 4 to 8 sentences, 100 "
        "to 200 characters, about oneself and daily life. "
        "Sentences of 15 to 30 characters in -습니다/-ㅂ니다 (or -아요/-어요 in a message), with the "
        "basic particles, the past -았/었-, -고 싶다, -(으)ㄹ 수 있다, and a clause with -고, -지만, "
        "or -아서/-어서 at most. Only concrete words of daily life from the TOPIK beginner list.",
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
        "As in the reading texts of TOPIK I at level 2: one or two short paragraphs of simple "
        "sentences, 200 to 400 characters, about personal and familiar things or what one does in "
        "public places. Sentences of 20 to 40 "
        "characters in -습니다, joined with -고, -아서/-어서, -는데, -(으)면, -(으)ㄹ 때, and 그래서, "
        "with -고 싶다, -아/어 보다, -아/어 주다, -(으)ㄴ 적이 있다, -기 전에, -(으)ㄴ 후에, -기로 하다, "
        "-게 되다, -(으)ㄴ/는 것 같다, and short noun-modifying clauses: the grammar of the TOPIK "
        "beginner list and nothing beyond it. Only the words of that list, about 1560: everyday "
        "words, a few common Sino-Korean ones (박물관, 방학).",
        kinds=(
            "a short account of something that happened",
            "a simple paragraph that explains a thing",
            "a notice about using a public place (a library, a post office, a hospital)",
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
        "As in the reading texts of TOPIK II at level 3: one or two paragraphs of varied sentences, "
        "300 to 600 characters, that explain facts about everyday or familiar social things. The "
        "written style "
        "-다/-ㄴ다/-는다. Sentences of 30 to 50 characters, with -거나, -지만, -기 때문에, "
        "-(으)ㄴ/는 것, -다고 하다, -다가, -자마자, -도록, -기 위해서, -는 편이다, -곤 하다, -아/어지다, "
        "and ~에 대해서: the easier grammar of the TOPIK intermediate list. The words of the beginner "
        "and intermediate lists, with more Sino-Korean nouns (정책, 열량); a few new words the "
        "context makes clear.",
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
        "As in the reading texts of TOPIK II at level 4: two or three paragraphs of complex "
        "sentences, 500 to 800 characters, on familiar abstract or social subjects, with details "
        "the reader has to infer. The written style. "
        "Sentences of 50 to 80 characters with several clauses, nominalisation with -음/-기, -다면, "
        "-(으)ㄴ/는 반면에, -(으)ㄹ 뿐만 아니라, ~에 의해서, ~을/를 통해서, -기 마련이다, -(으)므로, "
        "and the passive: the whole TOPIK intermediate list. Its words, about 4400 with the "
        "beginner list, and abstract Sino-Korean words (분류, 장기적) and some idiomatic verbs "
        "(앞장서다).",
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
        "As in the reading texts of TOPIK II at level 5: several paragraphs of complex, difficult "
        "sentences, 700 to 1000 characters, on unfamiliar abstract or social subjects, coherent "
        "and closely argued. The written style. "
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
        "As in the hardest reading texts of TOPIK II, at level 6: a long text of several "
        "paragraphs, 900 to 1200 characters, full of rhetoric and implied meaning. Any "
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
