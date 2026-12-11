"""What a German text to read is like at each level: like the reading texts of the Goethe-Institut's
exams of the level, as their sample papers (Modellsätze) show them. The lengths are those of the
longest texts of a paper, the sentences those measured in them; the words those of the exam's
word list (about 650 at A1, 1300 at A2, 2400 at B1), whose example sentences have about 5, 6,
and 7 words. The kinds of text are those of the papers; the topics those of the papers, and at
A1 those of the A1 list's inventory of topics."""

from ..base import ReadingLevel

READING_LEVELS = {
    "A1": ReadingLevel(
        "As in the reading texts of the Goethe-Zertifikat A1 (Start Deutsch 1): 50 to 90 words. "
        "Statements, questions, and requests of 5 to 10 words, main clauses only, and now and then "
        "one with weil or dass. The present, the modal verbs (können, möchten, müssen), and the "
        "imperative; the Perfekt of a few common verbs at most. Only the words of the Goethe A1 word list, about 650. Concrete facts "
        "a reader can act on: who, when, where, what to bring.",
        kinds=(
            "a short email to a friend",
            "an invitation",
            "a notice with information (at a school, a station, a shop)",
            "a short advert",
            "a page of a website with information",
        ),
        topics=(
            "oneself, one's family, and one's day",
            "home and moving house",
            "the weather, plants, and animals",
            "travel and transport",
            "food, drink, and restaurants",
            "shopping and clothes",
            "the post office, the bank, and the telephone",
            "school and learning languages",
            "work and holidays",
            "free time, sport, and the internet",
        ),
    ),
    "A2": ReadingLevel(
        "As in the reading texts of the Goethe-Zertifikat A2: 150 to 250 words. Sentences of about "
        "10 words, rarely over 20: main clauses joined with und, aber, oder, denn, and simple weil, "
        "dass, wenn, and obwohl clauses, now and then a short relative clause. The present, the "
        "Perfekt, the Präteritum of sein, haben, and the modal verbs, and in a story the Präteritum "
        "of common verbs; the future with the present and a time. Only the words of the Goethe A2 "
        "word list, about 1300. Concrete events, told in order.",
        kinds=(
            "a personal email to a friend",
            "a short newspaper article about a person",
            "an information board or guide (a department store, opening hours, a programme)",
            "short adverts of places and services",
            "a short blog post about a trip",
        ),
        topics=(
            "work and careers",
            "studying abroad",
            "living together and moving house",
            "restaurants and cooking",
            "celebrations and invitations",
            "shopping and services",
            "trips and holidays",
            "health and sport",
        ),
    ),
    "B1": ReadingLevel(
        "As in the reading texts of the Goethe-Zertifikat B1: 200 to 350 words. Sentences of about "
        "15 words, a few up to 30: clauses with dass, weil, wenn, als, ob, obwohl, damit, relative "
        "clauses, and infinitives with zu. All tenses, with the Plusquamperfekt, the passive in the "
        "present and the past, and the Konjunktiv II of würde, hätte, and könnte. The words of the "
        "Goethe B1 word list, about 2400; a few less common words the context makes clear. Opinions "
        "are said plainly, with their reasons.",
        kinds=(
            "a personal blog post about something that happened",
            "a newspaper report",
            "readers' comments on a question",
            "adverts and offers",
            "house rules or instructions",
            "an article from a brochure",
        ),
        topics=(
            "everyday mishaps and luck",
            "the environment and energy",
            "tourism and excursions",
            "learning languages and further education",
            "media and video games",
            "work and applying for a job",
            "living together and rules",
            "health and food",
        ),
    ),
    "B2": ReadingLevel(
        "As in the reading texts of the Goethe-Zertifikat B2: 300 to 450 words. Sentences of about "
        "19 words, some up to 40: the passive with modal verbs, the Konjunktiv I in reported speech, "
        "participles as adjectives, and connectors such as dennoch, je ... desto, and sowohl ... als "
        "auch. Some everyday idioms (in den Sinn kommen). Opinions are weighed, and the reader has to "
        "follow who thinks what.",
        kinds=(
            "posts by several people in a forum on one question",
            "a magazine article about the history of something",
            "a newspaper article with the views of experts",
            "short opinions of several readers on a way of life",
            "rules or regulations of an institution",
        ),
        topics=(
            "ways of life and consumption",
            "the history and future of travel",
            "health and the internet",
            "new ways of working",
            "studying at university",
            "society and changing values",
            "technology in everyday life",
            "the environment and sustainability",
        ),
    ),
    "C1": ReadingLevel(
        "As in the reading texts of the Goethe-Zertifikat C1: 400 to 500 words. Sentences of about "
        "21 words, some up to 45, with nested clauses, extended attributes (die von mir so lange "
        "ersehnte Antwort), the nominal style, and the Konjunktiv I and II. Precise, varied words, "
        "terms of a field the context explains, and idiomatic and colloquial phrases (sich auf dem "
        "Laufenden halten, es hat zwischen uns geknistert). Feelings, attitudes, and what is meant "
        "without being said.",
        kinds=(
            "a magazine portrait of someone's work",
            "personal accounts of several people of one experience",
            "a popular-science article",
            "a newspaper commentary",
            "an essay",
        ),
        topics=(
            "careers and working life",
            "love and relationships",
            "science and research",
            "education and reading",
            "communication and the media",
            "psychology and behaviour",
            "the economy and markets",
            "culture and the arts",
        ),
    ),
    "C2": ReadingLevel(
        "As in the reading texts of the Goethe-Zertifikat C2 (Großes Deutsches Sprachdiplom): 450 to "
        "600 words. Any structure a skilled writer uses. Rare and subtle words, wordplay, and the "
        "register of the kind of text.",
        kinds=(
            "an essay",
            "a commentary",
            "a passage of literary prose",
            "a review of a book or a play",
            "a lecture",
        ),
        topics=(
            "language and thought",
            "philosophy and ethics",
            "literature and art",
            "history and memory",
            "science and society",
            "politics and public life",
        ),
    ),
}
