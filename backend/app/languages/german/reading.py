"""What a German text to read is like at each level: like the reading texts of the Goethe-Institut's
exams of the level, as their sample papers (Modellsätze) show them. The lengths are those of the
longest texts of a paper, the sentences those measured in them; the words those of the exam's
word list (about 650 at A1, 1300 at A2, 2400 at B1)."""

from ..base import ReadingLevel

READING_LEVELS = {
    "A1": ReadingLevel(
        "Like the reading texts of the Goethe-Zertifikat A1 (Start Deutsch 1): a short email, note, "
        "or notice. 50 to 90 words. Sentences of about 8 words, main clauses only, and now and then "
        "one with weil or dass. The present, the modal verbs (können, möchten, müssen), and the "
        "imperative; the Perfekt of a few common verbs at most. Only the words of the Goethe A1 word "
        "list, about 650: people, family, numbers and times, food, shopping, home, travel. Concrete "
        "facts a reader can act on: who, when, where, what to bring."
    ),
    "A2": ReadingLevel(
        "Like the reading texts of the Goethe-Zertifikat A2: a personal email or a short newspaper "
        "article about a person. 150 to 250 words. Sentences of about 10 words, rarely over 20: main "
        "clauses joined with und, aber, oder, denn, and simple weil, dass, wenn, and obwohl clauses, "
        "now and then a short relative clause. The present, the Perfekt, the Präteritum of sein, "
        "haben, and the modal verbs, and in a story the Präteritum of common verbs; the future with "
        "the present and a time. Only the words of the Goethe A2 word list, about 1300: everyday life, "
        "work and studying, food, free time, travel, health. Concrete events, told in order."
    ),
    "B1": ReadingLevel(
        "Like the reading texts of the Goethe-Zertifikat B1: a blog post, a newspaper report, "
        "readers' letters, or house rules. 200 to 350 words. Sentences of about 15 words, a few up "
        "to 30: clauses with dass, weil, wenn, als, ob, obwohl, damit, relative clauses, and "
        "infinitives with zu. All tenses, with the Plusquamperfekt, the passive in the present and "
        "the past, and the Konjunktiv II of würde, hätte, and könnte. The words of the Goethe B1 word "
        "list, about 2400: everyday life, work, and familiar news; a few less common words the "
        "context makes clear. Opinions are said plainly, with their reasons."
    ),
    "B2": ReadingLevel(
        "Like the reading texts of the Goethe-Zertifikat B2: a magazine or newspaper article, or "
        "people's posts in a forum. 300 to 450 words. Sentences of about 19 words, some up to 40: "
        "the passive with modal verbs, the Konjunktiv I in reported speech, participles as "
        "adjectives, and connectors such as dennoch, je ... desto, and sowohl ... als auch. Words of "
        "society, work, health, travel, and technology, and some everyday idioms (in den Sinn "
        "kommen). Opinions are weighed, and the reader has to follow who thinks what."
    ),
    "C1": ReadingLevel(
        "Like the reading texts of the Goethe-Zertifikat C1: an article from a magazine or a "
        "newspaper, or a personal account. 400 to 500 words. Sentences of about 21 words, some up to "
        "45, with nested clauses, extended attributes (die von mir so lange ersehnte Antwort), the "
        "nominal style, and the Konjunktiv I and II. Precise, varied words, terms of a field the "
        "context explains, and idiomatic and colloquial phrases (sich auf dem Laufenden halten, es "
        "hat zwischen uns geknistert). Feelings, attitudes, and what is meant without being said."
    ),
    "C2": ReadingLevel(
        "Like the reading texts of the Goethe-Zertifikat C2 (Großes Deutsches Sprachdiplom): an "
        "essay, a commentary, or literary prose. 450 to 600 words. Any structure a skilled writer "
        "uses. Rare and subtle words, wordplay, and the register of the kind of text."
    ),
}
