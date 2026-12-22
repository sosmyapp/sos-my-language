"""What is written in the DELE at each level (Expresión e interacción escritas).

Taken from the Instituto Cervantes's specifications of the exams A1 to C2. Only the form of the
tasks is taken, never a task itself. The exam gives one time for all the tasks of a level; the
minutes are shares of it. Where the learner hears a text first (B2, C1, and C2 Tarea 1), they read
it here, and the texts given are shorter than the exam's at the higher levels.
"""

from ..base import WritingLevel, WritingTask

WRITING_LEVELS = {
    "A1": WritingLevel(
        "DELE A1",
        "Words, phrases, and very short sentences about oneself and one's surroundings are enough.",
        (
            WritingTask(
                "Tarea 1",
                "A form about yourself",
                "A form to fill in, such as for a course, a library, or a gym. The points are its fields, five to "
                "seven: simple personal data first, then two or three questions to answer in a short sentence.",
                15, 25, 10,
            ),
            WritingTask(
                "Tarea 2",
                "A message",
                "A postcard, an email, or a short message to a friend or an office, with a greeting and a closing. "
                "Three or four points of simple information about oneself or an immediate need.",
                30, 40, 15,
            ),
        ),
    ),
    "A2": WritingLevel(
        "DELE A2",
        "Simple sentences joined with y, pero, porque, and cuando, with the past tenses for what happened.",
        (
            WritingTask(
                "Tarea 1",
                "An email",
                "An answer to an email, a note, or an invitation from someone the learner knows, about habits, "
                "tastes, work, studies, or home. The text given is that message, 35 to 45 words. Four points, with a "
                "greeting and a closing.",
                60, 70, 20,
                gives="text",
            ),
            WritingTask(
                "Tarea 2",
                "A story",
                "A short composition that tells about an everyday subject of the learner's life or about a person's "
                "life. Four or five points that ask what, when, with whom, and how it was.",
                70, 80, 25,
            ),
        ),
    ),
    "B1": WritingLevel(
        "DELE B1",
        "A simple, connected text that tells, describes, and gives an opinion, with the past tenses under fair "
        "control.",
        (
            WritingTask(
                "Tarea 1",
                "An email",
                "An answer to a message (an email, a forum, a letter). The text given is that message, 75 to 85 "
                "words. Five points: greet, react to it, tell or describe something, suggest or ask, say goodbye.",
                100, 120, 25,
                gives="text",
            ),
            WritingTask(
                "Tarea 2",
                "An opinion",
                "A composition, a diary entry, or a blog post that tells an experience and gives an opinion. The "
                "text given is a short item of news from a magazine or a blog, 40 to 50 words. Four or five points.",
                130, 150, 35,
                gives="text",
            ),
        ),
    ),
    "B2": WritingLevel(
        "DELE B2",
        "A clear, detailed, well-structured text with arguments, that keeps to the conventions of its kind.",
        (
            WritingTask(
                "Tarea 1",
                "A letter",
                "A formal or informal letter or email that takes up the main content of a piece of news, an "
                "announcement, or an offer and reacts to it. The text given is that piece, about 200 words in two "
                "or three paragraphs. Four points.",
                150, 180, 40,
                gives="text",
            ),
            WritingTask(
                "Tarea 2",
                "Explaining data",
                "An article for a newspaper or a blog that comments on figures: compares the most important ones, "
                "gives an opinion on them, and draws a conclusion. Four points.",
                150, 180, 40,
                gives="table",
            ),
        ),
    ),
    "C1": WritingLevel(
        "DELE C1",
        "A long, well-structured text that sets out main ideas, secondary ones, and details, argues, and keeps to "
        "the register and the conventions of its kind.",
        (
            WritingTask(
                "Tarea 1",
                "An essay",
                "A text that sums up a talk and gives the learner's reasoned view of its subject. The text given is "
                "the talk, 250 to 300 words in three paragraphs. Two points: sum up the main ideas, and argue.",
                220, 250, 40,
                gives="text",
            ),
            WritingTask(
                "Tarea 2",
                "A letter",
                "A formal letter that has to persuade: a complaint, an application for a grant, or a "
                "recommendation. The text given is the advert or the notice it answers, 60 to 90 words. Three or "
                "four points.",
                180, 220, 40,
                gives="text",
            ),
        ),
    ),
    "C2": WritingLevel(
        "DELE C2",
        "A text of a skilled writer, precise and nuanced, that brings sources together and suits its kind and "
        "register exactly.",
        (
            WritingTask(
                "Tarea 1",
                "An article",
                "A text of a given kind (an article, a report, a letter to the editor) that chooses and brings "
                "together information from different sources. The text given is three short sources of different "
                "kinds, 100 to 130 words each, one paragraph each, beginning with what it is.",
                400, 450, 70,
                gives="text",
            ),
            WritingTask(
                "Tarea 2",
                "Rewriting a text",
                "A poor text to rewrite in a better form, with its mistakes corrected and its words, punctuation, "
                "tone, and structure improved. The text given is a draft of a letter or a report, 150 to 180 words, "
                "with mistakes, poor words, and a wrong tone put in on purpose. No points.",
                150, 250, 35,
                gives="text",
            ),
            WritingTask(
                "Tarea 3",
                "Explaining data",
                "An article, a report, or a blog post that goes with figures: it interprets them and puts them in a "
                "wider context.",
                200, 250, 45,
                gives="table",
            ),
        ),
    ),
}
