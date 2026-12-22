"""What is written in the Goethe-Zertifikat at each level (Schreiben).

Taken from the Goethe-Institut's model papers (Modellsätze) of A1 (Start Deutsch 1) to C2 (Großes
Deutsches Sprachdiplom); C1 is the modular exam held since 2024. Only the form of the tasks is
taken, never a task itself. Left out are the tasks that are not a text: the form of A1 Teil 1 and
the phrases to reword of C2 Teil 1.
"""

from ..base import WritingLevel, WritingTask

WRITING_LEVELS = {
    "A1": WritingLevel(
        "Goethe-Zertifikat A1: Start Deutsch 1",
        "Very short main clauses with the most common words are enough. The exam looks at whether each "
        "point is covered and understood, and at a greeting and a closing.",
        (
            WritingTask(
                "Teil 2",
                "A message",
                "A short message to a person or an office (a tourist office, a friend, a language school) about "
                "an everyday matter. Three points of a few words each: why the learner writes, and two things "
                "to ask for or to say.",
                30, 30, 20,
            ),
        ),
    ),
    "A2": WritingLevel(
        "Goethe-Zertifikat A2",
        "Simple sentences joined with und, aber, weil, and dann. The exam looks at whether all three points "
        "are covered, at the form of address, and at the range and control of simple words and structures.",
        (
            WritingTask(
                "Teil 1",
                "A message",
                "A text message (SMS) to a friend, with du, from an everyday situation such as being late. Three "
                "points: for example apologise, say why, suggest a new place and time.",
                20, 30, 15,
            ),
            WritingTask(
                "Teil 2",
                "An email",
                "A half-formal email, with Sie, to someone the learner knows from work, a course, or the house, "
                "who has written or invited them. Three points: for example thank them, tell them something, ask "
                "them something.",
                30, 40, 15,
            ),
        ),
    ),
    "B1": WritingLevel(
        "Goethe-Zertifikat B1",
        "A connected text with subordinate clauses and simple reasons. The exam looks at whether the task is "
        "fulfilled (content, length, register), at how the text is built and joined, at the words, and at the "
        "structures.",
        (
            WritingTask(
                "Aufgabe 1",
                "An email to a friend",
                "A personal email to a friend, with du, about something that happened to the learner. Three "
                "points: describe it, give a reason for something, and suggest a meeting.",
                80, 80, 20,
            ),
            WritingTask(
                "Aufgabe 2",
                "An opinion",
                "The learner's opinion for the online guest book of a TV discussion on an everyday question of "
                "society. The text given is one viewer's comment of 40 to 50 words with a clear opinion. No "
                "points, apart from giving one's own opinion on the subject.",
                80, 80, 25,
                gives="text",
            ),
            WritingTask(
                "Aufgabe 3",
                "A formal email",
                "A short, polite email, with Sie, to someone such as a teacher or a manager: the learner "
                "apologises and explains why, or asks for something. Two points.",
                40, 40, 15,
            ),
        ),
    ),
    "B2": WritingLevel(
        "Goethe-Zertifikat B2",
        "A clear, detailed text with an introduction and a closing, varied connectors, and opinions with "
        "reasons. The exam looks at how exactly the points are treated, how correct the text is, and how well "
        "sentences and paragraphs are joined.",
        (
            WritingTask(
                "Teil 1",
                "A forum post",
                "A post for an internet forum on a question of society or everyday life. Four points: give an "
                "opinion, name reasons for how things are, name other possibilities, name their advantages.",
                150, 150, 50,
            ),
            WritingTask(
                "Teil 2",
                "A message",
                "A half-formal message at work, with Sie, to a superior or a colleague about a difficulty. Four "
                "points in no fixed order: ask for understanding, describe the situation, show understanding for "
                "the other side, make a suggestion.",
                100, 100, 25,
            ),
        ),
    ),
    "C1": WritingLevel(
        "Goethe-Zertifikat C1",
        "A well-structured text that argues with examples, in precise words, a fitting register, and complex "
        "sentences under control. The exam looks at how the points are treated, the build of the text, the "
        "range of words and structures, and correctness.",
        (
            WritingTask(
                "Teil 1",
                "A forum post",
                "A contribution to the discussion of an internet forum on a question of work, education, or "
                "society. Four points: explain by what criteria one should decide, argue with an example, name "
                "reasons against, and explain an alternative.",
                230, 230, 50,
            ),
            WritingTask(
                "Teil 2",
                "A message",
                "A formal, diplomatic message, with Sie, such as a complaint to a superior after a change at "
                "work. Four points: open politely with understanding for the circumstances, name what has become "
                "difficult, describe what would be acceptable, suggest a compromise.",
                120, 120, 25,
            ),
        ),
    ),
    "C2": WritingLevel(
        "Goethe-Zertifikat C2: Großes Deutsches Sprachdiplom",
        "A text of a skilled writer: every aspect treated, an argument with reasons and examples, clearly "
        "divided, in words and a style that fit the subject and the kind of text.",
        (
            WritingTask(
                "Teil 2",
                "A letter",
                "A detailed letter to the editor of a newspaper after a series of articles on a question of "
                "society. The text given is three statements by different people, one or two sentences each, one "
                "to a paragraph, that disagree with each other. The learner has to refer to all three and give "
                "their own opinion.",
                350, 350, 60,
                gives="text",
            ),
        ),
    ),
}
