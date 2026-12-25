"""Everything the learner keeps, in one file, to move it to another device. The AI model and its key
are left out, since the file may travel by mail or through a cloud."""

import json
from typing import Annotated, Literal
from zlib import crc32

from .db import get_connection
from .languages import LANGUAGES
from .history import SavedMessage, _message
from .review import Review
from .settings import Mode
from .web import APIRouter, BaseModel, Field, HTTPException, ValidationError
from .patterns import OWN_PREFIX
from .word_lookup import Explained
from .writings import Feedback, Level, Task

router = APIRouter(prefix="/api")

FORMAT = "sos-my-language-backup"
# Raised when a file could no longer be read by the versions of the app before it.
VERSION = 1

# When something was made, as the database writes it; the lists are sorted by this text.
Time = Annotated[str, Field(pattern=r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(\.\d{3})?Z$")]
Count = Annotated[int, Field(ge=0, le=1_000_000_000)]
Score = Annotated[int, Field(ge=0, le=100)]

# The models below are the parts of the file, with the names of the columns they are kept in.
# `target` is the language practised. An `id` is that of the device the file was made on, for the
# other parts of the file that refer to it.


class Practice(BaseModel):
    """How often a better sentence was said and written right since."""

    practiced: Count
    practiced_at: Time | None
    written: Count


class KeptTopic(BaseModel):
    target: str
    title: str
    situation: str
    opener: str
    background: str | None


class KeptMessage(SavedMessage, Practice):
    corrected_at: Time | None
    dismissed: bool


class KeptConversation(BaseModel):
    target: str
    # The title of the topic it was held on, while there is one: a built-in topic is on every device.
    topic: str | None
    title: str
    situation: str
    started_at: Time
    review: Review | None
    background: str | None
    level: Level | None
    mode: Mode
    messages: list[KeptMessage] = Field(min_length=1)


class KeptLine(BaseModel):
    id: int
    position: Count
    start: float
    end: float
    text: str
    shadowed: Count
    best: Score | None
    written: Count
    best_written: Score | None
    # By the language it is translated into.
    translations: dict[str, str]


class KeptVideo(BaseModel):
    target: str
    # Goes into the address of YouTube's player.
    video_id: str = Field(pattern=r"^[A-Za-z0-9_-]{11}$")
    title: str
    channel: str
    language: str
    generated: bool
    added_at: Time
    level: Level | None
    lines: list[KeptLine]


class KeptSentence(BaseModel):
    id: int
    paragraph: Count
    position: Count
    text: str
    translations: dict[str, str]


class KeptMeaning(BaseModel):
    language: str
    word: str
    meaning: str


class KeptReading(BaseModel):
    target: str
    level: Level
    kind: str
    topic: str
    title: str
    words: list[str]
    created_at: Time
    sentences: list[KeptSentence]
    meanings: list[KeptMeaning]


class KeptWriting(BaseModel):
    id: int
    target: str
    level: Level
    part: str
    kind: str
    free: bool
    least: Count
    most: Count | None
    minutes: Count
    title: str
    task: Task
    text: str
    feedback: Feedback | None
    created_at: Time


class KeptLookup(BaseModel):
    target: str
    language: str
    word: str
    sentence: str
    explained: Explained


class KeptWord(Explained):
    target: str
    headword: str
    word: str
    sentence: str
    saved_at: Time
    line: int | None
    reading_line: int | None


class KeptPattern(BaseModel):
    id: int
    target: str
    pattern: str
    use: str
    example: str
    line: int | None
    created_at: Time


class KeptProgress(BaseModel):
    target: str
    pattern_id: str
    mode: Mode
    sessions: Count
    last_correct: Count | None
    last_total: Count | None
    practiced_at: Time | None


class KeptMistake(Practice):
    target: str
    said: str
    improved: str
    explanation: str
    created_at: Time


class PatternMistake(KeptMistake):
    pattern_id: str
    pattern: str
    prompt: str


class ShadowingMistake(KeptMistake):
    line: int | None
    title: str


class WritingMistake(KeptMistake):
    writing: int | None
    title: str


class ShadowingAttempt(BaseModel):
    target: str
    line: int | None
    sentence: str
    said: str
    accuracy: Score
    created_at: Time


class Preferences(BaseModel):
    feedback_language: str | None = Field(default=None, min_length=1, max_length=40)
    theme: Literal["", "sos", "sos-night"] = ""
    mode: Mode = "speaking"
    # By the code of the language practised.
    levels: dict[str, Level] = {}


class Header(BaseModel):
    """What every version of the file begins with."""

    format: str
    version: int


class Backup(Header):
    topics: list[KeptTopic]
    conversations: list[KeptConversation]
    videos: list[KeptVideo]
    readings: list[KeptReading]
    writings: list[KeptWriting]
    lookups: list[KeptLookup]
    words: list[KeptWord]
    patterns: list[KeptPattern]
    pattern_progress: list[KeptProgress]
    pattern_mistakes: list[PatternMistake]
    shadowing_mistakes: list[ShadowingMistake]
    writing_mistakes: list[WritingMistake]
    shadowing_attempts: list[ShadowingAttempt]
    settings: Preferences


def _rows(conn, query: str, *values) -> list[dict]:
    return [dict(row) for row in conn.execute(query, values)]


def _translations(conn, table: str, of: str, row: int) -> dict[str, str]:
    return {t["language"]: t["text"] for t in conn.execute(f"SELECT language, text FROM {table} WHERE {of} = ?", (row,))}


def _conversations(conn) -> list[dict]:
    kept = _rows(
        conn, "SELECT c.*, t.title AS topic FROM conversations c LEFT JOIN topics t ON t.id = c.topic_id ORDER BY c.id"
    )
    for conversation in kept:
        conversation["review"] = json.loads(conversation["review"]) if conversation["review"] else None
        conversation["messages"] = [
            KeptMessage(
                **_message(row).model_dump(),
                **{key: row[key] for key in ("practiced", "practiced_at", "written", "corrected_at", "dismissed")},
            )
            for row in conn.execute("SELECT * FROM messages WHERE conversation_id = ? ORDER BY id", (conversation["id"],))
        ]
    return kept


def _videos(conn) -> list[dict]:
    kept = _rows(conn, "SELECT * FROM videos ORDER BY id")
    for video in kept:
        video["lines"] = _rows(conn, "SELECT * FROM video_lines WHERE video = ? ORDER BY position", video["id"])
        for line in video["lines"]:
            line["translations"] = _translations(conn, "line_translations", "line", line["id"])
    return kept


def _readings(conn) -> list[dict]:
    kept = _rows(conn, "SELECT * FROM readings ORDER BY id")
    for reading in kept:
        reading["words"] = json.loads(reading["words"])
        reading["sentences"] = _rows(
            conn, "SELECT * FROM reading_sentences WHERE reading = ? ORDER BY paragraph, position", reading["id"]
        )
        for sentence in reading["sentences"]:
            sentence["translations"] = _translations(conn, "reading_translations", "sentence", sentence["id"])
        reading["meanings"] = _rows(conn, "SELECT * FROM reading_word_meanings WHERE reading = ?", reading["id"])
    return kept


def _writings(conn) -> list[dict]:
    kept = _rows(conn, "SELECT * FROM writings ORDER BY id")
    for writing in kept:
        writing["task"] = json.loads(writing["task"])
        writing["feedback"] = json.loads(writing["feedback"]) if writing["feedback"] else None
    return kept


def _lookups(conn) -> list[dict]:
    kept = _rows(conn, "SELECT * FROM word_lookups")
    for lookup in kept:
        lookup["explained"] = json.loads(lookup["explained"])
    # One from before all of these were asked for is asked for again (`explanation`); in the file it
    # would look complete.
    return [lookup for lookup in kept if {"translation", "pronunciation", "forms"} <= lookup["explained"].keys()]


def _preferences(conn) -> dict:
    kept = {row["key"]: row["value"] for row in conn.execute("SELECT key, value FROM settings")}
    chosen = {key: kept[key] for key in ("feedback_language", "theme", "mode") if key in kept}
    levels = {key.removeprefix("level."): value for key, value in kept.items() if key.startswith("level.")}
    return {**chosen, "levels": levels}


@router.get("/backup", response_model=Backup)
def export() -> Backup:
    """Everything the learner keeps, in every language they practise. The built-in topics and patterns
    are left out, and so are the voices, which suit one device and not another."""
    with get_connection() as conn:
        return Backup(
            format=FORMAT,
            version=VERSION,
            topics=_rows(conn, "SELECT * FROM topics WHERE custom = 1 ORDER BY id"),
            conversations=_conversations(conn),
            videos=_videos(conn),
            readings=_readings(conn),
            writings=_writings(conn),
            lookups=_lookups(conn),
            words=_rows(conn, "SELECT * FROM saved_words ORDER BY id"),
            patterns=_rows(conn, "SELECT * FROM own_patterns ORDER BY id"),
            pattern_progress=_rows(conn, "SELECT * FROM pattern_progress"),
            pattern_mistakes=_rows(conn, "SELECT * FROM pattern_mistakes ORDER BY id"),
            shadowing_mistakes=_rows(conn, "SELECT * FROM shadowing_mistakes ORDER BY id"),
            writing_mistakes=_rows(conn, "SELECT * FROM writing_mistakes ORDER BY id"),
            shadowing_attempts=_rows(conn, "SELECT * FROM shadowing_attempts ORDER BY id"),
            settings=_preferences(conn),
        )


class File(BaseModel):
    # What is in the file. As text, so that one of a newer version is known before its parts are read.
    text: str
    # Whether its settings replace those of this device.
    settings: bool = False


class Added(BaseModel):
    """How much of what a backup holds was new here."""

    conversations: int = 0
    videos: int = 0
    readings: int = 0
    writings: int = 0
    words: int = 0


NEWER = "This backup was made by a newer version of the app."


def _read(text: str) -> Backup:
    try:
        header = Header.model_validate_json(text)
        if header.format != FORMAT:
            raise HTTPException(status_code=422, detail="Not a backup of this app.")
        if header.version > VERSION:
            raise HTTPException(status_code=422, detail=NEWER)
        backup = Backup.model_validate_json(text)
    except ValidationError as e:
        raise HTTPException(status_code=422, detail="Not a backup of this app.") from e
    kept = [item for part in vars(backup).values() if isinstance(part, list) for item in part]
    if not {item.target for item in kept} | backup.settings.levels.keys() <= LANGUAGES.keys():
        raise HTTPException(status_code=422, detail=NEWER)
    return backup


def _find(conn, table: str, **key) -> int | None:
    row = conn.execute(f"SELECT id FROM {table} WHERE " + " AND ".join(f"{name} = :{name}" for name in key), key).fetchone()
    return row["id"] if row else None


def _add(conn, table: str, **values) -> int:
    names, marks = ", ".join(f'"{name}"' for name in values), ", ".join(f":{name}" for name in values)
    return conn.execute(f"INSERT INTO {table} ({names}) VALUES ({marks})", values).lastrowid


def _values(kept: BaseModel, *without: str) -> dict:
    """The columns of a part of the file."""
    return {name: value for name, value in kept.model_dump().items() if name not in without}


def _count_practice(conn, table: str, row: int, kept: Practice) -> None:
    """A sentence is practised as often as where it was practised more, so that a file restored
    twice does not count twice."""
    conn.execute(
        f"""UPDATE {table} SET practiced = max(practiced, ?), written = max(written, ?),
                practiced_at = NULLIF(max(COALESCE(practiced_at, ''), ?), '') WHERE id = ?""",
        (kept.practiced, kept.written, kept.practiced_at or "", row),
    )


def _translate(conn, table: str, of: str, row: int, translations: dict[str, str]) -> None:
    conn.executemany(
        f"INSERT OR IGNORE INTO {table} ({of}, language, text) VALUES (?, ?, ?)",
        [(row, language, text) for language, text in translations.items()],
    )


def _restore_conversation(conn, kept: KeptConversation) -> bool:
    review = kept.review.model_dump_json() if kept.review else None
    row = _find(conn, "conversations", target=kept.target, title=kept.title, started_at=kept.started_at)
    here = conn.execute("SELECT id, role, text FROM messages WHERE conversation_id = ? ORDER BY id", (row,)).fetchall()
    added = row is None
    if added:
        topic = _find(conn, "topics", target=kept.target, title=kept.topic)
        row = _add(conn, "conversations", **_values(kept, "topic", "messages", "review"), topic_id=topic, review=review)
    same = 0
    for mine, message in zip(here, kept.messages):
        if (mine["role"], mine["text"]) != (message.role, message.text):
            break
        _count_practice(conn, "messages", mine["id"], message)
        if fix := message.correction:
            # The tutor had not answered this line here yet.
            conn.execute(
                """UPDATE messages SET correction_original = ?, correction_improved = ?, correction_explanation = ?, corrected_at = ?
                   WHERE id = ? AND correction_improved IS NULL""",
                (fix.original, fix.improved, fix.explanation, message.corrected_at, mine["id"]),
            )
        same += 1
    # One that went on in both ways stays as it is here.
    if same < len(here):
        return added
    more = kept.messages[same:]
    for message in more:
        fix, delivery = message.correction, message.delivery
        _add(
            conn, "messages", conversation_id=row, **_values(message, "correction", "delivery"),
            correction_original=fix.original if fix else None,
            correction_improved=fix.improved if fix else None,
            correction_explanation=fix.explanation if fix else None,
            clarity=delivery.clarity if delivery else None,
            unclear_words=json.dumps(delivery.unclear_words) if delivery else None,
            words_per_minute=delivery.words_per_minute if delivery else None,
        )  # fmt: skip
    # A review covers the conversation as it was.
    conn.execute(f"UPDATE conversations SET review = {'?' if more else 'COALESCE(review, ?)'} WHERE id = ?", (review, row))
    return added


def _restore_video(conn, kept: KeptVideo, lines: dict[int, int]) -> bool:
    """Puts into `lines` what each sentence's id in the file is here."""
    video = _find(conn, "videos", target=kept.target, video_id=kept.video_id)
    added = video is None
    if added:
        video = _add(conn, "videos", **_values(kept, "lines"))
    else:
        conn.execute("UPDATE videos SET level = COALESCE(level, ?) WHERE id = ?", (kept.level, video))
    here = {
        (row["position"], row["text"]): row["id"]
        for row in conn.execute("SELECT id, position, text FROM video_lines WHERE video = ?", (video,))
    }
    for line in kept.lines:
        row = here.get((line.position, line.text))
        if added:
            row = _add(conn, "video_lines", video=video, **_values(line, "id", "translations"))
        elif row is None:
            continue  # The subtitles were others when it was added here.
        else:
            conn.execute(
                """UPDATE video_lines SET shadowed = max(shadowed, ?), written = max(written, ?),
                       best = COALESCE(max(best, ?), best, ?), best_written = COALESCE(max(best_written, ?), best_written, ?)
                   WHERE id = ?""",
                (line.shadowed, line.written, line.best, line.best, line.best_written, line.best_written, row),
            )
        lines[line.id] = row
        _translate(conn, "line_translations", "line", row, line.translations)
    return added


def _restore_reading(conn, kept: KeptReading, sentences: dict[int, int]) -> bool:
    """Puts into `sentences` what each sentence's id in the file is here."""
    reading = _find(conn, "readings", target=kept.target, title=kept.title, created_at=kept.created_at)
    added = reading is None
    if added:
        values = _values(kept, "sentences", "meanings", "words")
        reading = _add(conn, "readings", **values, words=json.dumps(kept.words))
    for sentence in kept.sentences:
        place = {"reading": reading, **_values(sentence, "id", "translations")}
        row = _add(conn, "reading_sentences", **place) if added else _find(conn, "reading_sentences", **place)
        if row is not None:
            sentences[sentence.id] = row
            _translate(conn, "reading_translations", "sentence", row, sentence.translations)
    conn.executemany(
        "INSERT OR IGNORE INTO reading_word_meanings (reading, language, word, meaning) VALUES (?, ?, ?, ?)",
        [(reading, meaning.language, meaning.word, meaning.meaning) for meaning in kept.meanings],
    )
    return added


def _restore_writing(conn, kept: KeptWriting, writings: dict[int, int]) -> bool:
    """Puts into `writings` what the text's id in the file is here."""
    row = _find(conn, "writings", target=kept.target, title=kept.title, created_at=kept.created_at)
    added = row is None
    feedback = kept.feedback.model_dump_json() if kept.feedback else None
    if added:
        values = _values(kept, "id", "task", "feedback")
        row = _add(conn, "writings", **values, task=kept.task.model_dump_json(), feedback=feedback)
    else:
        # A draft here gives way to the text handed in, or to one that goes on from it.
        conn.execute(
            """UPDATE writings SET text = :text, feedback = :feedback WHERE id = :id AND feedback IS NULL
                   AND (:feedback IS NOT NULL OR substr(:text, 1, length(text)) = text)""",
            {"text": kept.text, "feedback": feedback, "id": row},
        )
    writings[kept.id] = row
    return added


def _restore_word(conn, kept: KeptWord, line: int | None, reading_line: int | None) -> bool:
    row = _find(conn, "saved_words", target=kept.target, word=kept.word, sentence=kept.sentence)
    if row is None:
        _add(conn, "saved_words", **{**_values(kept), "line": line, "reading_line": reading_line})
        return True
    conn.execute(
        "UPDATE saved_words SET line = COALESCE(line, ?), reading_line = COALESCE(reading_line, ?) WHERE id = ?",
        (line, reading_line, row),
    )
    return False


def _restore_pattern(conn, kept: KeptPattern, line: int | None) -> int:
    row = _find(conn, "own_patterns", target=kept.target, pattern=kept.pattern)
    return row or _add(conn, "own_patterns", **{**_values(kept, "id"), "line": line})


def _restore_progress(conn, kept: KeptProgress, pattern_id: str) -> None:
    """The result is that of the last round, wherever it was."""
    conn.execute(
        """INSERT INTO pattern_progress (target, pattern_id, mode, sessions, last_correct, last_total, practiced_at)
           VALUES (:target, :pattern_id, :mode, :sessions, :last_correct, :last_total, :practiced_at)
           ON CONFLICT (target, pattern_id, mode) DO UPDATE SET sessions = max(sessions, excluded.sessions)""",
        {**_values(kept), "pattern_id": pattern_id},
    )
    conn.execute(
        """UPDATE pattern_progress SET last_correct = :last_correct, last_total = :last_total, practiced_at = :practiced_at
           WHERE target = :target AND pattern_id = :pattern_id AND mode = :mode AND COALESCE(practiced_at, '') < :practiced_at""",
        {**_values(kept, "sessions"), "pattern_id": pattern_id},
    )


def _restore_mistake(conn, table: str, kept: KeptMistake, row: int | None, **links) -> None:
    """Adds a mistake, or brings the one it is here (`row`) up to date: made again later, it has to
    be practised again."""
    if row is None:
        _add(conn, table, **{**_values(kept), **links})
        return
    made = conn.execute(f"SELECT created_at FROM {table} WHERE id = ?", (row,)).fetchone()["created_at"]
    if made < kept.created_at:
        values = {**_values(kept), **links}
        conn.execute(f"UPDATE {table} SET {', '.join(f'{name} = :{name}' for name in values)} WHERE id = :id", {**values, "id": row})
    elif made == kept.created_at:
        _count_practice(conn, table, row, kept)
        for name, link in links.items():
            conn.execute(f"UPDATE {table} SET {name} = COALESCE({name}, ?) WHERE id = ?", (link, row))


def _built_in_id(pattern_id: str) -> str | None:
    """The id of a built-in pattern, which is the same on every device; None for an own one."""
    return None if pattern_id.startswith(OWN_PREFIX) else pattern_id


def _restore_pattern_mistake(conn, kept: PatternMistake, pattern_id: str | None) -> None:
    """`pattern_id` is that of the pattern here; None when it was removed. Its mistakes are then known
    by its text, and get an id that no pattern has."""
    key = {"target": kept.target, "prompt": kept.prompt}
    if pattern_id is not None:
        row = _find(conn, "pattern_mistakes", **key, pattern_id=pattern_id)
        return _restore_mistake(conn, "pattern_mistakes", kept, row, pattern_id=pattern_id)
    row = _find(conn, "pattern_mistakes", **key, pattern=kept.pattern)
    if row is not None:
        found = conn.execute("SELECT pattern_id FROM pattern_mistakes WHERE id = ?", (row,)).fetchone()
        pattern_id = found["pattern_id"]
    else:
        pattern_id = f"{OWN_PREFIX}removed-{crc32(kept.pattern.encode()):x}"
    _restore_mistake(conn, "pattern_mistakes", kept, row, pattern_id=pattern_id)


def _restore_settings(conn, kept: Preferences) -> None:
    chosen = {"feedback_language": kept.feedback_language, "theme": kept.theme, "mode": kept.mode}
    chosen.update({f"level.{code}": level for code, level in kept.levels.items()})
    for key, value in chosen.items():
        if value:
            conn.execute("INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)", (key, value))
        elif key == "theme":  # Empty follows the system.
            conn.execute("DELETE FROM settings WHERE key = ?", (key,))


@router.post("/backup", response_model=Added)
def restore(body: File) -> Added:
    """Adds what a backup holds to what is kept here. Nothing kept here is removed; what is in both
    is practised as far as where it was practised further. A file with a part that cannot be read
    is refused whole."""
    backup = _read(body.text)
    added = Added()
    # What the ids in the file are here.
    lines: dict[int, int] = {}
    sentences: dict[int, int] = {}
    writings: dict[int, int] = {}
    patterns: dict[str, str] = {}

    with get_connection() as conn:
        for topic in backup.topics:
            if _find(conn, "topics", target=topic.target, title=topic.title) is None:
                _add(conn, "topics", **_values(topic), custom=1)
        added.conversations = sum(_restore_conversation(conn, kept) for kept in backup.conversations)
        added.videos = sum(_restore_video(conn, kept, lines) for kept in backup.videos)
        added.readings = sum(_restore_reading(conn, kept, sentences) for kept in backup.readings)
        added.writings = sum(_restore_writing(conn, kept, writings) for kept in backup.writings)
        added.words = sum(
            _restore_word(conn, kept, lines.get(kept.line), sentences.get(kept.reading_line)) for kept in backup.words
        )
        conn.executemany(
            "INSERT OR IGNORE INTO word_lookups (target, language, word, sentence, explained) VALUES (?, ?, ?, ?, ?)",
            [(k.target, k.language, k.word, k.sentence, k.explained.model_dump_json()) for k in backup.lookups],
        )
        for pattern in backup.patterns:
            row = _restore_pattern(conn, pattern, lines.get(pattern.line))
            patterns[f"{OWN_PREFIX}{pattern.id}"] = f"{OWN_PREFIX}{row}"
        for progress in backup.pattern_progress:
            if here := patterns.get(progress.pattern_id, _built_in_id(progress.pattern_id)):
                _restore_progress(conn, progress, here)
        for mistake in backup.pattern_mistakes:
            _restore_pattern_mistake(conn, mistake, patterns.get(mistake.pattern_id, _built_in_id(mistake.pattern_id)))
        for mistake in backup.shadowing_mistakes:
            line = lines.get(mistake.line)
            row = _find(conn, "shadowing_mistakes", line=line) or _find(
                conn, "shadowing_mistakes", target=mistake.target, improved=mistake.improved, created_at=mistake.created_at
            )
            _restore_mistake(conn, "shadowing_mistakes", mistake, row, line=line)
        for mistake in backup.writing_mistakes:
            key = {name: getattr(mistake, name) for name in ("target", "said", "improved", "created_at")}
            row = _find(conn, "writing_mistakes", **key)
            _restore_mistake(conn, "writing_mistakes", mistake, row, writing=writings.get(mistake.writing))
        tries = {tuple(row) for row in conn.execute("SELECT target, sentence, said, created_at FROM shadowing_attempts")}
        for attempt in backup.shadowing_attempts:
            if (attempt.target, attempt.sentence, attempt.said, attempt.created_at) not in tries:
                _add(conn, "shadowing_attempts", **{**_values(attempt), "line": lines.get(attempt.line)})
        if body.settings:
            _restore_settings(conn, backup.settings)
    return added
