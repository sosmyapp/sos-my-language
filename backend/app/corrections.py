"""Corrections from saved conversations, practised by saying the better sentence aloud or writing it."""

import re
from difflib import SequenceMatcher
from typing import Literal

from .conversation import END_MARKS, _spoken, as_written, written_alike
from .db import current_language, get_connection
from .settings import Mode
from .web import APIRouter, BaseModel, Field, HTTPException, Response

router = APIRouter(prefix="/api")


class SavedCorrection(BaseModel):
    """A sentence to practise again: a correction made in a saved conversation, a sentence got
    wrong in pattern practice, a fix to a text written for a task, or one of a video not said or written right after it. It also says how often
    it was practised since."""

    # "m" and the id of the learner's line it was made on, or "p", "s", or "w" and the id of the mistake.
    id: str
    # "expression" for a better way of saying something (a conversation's correction, a pattern
    # mistake, or a fix to a text written), to be learned; "shadowing" for a sentence of a video not said right after it, or not written right as heard.
    kind: Literal["expression", "shadowing"]
    # Where it comes from: one of the four is set, or none for a video or a text since
    # deleted. `title` is that of the conversation, the video, or the text's task, or the pattern's formula.
    conversation_id: int | None = None
    pattern_id: str | None = None
    video: int | None = None
    writing: int | None = None
    # For a shadowing mistake: where the sentence stands in its video.
    position: int | None = None
    title: str
    # For a pattern mistake: the sentence that was to be said in the language practised.
    prompt: str | None = None
    # What was said; empty for a sentence of a video that was only written.
    original: str
    improved: str
    explanation: str
    # How many times the better sentence was said correctly, and when it last was.
    practiced: int
    practiced_at: str | None
    # How many times it was written correctly.
    written: int


class AttemptRequest(BaseModel):
    text: str = Field(min_length=1, pattern=r"\S", description="What the learner said, as transcribed, or wrote.")
    mode: Mode = "speaking"


class Piece(BaseModel):
    """A word the learner wrote, and whether it is right; an empty one stands where words are
    missing, and names them, to be shown with the answer."""

    text: str
    right: bool
    missing: str = ""


class Attempt(BaseModel):
    matched: bool
    # Words of the better sentence that were not heard, in its order.
    missing: list[str]
    # In writing: the words written, when they are not all right.
    marked: list[Piece]
    # How many times it was said right by now, or in writing: written right.
    practiced: int


def _words(text: str) -> list[str]:
    """The words of a sentence as heard in the language being practised: short forms spelled
    out, so "I'm" equals "I am" in English, and small numbers as figures, so "three" equals "3"."""
    language = current_language()
    words: list[str] = []
    for word in _spoken(text):
        words.extend(language.numbers.get(part, part) for part in language.spell_out(word).split())
    return words


def _contains(said: list[str], wanted: list[str]) -> bool:
    """Whether the wanted words were said one after another, in order."""
    if not current_language().spaces_heard:
        return "".join(wanted) in "".join(said)
    return any(said[i : i + len(wanted)] == wanted for i in range(len(said) - len(wanted) + 1))


class Heard:
    """What the learner said, from which the words of a sentence are taken as they are found, so
    that a word said once is not counted for two. Where spaces cannot be heard, a word is looked
    for among the letters said, wherever the spaces fell."""

    def __init__(self, said: list[str]):
        self.left = list(said)
        # The letters said, as pieces: a word taken from the middle of one leaves the letters on
        # either side apart, so that they do not run together into a word that was not said.
        self.pieces = None if current_language().spaces_heard else ["".join(said)]

    def take(self, words: list[str]) -> bool:
        """Whether all the words were heard; if they were, they are taken."""
        if self.pieces is not None:
            wanted = "".join(words)
            for i, piece in enumerate(self.pieces):
                if wanted in piece:
                    before, _, after = piece.partition(wanted)
                    self.pieces[i : i + 1] = [before, after]
                    return True
            return False
        if not all(word in self.left for word in words):
            return False
        for word in words:
            self.left.remove(word)
        return True


def _missing(said: list[str], wanted: list[str]) -> list[str]:
    heard = Heard(said)
    return [word for word in wanted if not heard.take([word])]


