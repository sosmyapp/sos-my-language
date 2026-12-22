"""What the app has to know about a language to teach it. Everything that differs from one
language to the next is in a `Language`; the rest of the app asks the one being learned."""

from collections.abc import Callable, Mapping
from dataclasses import dataclass
from types import MappingProxyType

LEVELS = ["A1", "A2", "B1", "B2", "C1", "C2"]

# Size of the two files every Kokoro voice is in, for showing download progress.
KOKORO_BYTES = 325_532_387 + 28_214_398
# Size of the six files of Supertonic 3 that all its voices share.
SUPERTONIC_BYTES = 3_700_147 + 36_416_150 + 256_534_781 + 101_424_195 + 8_253 + 277_676


# The kinds of text a text to read may be where a level names none.
KINDS = (
    "a short story",
    "a news article",
    "an email or a letter",
    "a dialogue",
    "a blog post",
    "a guide or a set of instructions",
    "an opinion piece",
    "a diary entry",
    "an interview",
    "a description of a place or a thing",
)


@dataclass(frozen=True)
class ReadingLevel:
    # What a text to read of the level is like: its length, its sentences and grammar, its words,
    # as in the reading texts of the language's exam of the level.
    guide: str
    # The kinds of text that exam has, taken in turn.
    kinds: tuple[str, ...] = KINDS
    # What its texts are often about, for suggesting topics.
    topics: tuple[str, ...] = ()


# What a text to read of each level is like, so that the model keeps to it: the guide of a
# language that has none of its own, taken from the reading texts of the Goethe-Institut's German
# exams (see languages/german/reading.py), without what is German in them.
READING_LEVELS = MappingProxyType(
    {
        "A1": ReadingLevel(
            "As in the reading texts of an exam of the level: 50 to 90 words. Sentences of about 8 "
            "words, main clauses only, and now and then one with because or that. The present, and the "
            "past of a few common verbs at most. Only the most common words of daily life, about 650. "
            "Concrete facts a reader can act on: who, when, where, what to bring.",
            kinds=("a short email to a friend", "an invitation", "a notice with information", "a short advert"),
            topics=(
                "introducing oneself",
                "family and friends",
                "home and living",
                "food and drink",
                "shopping",
                "times and appointments",
                "travel",
                "free time",
            ),
        ),
        "A2": ReadingLevel(
            "As in the reading texts of an exam of the level: 150 to 250 words. Sentences of about 10 "
            "words, rarely over 20: main clauses joined with and, but, or, and simple because, that, if, "
            "and although clauses, now and then a short relative clause. The present, the past, and the "
            "future. Only common words of everyday life, about 1300. Concrete events, told in order.",
            kinds=(
                "a personal email to a friend",
                "a short newspaper article about a person",
                "an information guide (opening hours, a programme)",
                "short adverts of places and services",
                "a short blog post about a trip",
            ),
            topics=(
                "work",
                "studying",
                "living together and moving house",
                "restaurants and cooking",
                "celebrations",
                "shopping and services",
                "trips and holidays",
                "health and sport",
            ),
        ),
        "B1": ReadingLevel(
            "As in the reading texts of an exam of the level: 200 to 350 words. Sentences of about 15 "
            "words, a few up to 30, with subordinate and relative clauses. All common tenses, the "
            "passive, and the conditional. Words of everyday life, work, and familiar news, about 2400; "
            "a few less common words the context makes clear. Opinions are said plainly, with reasons.",
            kinds=(
                "a personal blog post about something that happened",
                "a newspaper report",
                "readers' comments on a question",
                "house rules or instructions",
                "an article from a brochure",
            ),
            topics=(
                "everyday mishaps and luck",
                "the environment and energy",
                "tourism",
                "learning and education",
                "the media",
                "work and applying for a job",
                "health and food",
            ),
        ),
        "B2": ReadingLevel(
            "As in the reading texts of an exam of the level: 300 to 450 words. Sentences of about 19 "
            "words, some up to 40, with the passive, reported speech, and varied connectors. Some "
            "everyday idioms. Opinions are weighed, and the reader has to follow who thinks what.",
            kinds=(
                "posts by several people in a forum on one question",
                "a magazine article about the history of something",
                "a newspaper article with the views of experts",
                "short opinions of several readers on a way of life",
            ),
            topics=(
                "ways of life",
                "the history of travel",
                "health and the internet",
                "new ways of working",
                "society and values",
                "technology",
                "the environment",
            ),
        ),
        "C1": ReadingLevel(
            "As in the reading texts of an exam of the level: 400 to 500 words. Sentences of about 21 "
            "words, some up to 45, with nested clauses and the nominal style. Precise, varied words, "
            "terms of a field the context explains, and idiomatic and colloquial phrases. Feelings, "
            "attitudes, and what is meant without being said.",
            kinds=(
                "a magazine portrait of someone's work",
                "personal accounts of several people of one experience",
                "a popular-science article",
                "a newspaper commentary",
            ),
            topics=(
                "careers",
                "relationships",
                "science and research",
                "education",
                "the media",
                "psychology",
                "the economy",
                "culture",
            ),
        ),
        "C2": ReadingLevel(
            "As in the reading texts of an exam of the level: 450 to 600 words. Any structure a skilled "
            "writer uses. Rare and subtle words, wordplay, and the register of the kind of text.",
            kinds=("an essay", "a commentary", "a passage of literary prose", "a review of a book"),
            topics=("language and thought", "philosophy", "literature and art", "history", "science and society"),
        ),
    }
)


