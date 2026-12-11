"""The sentences of a saved video or of a text to read in the learner's own language, written by
the model when the learner asks for them and kept, so each sentence is translated once for each
language."""

from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from typing import Protocol, TypeVar

from . import readings, videos
from .db import current_language, get_connection
from .llm import LLMError, complete, parse_json_reply
from .settings import feedback_language
from .web import APIRouter, BaseModel, Field, HTTPException

router = APIRouter(prefix="/api")


class _Sentence(Protocol):
    id: int
    text: str


T = TypeVar("T", bound=_Sentence)

# How many sentences one request translates; the parts of a long video are asked for at once.
CHUNK = 40
PARALLEL = 4
# Sentences a request failed on or the model left out are asked for again, this many times in all.
ROUNDS = 2


class Translated(BaseModel):
    id: int
    text: str = Field(min_length=1)


class Translations(BaseModel):
    translations: list[Translated]


class LineTranslation(BaseModel):
    line: int
    text: str


class VideoTranslation(BaseModel):
    language: str
    lines: list[LineTranslation]
    # Sentences left without a translation after every round; asking again tries them again.
    missing: int = 0


PROMPT = """\
You translate the {target} subtitles of a video into {language} for a learner of {target}, who
reads them next to the {target} to understand what is said. You get the video's title and its
sentences in order, each after its number in square brackets. The sentences come from
subtitles, so a sentence may be cut short or run on into the next; translate each as it stands,
using the ones around it to get the meaning right.

Translate every sentence into natural {language}, keeping its meaning and its tone (casual or
formal); do not explain or add anything. Give each translation the number of its sentence.

Reply with a single JSON object matching this schema, and nothing else:
{schema}"""


READING_PROMPT = """\
You translate a text written in {target} for a learner of {target} into {language}, for the
learner to read the translation of each sentence under it. You get the text's title and its
sentences in order, each after its number in square brackets.

Translate each sentence on its own into natural {language}, as close to it as natural {language}
allows, so that the learner can tell which words stand for which. Keep its meaning and its tone;
do not merge, split, explain, or add anything. Give each translation the number of its sentence.

Reply with a single JSON object matching this schema, and nothing else:
{schema}"""

def _translate(prompt: str, target: str, language: str, title: str, part: list[T]) -> dict[int, str]:
    """Translations of some sentences by their id; a sentence the model left out is missing."""
    sentences = "\n".join(f"[{line.id}] {line.text}" for line in part)
    reply = complete(
        prompt.format(target=target, language=language, schema=Translations.model_json_schema()),
        f"Title: {title}\n\n{sentences}",
        max_tokens=8000,
        response_format={"type": "json_object"},
        reasoning_effort="low",
        timeout=60,
    )
    asked = {line.id for line in part}
    return {t.id: t.text.strip() for t in parse_json_reply(reply, Translations).translations if t.id in asked}


def _save(language: str, found: dict[int, str]) -> None:
    with get_connection() as conn:
        conn.executemany(
            "INSERT OR REPLACE INTO line_translations (line, language, text) VALUES (?, ?, ?)",
            [(line, language, text) for line, text in found.items()],
        )


def _fill(sentences: list[T], kept: dict[int, str], write: Callable[[list[T]], dict[int, str]]) -> LLMError | None:
    """Adds to `kept` the translations of the sentences not in it yet, by their id, a few dozen at a
    time and some at once; `write` translates and keeps a part. Sentences a part failed on or the
    model left out are asked for again, up to ROUNDS in all. Gives the last error, if any."""
    error: LLMError | None = None

    def run(part: list[T]) -> dict[int, str]:
        nonlocal error
        try:
            return write(part)
        except LLMError as e:
            error = e
            return {}

    for _ in range(ROUNDS):
        missing = [sentence for sentence in sentences if sentence.id not in kept]
        if not missing:
            break
        parts = [missing[i : i + CHUNK] for i in range(0, len(missing), CHUNK)]
        with ThreadPoolExecutor(max_workers=PARALLEL) as pool:
            for written in pool.map(run, parts):
                kept.update(written)
    return error


def _nothing_to_translate_into(target, language: str) -> None:
    if target.is_named(language):
        raise HTTPException(
            status_code=422, detail=f"The feedback language is {target.name}, so there is nothing to translate into."
        )


@router.post("/videos/{video}/translations", response_model=VideoTranslation)
def translate(video: int) -> VideoTranslation:
    """Every sentence of a saved video in the learner's language. Sentences translated before
    are taken as they were kept; the others are sent to the model."""
    found = videos.get_video(video)
    language = feedback_language()
    # Asked for here: the parts are translated on other threads.
    target = current_language()
    _nothing_to_translate_into(target, language)
    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT t.line, t.text FROM line_translations t JOIN video_lines l ON l.id = t.line
            WHERE l.video = ? AND t.language = ?
            """,
            (video, language),
        ).fetchall()
    kept = {row["line"]: row["text"] for row in rows}

    def write(part: list[videos.SavedLine]) -> dict[int, str]:
        written = _translate(PROMPT, target.name, language, found.title, part)
        # Kept part by part, so what was translated before a failure is not asked for again.
        _save(language, written)
        return written

    error = _fill(found.lines, kept, write)
    if error and not any(line.id in kept for line in found.lines):
        raise HTTPException(status_code=502, detail=f"Could not translate the sentences: {error}")
    return VideoTranslation(
        language=language,
        lines=[LineTranslation(line=line.id, text=kept[line.id]) for line in found.lines if line.id in kept],
        missing=sum(1 for line in found.lines if line.id not in kept),
    )


@router.post("/readings/{reading_id}/translations", response_model=VideoTranslation)
def translate_reading(reading_id: int) -> VideoTranslation:
    """Every sentence of a text to read in the learner's language, as for a video."""
    language = feedback_language()
    target = current_language()
    found = readings.get_reading(reading_id)
    _nothing_to_translate_into(target, language)
    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT t.sentence, t.text FROM reading_translations t JOIN reading_sentences s ON s.id = t.sentence
            WHERE s.reading = ? AND t.language = ?
            """,
            (reading_id, language),
        ).fetchall()
    kept = {row["sentence"]: row["text"] for row in rows}
    sentences = [sentence for paragraph in found.paragraphs for sentence in paragraph]

    def write(part: list[readings.Sentence]) -> dict[int, str]:
        written = _translate(READING_PROMPT, target.name, language, found.title, part)
        with get_connection() as conn:
            conn.executemany(
                "INSERT OR REPLACE INTO reading_translations (sentence, language, text) VALUES (?, ?, ?)",
                [(sentence, language, text) for sentence, text in written.items()],
            )
        return written

    error = _fill(sentences, kept, write)
    if error and not any(sentence.id in kept for sentence in sentences):
        raise HTTPException(status_code=502, detail=f"Could not translate the sentences: {error}")
    return VideoTranslation(
        language=language,
        lines=[LineTranslation(line=s.id, text=kept[s.id]) for s in sentences if s.id in kept],
        missing=sum(1 for s in sentences if s.id not in kept),
    )