def _marked(text: str, answer: str) -> list[Piece]:
    """The words the learner wrote, each right or not beside the answer, and the places where
    words of it are missing."""
    wrote, wanted = as_written(text).split(), as_written(answer).split()
    # The last mark is no part of the last word: it may be missing.
    bare, bare_wanted = ([*words[:-1], words[-1].rstrip(END_MARKS)] for words in (wrote, wanted))
    pieces: list[Piece] = []
    for kind, start, end, wanted_start, wanted_end in SequenceMatcher(None, bare, bare_wanted, autojunk=False).get_opcodes():
        if kind == "insert":
            pieces.append(Piece(text="", right=False, missing=" ".join(wanted[wanted_start:wanted_end])))
        pieces.extend(Piece(text=word, right=kind == "equal") for word in wrote[start:end])
    return pieces


# What parts words: spaces, and the dashes between words, which are not heard.
BETWEEN_WORDS = re.compile(r"[\s\-‐‑–—…]+")


def _dictated_words(text: str) -> list[tuple[str, str]]:
    """The words of a sentence as written, each with what of it can be heard, spelling included:
    not its capitals, the marks around it, or whether a number is written as a figure."""
    words = []
    for word in BETWEEN_WORDS.split(as_written(text)):
        heard = re.sub(r"^\W+|\W+$", "", word.casefold()).replace("ё", "е")
        if heard:
            words.append((word, current_language().numbers.get(heard, heard)))
    return words


def dictated(text: str, sentence: str) -> tuple[int, list[Piece]]:
    """How much of a sentence the learner wrote down right as they heard it (0-100), and the words
    they wrote, each right or not, with the places where words are missing. Where spaces cannot be
    heard, its letters are compared, wherever the spaces are."""
    wrote, wanted = _dictated_words(text), _dictated_words(sentence)
    # What is compared, words or letters, each with the number of the word it is of.
    by_letter = not current_language().spaces_heard
    mine, theirs = (
        [(part, i) for i, (_, heard) in enumerate(words) for part in (heard if by_letter else [heard])]
        for words in (wrote, wanted)
    )
    matcher = SequenceMatcher(None, [part for part, _ in mine], [part for part, _ in theirs], autojunk=False)
    wrong: set[int] = set()
    missing: dict[int, str] = {}  # By the word it is missing before.
    right = 0
    for kind, start, end, wanted_start, wanted_end in matcher.get_opcodes():
        if kind == "equal":
            right += end - start
        elif kind != "insert":
            wrong.update(i for _, i in mine[start:end])
        elif 0 < start < len(mine) and mine[start - 1][1] == mine[start][1]:
            wrong.add(mine[start][1])  # Letters are missing within a word.
        else:
            before = mine[start][1] if start < len(mine) else len(wrote)
            left_out = sorted({i for _, i in theirs[wanted_start:wanted_end]})
            missing[before] = " ".join(wanted[i][0] for i in left_out)
    pieces: list[Piece] = []
    for i in range(len(wrote) + 1):
        if i in missing:
            pieces.append(Piece(text="", right=False, missing=missing[i]))
        if i < len(wrote):
            pieces.append(Piece(text=wrote[i][0], right=i not in wrong))
    whole = max(len(mine), len(theirs), 1)
    # Only a sentence that is all right is 100% right.
    return (100 if right == whole else min(99, int(100 * right / whole + 0.5))), pieces


# Where each kind of correction is stored, by the letter its id starts with: the table, and the
# column that holds the better sentence.
KINDS = {
    "m": ("messages", "correction_improved"),
    "p": ("pattern_mistakes", "improved"),
    "s": ("shadowing_mistakes", "improved"),
    "w": ("writing_mistakes", "improved"),
}
NOW = "strftime('%Y-%m-%dT%H:%M:%SZ', 'now')"


def _locate(correction_id: str) -> tuple[str, str, int]:
    """The table, the column of the better sentence, and the row a correction's id stands for."""
    kind, number = correction_id[:1], correction_id[1:]
    if kind not in KINDS or not number.isdecimal():
        raise HTTPException(status_code=404, detail="Correction not found")
    return (*KINDS[kind], int(number))