@dataclass(frozen=True)
class Card:
    """What the exam shows the learner for a task, shown next to the conversation."""

    # "scene": what a picture shows, in English, to be shown in the learner's own language, so
    # that the words for it are theirs to find; "data": a caption, then rows of "label | value";
    # "text": the paragraphs of a text to read; "points": a heading, then the points under it.
    # All but a scene are in the language being practised, as the exam prints them.
    kind: str
    lines: tuple[str, ...]


@dataclass(frozen=True)
class ExamTask:
    """A task of the speaking part of the exam at a level."""

    # The part of the exam, as the exam names it ("Part 2", "Teil 1", "Tarea 3").
    part: str
    # The examiner's first line, on a theme the exam of the level would give.
    opener: str
    # How long the learner speaks in it, where the exam's own papers say; 0 where they do not.
    seconds: int = 0
    # What the exam shows the learner for it, if anything.
    card: Card | None = None


@dataclass(frozen=True)
class SpeakingLevel:
    """How the speaking part of the language's exam of a level goes, so that a conversation at
    the level, and later a mock exam, is held as it is."""

    # The exam of the level, by its own name ("Cambridge English B2 First").
    exam: str
    # Told to the tutor: the exam and its parts at the level, how the examiner speaks, and what
    # the learner is expected to say.
    guide: str
    # The exam's tasks at the level, by titles of `db.EXAM_TASKS`, in the order of its parts.
    tasks: Mapping[str, ExamTask]

    @property
    def openers(self) -> dict[str, str]:
        return {title: task.opener for title, task in self.tasks.items()}


# What a task has the learner write, as the pages name it.
WRITING_KINDS = (
    "An email",
    "An email to a friend",
    "A formal email",
    "A letter",
    "A letter recommending something",
    "An official letter",
    "A letter about a person",
    "A message",
    "A form about yourself",
    "About yourself",
    "A diary entry",
    "A forum post",
    "An opinion",
    "An essay",
    "An article",
    "A story",
    "Describing a scene",
    "Explaining data",
    "Answers about a text",
    "Retelling a text",
    "Rewriting a text",
    "Points for a talk",
    "Advice",
    "An explanation",
    "A review",
    "Anything",
)


@dataclass(frozen=True)
class WritingTask:
    """A task of the writing part of the exam at a level."""

    # The part of the exam, as the exam names it ("Teil 2"); empty for a task of the app's own.
    part: str
    # One of WRITING_KINDS.
    kind: str
    # Told to the model that makes the task: the situation, what the learner has to cover, and
    # for whom they write.
    guide: str
    # How long the text is to be, in the language's `writing_unit`: from `least` to `most`; about
    # that long when they are equal, and at least that long when there is no `most`.
    least: int
    most: int | None
    # How long the learner has for it. Where the exam gives one time for all its tasks, a share.
    minutes: int
    # What the learner is given besides the instructions: a "text" to read, a "table" of figures,
    # "pictures" (described in the learner's own language), or nothing.
    gives: str = ""


