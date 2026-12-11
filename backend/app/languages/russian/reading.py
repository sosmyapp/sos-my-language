"""What a Russian text to read is like at each level: like the reading texts of the state test of
Russian as a foreign language (ТРКИ / TORFL) of the level, as its demo and sample tests show them.
The A1 and A2 tests have a story of about 400 words; these are shorter, as their other texts are.
The words are those of the test's lexical minimum (780 at A1, 1300 at A2, 2300 at B1). The kinds
of text and the topics are those of the tests."""

from ..base import ReadingLevel

READING_LEVELS = {
    "A1": ReadingLevel(
        "As in the reading texts of the ТРКИ elementary level (ТЭУ, A1): 80 to 200 words. Sentences "
        "of 5 to 12 words: the present, past, and future, both aspects of common verbs, and now and "
        "then a clause with когда, потому что, or который. No participles or gerunds. Only the words "
        "of the A1 lexical minimum, about 780.",
        kinds=(
            "notices and adverts",
            "a TV or radio programme",
            "a short story told in the first person",
            "a short letter",
        ),
        topics=(
            "family",
            "home",
            "the town",
            "food",
            "shopping",
            "studies",
            "free time",
            "birthdays and holidays",
        ),
    ),
    "A2": ReadingLevel(
        "As in the reading texts of the ТРКИ basic level (ТБУ, A2): 150 to 300 words. Sentences of 8 "
        "to 15 words, with который, чтобы, если, and когда clauses; a few short passive participles "
        "at most, and no active participles or gerunds. Only the words of the A2 lexical minimum, "
        "about 1300.",
        kinds=(
            "notices",
            "the plot of a film",
            "the story of a famous person's life",
            "a letter",
            "a short newspaper item",
        ),
        topics=(
            "famous people",
            "cinema and theatre",
            "travel",
            "studies",
            "everyday life",
            "Russian cities",
            "free time",
        ),
    ),
    "B1": ReadingLevel(
        "As in the reading texts of ТРКИ-1 (B1): 200 to 350 words. Sentences of 15 to 25 words, with "
        "active and passive participles and gerunds (не получив, собранную). The words of the B1 "
        "lexical minimum, about 2300, with a few words of the topic the context makes clear.",
        kinds=(
            "a text from a guidebook",
            "a short biography",
            "a popular-science text",
            "an encyclopedia text with a legend",
            "a newspaper article",
        ),
        topics=(
            "museums and culture",
            "famous scientists and artists",
            "the history of a city or a building",
            "nature",
            "health",
            "education",
        ),
    ),
    "B2": ReadingLevel(
        "As in the reading texts of ТРКИ-2 (B2), with the writer's own view: 300 to 500 words. "
        "Sentences of 20 to 35 words with several clauses and participle and gerund phrases. "
        "Evaluative and abstract words.",
        kinds=(
            "an essay on a town or a person",
            "a press report",
            "a passage of a story",
            "an opinion piece",
        ),
        topics=(
            "Russian cities and their history",
            "the environment",
            "science",
            "museums and art",
            "people and their lives",
            "society",
        ),
    ),
    "C1": ReadingLevel(
        "As in the reading texts of ТРКИ-3 (C1): 400 to 600 words. Long sentences of any structure, "
        "abstract, specialist, and official words, and what is implied.",
        kinds=(
            "a discussion between experts",
            "an interview",
            "an official text (a law, a regulation)",
            "a passage of classic prose",
        ),
        topics=(
            "personality and psychology",
            "ideas and philosophy",
            "law and the economy",
            "Russian literature",
            "society",
        ),
    ),
    "C2": ReadingLevel(
        "As in the reading texts of ТРКИ-4 (C2), unadapted: 500 to 700 words. Long periodic "
        "sentences, dense imagery, and colloquial, archaic, and rare words.",
        kinds=(
            "an essay on art",
            "a memoir",
            "a literary story",
            "a business article",
        ),
        topics=(
            "art and literature",
            "writers' lives",
            "business and the economy",
            "philosophy",
            "music",
        ),
    ),
}