@router.get("/corrections", response_model=list[SavedCorrection])
def list_corrections() -> list[SavedCorrection]:
    """Every correction of the saved conversations, every sentence got wrong in pattern practice,
    every fix to a text written for a task, and every sentence of a video not said or written right after it, in the language being
    practised, newest first."""
    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT 'm' || m.id AS id, 'expression' AS kind, m.conversation_id, NULL AS pattern_id, NULL AS video,
                   NULL AS writing, NULL AS position, c.title, NULL AS prompt,
                   m.correction_original AS original, m.correction_improved AS improved,
                   m.correction_explanation AS explanation, m.practiced, m.practiced_at, m.written,
                   COALESCE(m.corrected_at, c.started_at) AS made_at, m.id AS row
            FROM messages m JOIN conversations c ON c.id = m.conversation_id
            WHERE m.correction_improved IS NOT NULL AND m.dismissed = 0 AND c.target = :target
            UNION ALL
            SELECT 'p' || id, 'expression', NULL, pattern_id, NULL, NULL, NULL, pattern, prompt, said, improved, explanation,
                   practiced, practiced_at, written, created_at, id
            FROM pattern_mistakes WHERE target = :target
            UNION ALL
            SELECT 's' || s.id, 'shadowing', NULL, NULL, l.video, NULL, l.position, s.title, NULL, s.said,
                   s.improved, s.explanation, s.practiced, s.practiced_at, s.written, s.created_at, s.id
            FROM shadowing_mistakes s LEFT JOIN video_lines l ON l.id = s.line
            WHERE s.target = :target
            UNION ALL
            SELECT 'w' || id, 'expression', NULL, NULL, NULL, writing, NULL, title, NULL, said, improved, explanation,
                   practiced, practiced_at, written, created_at, id
            FROM writing_mistakes WHERE target = :target
            ORDER BY made_at DESC, row DESC
            """,
            {"target": current_language().code},
        ).fetchall()
    return [SavedCorrection(**{key: row[key] for key in row.keys() if key not in ("made_at", "row")}) for row in rows]


@router.post("/corrections/{correction_id}/attempts", response_model=Attempt)
def attempt(correction_id: str, body: AttemptRequest) -> Attempt:
    """Check what the learner said or wrote against the better sentence; a match is counted as
    practice, for speaking and writing apart."""
    table, improved, row_id = _locate(correction_id)
    with get_connection() as conn:
        row = conn.execute(
            f"SELECT {improved} AS improved, practiced, written FROM {table} WHERE id = ? AND {improved} IS NOT NULL", (row_id,)
        ).fetchone()
        if row is None:
            raise HTTPException(status_code=404, detail="Correction not found")
        if body.mode == "writing":
            if table == "shadowing_mistakes":
                accuracy, marked = dictated(body.text, row["improved"])
                matched = accuracy == 100
            else:
                # The last mark may be missing on either side: a correction is often only a phrase.
                matched = written_alike(body.text, row["improved"]) or written_alike(row["improved"], body.text)
                marked = _marked(body.text, row["improved"])
            if matched:
                conn.execute(f"UPDATE {table} SET written = written + 1 WHERE id = ?", (row_id,))
            return Attempt(
                matched=matched,
                missing=[],
                marked=[] if matched else marked,
                practiced=row["written"] + matched,
            )
        said, wanted = _words(body.text), _words(row["improved"])
        matched = _contains(said, wanted)
        if matched:
            conn.execute(f"UPDATE {table} SET practiced = practiced + 1, practiced_at = {NOW} WHERE id = ?", (row_id,))
    return Attempt(
        matched=matched,
        missing=[] if matched else _missing(said, wanted),
        marked=[],
        practiced=row["practiced"] + matched,
    )


@router.delete("/corrections/{correction_id}", status_code=204)
def remove(correction_id: str) -> Response:
    """Take a correction off the list. One made in a conversation stays in that conversation, and one
    made in a text in its feedback."""
    table, improved, row_id = _locate(correction_id)
    with get_connection() as conn:
        if table == "messages":
            gone = conn.execute(
                f"UPDATE messages SET dismissed = 1 WHERE id = ? AND {improved} IS NOT NULL AND dismissed = 0",
                (row_id,),
            )
        else:
            gone = conn.execute(f"DELETE FROM {table} WHERE id = ?", (row_id,))
    if gone.rowcount == 0:
        raise HTTPException(status_code=404, detail="Correction not found")
    return Response(status_code=204)


def keep_mistake(pattern_id: str, pattern: str, prompt: str, said: str, improved: str, explanation: str) -> None:
    """Keep a sentence got wrong in pattern practice. A new wrong try at the same sentence
    replaces what was said, and it has to be practised again."""
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO pattern_mistakes (target, pattern_id, pattern, prompt, said, improved, explanation)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT (target, pattern_id, prompt) DO UPDATE SET
                pattern = excluded.pattern, said = excluded.said, improved = excluded.improved,
                explanation = excluded.explanation, practiced = 0, practiced_at = NULL,
                written = 0, created_at = strftime('%Y-%m-%dT%H:%M:%fZ', 'now')
            """,
            (current_language().code, pattern_id, pattern, prompt, said, improved, explanation),
        )
