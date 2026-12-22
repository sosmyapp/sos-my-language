"""What is written in TOPIK (쓰기) at each level.

TOPIK II, for levels 3 to 6 (B1 to C2), has two texts to write: question 53, which explains figures
in 200 to 300 characters, and question 54, an essay of 600 to 700 characters, counted with the
spaces. All its candidates get the same questions, and the level comes from the score; here the
subject and what is expected follow the level. The fill-in questions 51 and 52 are left out. TOPIK I,
for levels 1 and 2 (A1 and A2), has no writing: the tasks there are the app's own, from what NIIED's
description of the levels (2023) says a learner writes. The 50 minutes are for all the questions
together; the minutes of each are shares of them.
"""

from ..base import WritingLevel, WritingTask


def data(guide: str) -> WritingTask:
    return WritingTask("53번", "Explaining data", guide, 200, 300, 15, gives="table")


def essay(guide: str) -> WritingTask:
    return WritingTask("54번", "An essay", guide, 600, 700, 30)


PLAIN = "It is written in the plain written style (-는다/-다), not in -습니다 or -아요/-어요."

WRITING_LEVELS = {
    "A1": WritingLevel(
        "TOPIK I (1급)",
        "Short sentences with set expressions, basic words, and basic grammar are enough.",
        (
            WritingTask(
                "",
                "About yourself",
                "A few sentences about oneself for a new class or a new friend, in -아요/-어요 or -습니다. Four points: "
                "for example name, country, what one does, what one likes.",
                60, 120, 10,
            ),
            WritingTask(
                "",
                "A message",
                "A short message to a friend about a plan or an everyday matter, in -아요/-어요. Three points.",
                50, 100, 10,
            ),
        ),
        in_exam=False,
    ),
    "A2": WritingLevel(
        "TOPIK I (2급)",
        "A short paragraph of sentences of a simple build, joined with -고, -지만, -아서/-어서, and -(으)니까.",
        (
            WritingTask(
                "",
                "An email",
                "An email to a teacher, a friend, or an office about something in a public place or daily life (a "
                "reservation, a change, a question), politely. Three or four points.",
                120, 200, 15,
            ),
            WritingTask(
                "",
                "A diary entry",
                "A paragraph about something the learner did or would like to do. Three or four points, each a "
                "question: when and where, what one did, how it was.",
                150, 250, 15,
            ),
        ),
        in_exam=False,
    ),
    "B1": WritingLevel(
        "TOPIK II (3급)",
        "One or two paragraphs with varied sentences about facts and familiar social subjects. The exam looks at "
        f"content and fulfilment of the task, the build of the text, and the language. {PLAIN}",
        (
            data(
                "A paragraph that explains the results of a simple survey on daily life (one question, two groups or "
                "two years). No opinion of one's own. One or two points on what to explain."
            ),
            essay(
                "An essay on a familiar social subject (friendship, health, the use of phones). Two or three points, "
                "each a question: why it matters, what is good and bad about it, what one should do."
            ),
        ),
    ),
    "B2": WritingLevel(
        "TOPIK II (4급)",
        "Two or three paragraphs with complex sentences and a clear, logical view. The exam looks at content and "
        f"fulfilment of the task, the build of the text, and the language. {PLAIN}",
        (
            data(
                "A paragraph that explains how a figure of society changed over some years, with its causes and its "
                "prospects, which are rows of the table too. No opinion of one's own."
            ),
            essay(
                "An essay on a social subject (competition, praise, living alone). Three points, each a question: its "
                "influence, its two sides, and a way to deal with it."
            ),
        ),
    ),
    "C1": WritingLevel(
        "TOPIK II (5급)",
        "Several paragraphs, coherent and logical, in formal words, on abstract and social subjects. The exam looks "
        f"at content and fulfilment of the task, the build of the text, and the language. {PLAIN}",
        (
            data(
                "A paragraph that explains the figures of a social or economic change in two respects, with causes "
                "and prospects, which are rows of the table too. No opinion of one's own."
            ),
            essay(
                "An argumentative essay on an abstract or social subject (creativity, the role of history, privacy). "
                "Three points, each a question: why it is needed, what stands in its way, how it can be reached."
            ),
        ),
    ),
    "C2": WritingLevel(
        "TOPIK II (6급)",
        "A long text of several paragraphs, precise and persuasive, with rhetorical means and formal, specialist "
        "words. The exam looks at content and fulfilment of the task, the build of the text, and the language. "
        f"{PLAIN}",
        (
            data(
                "A dense paragraph that explains figures of a specialist field (the labour market, energy, "
                "population) in several respects, with causes and prospects, which are rows of the table too. No "
                "opinion of one's own."
            ),
            essay(
                "An argumentative essay on a question of values or policy on which people disagree. Three points, each "
                "a question that asks to weigh both sides, take a stand, and give the conditions for it."
            ),
        ),
    ),
}
