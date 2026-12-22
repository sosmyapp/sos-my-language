"""What is written in the Cambridge English exams at each level.

Taken from Cambridge English's own exam format pages (cambridgeenglish.org, read in December 2026)
of A2 Key, B1 Preliminary, B2 First, C1 Advanced, and C2 Proficiency. Only the form of the tasks is
taken, never a task itself. A2 Key has one time for reading and writing, so the minutes there are
the app's own. In A1 Movers the learner writes hardly more than single words and a sentence or two
about a picture, so the tasks of A1 are the app's own.
"""

from ..base import WritingLevel, WritingTask

WRITING_LEVELS = {
    "A1": WritingLevel(
        "Cambridge English A1 Movers",
        "A few very short sentences with the most common words are enough. What counts is that they can be "
        "understood and say something true of the task.",
        (
            WritingTask(
                "",
                "Describing a scene",
                "Sentences about one lively everyday picture (a park, a kitchen, a beach): who is there, what they "
                "are doing, what things there are and what they look like. Three points, each a simple question.",
                20, 40, 10,
                gives="pictures",
            ),
            WritingTask(
                "",
                "About yourself",
                "A first message to a new friend about oneself: name, family, home, and what one likes. Four points.",
                25, 40, 10,
            ),
        ),
        in_exam=False,
    ),
    "A2": WritingLevel(
        "Cambridge English A2 Key",
        "Simple sentences joined with and, but, because, and then. The exam looks at whether the whole message "
        "is communicated, at how the text is put together, and at simple words and grammar.",
        (
            WritingTask(
                "Part 6",
                "An email",
                "A short email or note to a friend about an everyday plan. Three points, each something to tell "
                "or to ask the friend.",
                25, None, 10,
            ),
            WritingTask(
                "Part 7",
                "A story",
                "A short story told by three pictures: one paragraph for each picture, which together make a small "
                "everyday event with a beginning, a problem or a surprise, and an end. No points.",
                35, None, 15,
                gives="pictures",
            ),
        ),
    ),
    "B1": WritingLevel(
        "Cambridge English B1 Preliminary",
        "A connected text with reasons and examples, in everyday words. The exam looks at content, at whether it "
        "suits the reader, at how it is organised, and at the language.",
        (
            WritingTask(
                "Part 1",
                "An email",
                "An answer to an email. The text given is an email of about 60 words from a friend or a teacher "
                "about a plan. Four points, each a note on a place in it: react to news, choose between two "
                "things and say why, answer a question, suggest something.",
                100, 100, 22,
                gives="text",
            ),
            WritingTask(
                "Part 2",
                "An article",
                "An article for an English-language magazine or website about an everyday subject. The "
                "instructions are the announcement of the magazine with two or three questions to answer, which "
                "are the points.",
                100, 100, 23,
            ),
            WritingTask(
                "Part 2",
                "A story",
                "A story for the English teacher that begins with a sentence given in the instructions, in "
                "quotation marks. No points.",
                100, 100, 23,
            ),
        ),
    ),
    "B2": WritingLevel(
        "Cambridge English B2 First",
        "A clear text in paragraphs with opinions and reasons, some range of words and complex sentences, and a "
        "register that suits the reader. The exam looks at content, communicative achievement, organisation, and "
        "language.",
        (
            WritingTask(
                "Part 1",
                "An essay",
                "An essay for the English teacher after a class discussion: a question or a statement to agree or "
                "disagree with, on a subject of general interest. Three points: two ideas to write about, a few "
                "words each, and the learner's own idea.",
                140, 190, 40,
            ),
            WritingTask(
                "Part 2",
                "An article",
                "An article for a magazine or a website. The instructions are its announcement, with two or three "
                "questions that are the points.",
                140, 190, 40,
            ),
            WritingTask(
                "Part 2",
                "An email",
                "An answer to an email or a letter. The text given is the part of it, 40 to 60 words, that asks the "
                "learner for information or advice.",
                140, 190, 40,
                gives="text",
            ),
        ),
    ),
    "C1": WritingLevel(
        "Cambridge English C1 Advanced",
        "A well-organised text that weighs and argues, with a range of precise words and structures and a "
        "consistent register. The exam looks at content, communicative achievement, organisation, and language.",
        (
            WritingTask(
                "Part 1",
                "An essay",
                "An essay after a panel discussion or a lecture. The text given is the learner's notes: three "
                "factors as short phrases, then three opinions people gave, one short sentence each. The learner "
                "discusses two of the three and says which is more important, with reasons.",
                220, 260, 45,
                gives="text",
            ),
            WritingTask(
                "Part 2",
                "A letter",
                "A formal letter or email with a clear purpose, such as a complaint, an application, or an answer "
                "to a newspaper article. Two or three points.",
                220, 260, 45,
            ),
        ),
    ),
    "C2": WritingLevel(
        "Cambridge English C2 Proficiency",
        "A text of a skilled writer: complex ideas made easy to follow, wide and precise words with natural "
        "idiom, and a style that holds the reader. The exam looks at content, communicative achievement, "
        "organisation, and language.",
        (
            WritingTask(
                "Part 1",
                "An essay",
                "An essay that sums up and evaluates the key points of two texts and adds the learner's own ideas. "
                "The text given is two short texts of about 100 words, one paragraph each, that complement or "
                "contradict each other. No points.",
                240, 280, 45,
                gives="text",
            ),
            WritingTask(
                "Part 2",
                "An article",
                "An article for a serious magazine that describes an experience or a thing and reflects on a wider "
                "question it raises. The instructions are its announcement. Two points.",
                280, 320, 45,
            ),
        ),
    ),
}