@dataclass(frozen=True)
class WritingLevel:
    """How the writing part of the language's exam of a level goes."""

    # The exam of the level, by its own name ("Goethe-Zertifikat B1").
    exam: str
    # Told to the model: what a text of a learner of the level is like, and what the exam looks at.
    guide: str
    tasks: tuple[WritingTask, ...]
    # False where the exam of the level has no writing: the tasks are then the app's own.
    in_exam: bool = True


@dataclass(frozen=True)
class Pattern:
    id: str
    level: str
    # The pattern as a formula, what it is used for, and one sentence that shows it.
    pattern: str
    use: str
    example: str


def level(level: str, *rows: tuple[str, str, str, str]) -> list[Pattern]:
    return [Pattern(id, level, pattern, use, example) for id, pattern, use, example in rows]


@dataclass(frozen=True)
class Voice:
    id: str
    label: str
    # The program that speaks with it: "kokoro", "piper", or "supertonic".
    engine: str
    # Bytes downloaded the first time it is chosen.
    size: int


def kokoro(id: str, label: str) -> Voice:
    """A Kokoro voice. All of them are in the same two files, so one download brings them all."""
    return Voice(id, label, "kokoro", KOKORO_BYTES)


def piper(id: str, label: str, size: int) -> Voice:
    """A Piper voice, named <language>_<REGION>-<name>-<quality>; each has two files of its own."""
    return Voice(id, label, "piper", size)


def supertonic(id: str, label: str, size: int) -> Voice:
    """A Supertonic voice, named after its style ("F1"): the model is shared by all of them,
    and each has a style file of its own."""
    return Voice(id, label, "supertonic", SUPERTONIC_BYTES + size)


@dataclass(frozen=True)
class Language:
    # Kept in the database with everything learned in the language, and Whisper's name for it.
    code: str
    # What the prompts and the pages call it, in English ("German"), and its own name ("Deutsch").
    name: str
    native: str
    # The browser's voice that reads a line when the app's own voice cannot.
    locale: str
    # The Whisper model that hears it; the ".en" models know English only.
    whisper_model: str
    # The subtitle tracks of a YouTube video that are in it, best first.
    subtitles: tuple[str, ...]
    # A full stop after one of these does not end a sentence. In lower case.
    abbreviations: frozenset[str]
    # A spoken word as it is heard, so that two spellings of the same sounds are equal: short
    # forms spelled out ("I'm" as "i am"). It gets a word in lower case.
    spell_out: Callable[[str], str]
    # Small numbers as words, with their figures: speech recognition writes either.
    numbers: Mapping[str, str]
    # The partner's voices, the default first.
    voices: tuple[Voice, ...]
    # A line to hear a voice with before choosing it.
    sample: str
    # The partner's first line of each built-in topic, by the topic's title.
    openers: Mapping[str, str]
    patterns: tuple[Pattern, ...]
    # How to name the slots of a pattern made from a sentence, with an example of one.
    pattern_slots: str
    pattern_example: str
    # What a drill's sentence is shown as when the learner's own language is this one: an
    # instruction, since there is nothing to translate from.
    instruction_example: str
    # How the speaking part of the language's exam goes at each level.
    speaking_levels: Mapping[str, SpeakingLevel]
    # What is written in the exam at each level.
    writing_levels: Mapping[str, WritingLevel]
    # How the partner addresses the learner, where the language makes a difference of it: in a
    # conversation, in the first line of the learner's own topic, and in that of a text's topic.
    # Whether the spaces between words can be taken from what speech recognition writes. Where
    # they cannot (Korean: "할 수 있어요" is often written "할수있어요"), what is said is compared by
    # its letters, wherever the spaces fall.
    spaces_heard: bool = True
    address: str = ""
    opener_address: str = ""
    text_address: str = ""
    # What a text to read of each level is like.
    reading_levels: Mapping[str, ReadingLevel] = READING_LEVELS
    # What the length of a text the learner writes is counted in: "words", or "characters" with the spaces.
    writing_unit: str = "words"

    @property
    def default_voice(self) -> str:
        return self.voices[0].id

    def is_named(self, language: str) -> bool:
        """Whether a language given by its English name, as the feedback language is, is this one."""
        return language.strip().lower() == self.name.lower()

    def only_quoted(self, language: str) -> str:
        """A rule for a prompt whose text the learner reads in their own language: after a
        conversation in the language being learned the model tends to go on in it. Empty when
        the two are the same language."""
        if self.is_named(language):
            return ""
        return f"Do not use {self.name} for it, apart from {self.name} words and examples quoted in {language}."
