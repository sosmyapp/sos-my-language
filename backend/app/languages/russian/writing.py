"""What is written in the ТРКИ at each level (субтест «Письмо»).

Taken from the published demonstration and typical tests of ТЭУ (A1) to ТРКИ-4 (C2). Only the form
of the tasks is taken, never a task itself. Up to B1 the exam asks for a number of sentences, not
words: the guides keep that number, and the lengths in words are the app's own for so many
sentences of the level. Up to B1 it also gives one time for all its tasks; the minutes are shares
of it. The texts given are shorter than the exam's, and the one heard at C2 is read here.
"""

from ..base import WritingLevel, WritingTask

WRITING_LEVELS = {
    "A1": WritingLevel(
        "ТЭУ (элементарный уровень, A1)",
        "Short, simple sentences with the most common words.",
        (
            WritingTask(
                "Задание 1",
                "A letter",
                "A letter to a Russian pen friend the learner wants to get to know: about oneself, one's studies or "
                "work, languages, and free time, or another everyday subject. Five or six points, the last to ask "
                "the friend questions. The instructions say to write at least 20 sentences, 5 of them questions.",
                80, None, 30,
            ),
        ),
    ),
    "A2": WritingLevel(
        "ТБУ (базовый уровень, A2)",
        "Simple connected sentences about everyday things, with the verbs of motion and aspects in common use.",
        (
            WritingTask(
                "Задание 1",
                "Retelling a text",
                "A letter to a friend that tells them the story the learner has read. The text given is a simple "
                "story about a person and a decision, 150 to 200 words. Five or six points, each a question on it.",
                60, None, 25,
                gives="text",
            ),
            WritingTask(
                "Задание 2",
                "A letter",
                "A letter about oneself or an everyday subject to someone in Russia. Six points, each a question to "
                "help. The instructions say to write at least 14 sentences.",
                70, None, 25,
            ),
        ),
    ),
    "B1": WritingLevel(
        "ТРКИ-1 (первый сертификационный уровень, B1)",
        "A connected text that tells, describes, and explains, with complex sentences.",
        (
            WritingTask(
                "Задание 1",
                "Answers about a text",
                "Written answers to questions on a text, in connected sentences. The text given is an article on "
                "a subject of general interest, 200 to 250 words. Four points, each a question: three on what the "
                "text says, the last on the learner's own view.",
                80, None, 30,
                gives="text",
            ),
            WritingTask(
                "Задание 2",
                "A letter",
                "A letter to a friend about something the learner did or saw a short time ago. Six or seven points, "
                "each a question. The instructions say to write at least 20 sentences.",
                120, None, 30,
            ),
        ),
    ),
    "B2": WritingLevel(
        "ТРКИ-2 (второй сертификационный уровень, B2)",
        "A text that carries out its purpose (recommends, asks, characterises) in the form and the style of its "
        "kind: friendly, or official and businesslike.",
        (
            WritingTask(
                "Задание 1",
                "A letter recommending something",
                "A letter to a friend that recommends two or three offers with enough information to choose. The "
                "text given is four short adverts, one paragraph each, 20 to 30 words.",
                50, 70, 20,
                gives="text",
            ),
            WritingTask(
                "Задание 2",
                "An official letter",
                "An official, businesslike letter or note, such as a request with reasons or an explanation to an "
                "office. One or two points.",
                50, 70, 15,
            ),
            WritingTask(
                "Задание 3",
                "A letter about a person",
                "A friendly letter to a colleague that characterises a person the learner recommends for something. "
                "Five or six points: their character, education, professional qualities, experience, interests, and "
                "a situation that shows what they are like.",
                100, 150, 20,
            ),
        ),
    ),
    "C1": WritingLevel(
        "ТРКИ-3 (третий сертификационный уровень, C1)",
        "A text that analyses and evaluates, with a clear build and the style its kind asks for.",
        (
            WritingTask(
                "Задание 1",
                "A letter",
                "A letter to a Russian acquaintance interested in a problem of society that sums up what a text says "
                "of it, analyses it, and evaluates it. The text given is an article, 300 to 350 words.",
                200, 250, 25,
                gives="text",
            ),
            WritingTask(
                "Задание 2",
                "A message",
                "A businesslike message for email that passes on only the essential information of a text. The text "
                "given is a statement or an interview of an official, 250 to 300 words.",
                50, 70, 20,
                gives="text",
            ),
            WritingTask(
                "Задание 3",
                "An essay",
                "An essay on a problem of all mankind or of modern society. Five points: what the problem is, its "
                "causes, ways to solve it, how far society is aware of it, and one's own part in solving it.",
                150, 200, 30,
            ),
        ),
    ),
    "C2": WritingLevel(
        "ТРКИ-4 (четвёртый сертификационный уровень, C2)",
        "A text of a skilled writer, free and exact, with the expressive means of the language used on purpose.",
        (
            WritingTask(
                "Задание 1",
                "Points for a talk",
                "The theses of a talk at an international club that compares the learner's country and Russia in "
                "one field. Four points: the state of things, the new tendencies, their causes, and their prospects.",
                200, 250, 20,
            ),
            WritingTask(
                "Задание 2",
                "Advice",
                "Recommendations, advice, and warnings for a particular person on how to behave, for example a "
                "Russian acquaintance who comes to the learner's country for the first time. Three points: what one "
                "should do, what one should not, and what is strictly forbidden.",
                150, 200, 20,
            ),
            WritingTask(
                "Задание 3",
                "Retelling a text",
                "A retelling, as a note for oneself such as in a diary, of a story someone told. The text given is "
                "that story, lively and spoken, 300 to 400 words. Four points: the course of the story up to its "
                "climax and end, the people, place, and time, how the people behave, and their direct speech.",
                300, 350, 20,
                gives="text",
            ),
        ),
    ),
}
