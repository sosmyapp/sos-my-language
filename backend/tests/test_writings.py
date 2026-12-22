"""Texts the learner writes: a task like those of the exam of a level, what they wrote, and the
feedback on it."""

import json
import re

import pytest

from app import writings
from app.db import get_connection, init_db
from app.languages import LANGUAGES, LEVELS
from app.languages.base import WRITING_KINDS
from app.languages.german import GERMAN
from app.llm import LLMError

TASK = {
    "title": "A Party You Missed",
    "instructions": ["Your friend Sam had a party last week.", "Write an email to Sam."],
    "points": ["Say sorry.", "Say why you did not come."],
    "material": [["Hi!", "Where were you?"], [" "]],
    "table": [],
    "pictures": [],
    "own": "친구 샘에게 이메일을 쓰세요.",
}
TEXT = "Hi Sam,\nI am sorry that I not came. I was ill."
FEEDBACK = {
    "summary": "잘 썼습니다.",
    "points": [{"number": 1, "verdict": "met", "note": "좋습니다."}, {"number": 2, "verdict": "partly", "note": "짧습니다."}],
    "structure": {"verdict": "met", "note": "좋습니다."},
    "style": {"verdict": "met", "note": "좋습니다."},
    "vocabulary": {"verdict": "partly", "note": "단순합니다."},
    "grammar": {"verdict": "partly", "note": "어순을 보세요."},
    "corrections": [{"original": "I not came", "improved": "I didn't come", "explanation": "과거 부정문입니다."}],
    "example": [["Hi Sam,"], ["I'm sorry I missed your party.", "I was ill."]],
}


@pytest.fixture
def model(monkeypatch):
    """The model answers with `model.task` when asked for a task and `model.feedback` for feedback."""

    def complete(system, user, **params):
        complete.calls.append((system, user))
        if "The learner's text:" in user:
            reply = complete.feedback
        else:
            reply = complete.topics if system.startswith("You suggest") else complete.task
        if isinstance(reply, Exception):
            raise reply
        return json.dumps(reply)

    complete.calls = []
    complete.task, complete.feedback = TASK, FEEDBACK
    complete.topics = {"topics": ["비 오는 날", " ", "첫 출근"]}
    monkeypatch.setattr(writings, "complete", complete)
    return complete


@pytest.fixture(autouse=True)
def reads_korean(client):
    client.put("/api/settings", json={"feedback_language": "Korean"})


def begin(client, level="B1", task=0, topic=""):
    return client.post("/api/writings", json={"level": level, "task": task, "topic": topic})


# The kinds of free writing, by their place in the list.
DIARY, STORY, OPINION, EXPLANATION, REVIEW, ANYTHING = range(6)


def begin_free(client, task=DIARY, level="B1", topic=""):
    return client.post("/api/writings", json={"level": level, "task": task, "free": True, "topic": topic})


def hand_in(client, writing_id, text=TEXT):
    return client.post(f"/api/writings/{writing_id}/feedback", json={"text": text})


# --- What the exams ask for --------------------------------------------------------------------


@pytest.mark.parametrize("language", LANGUAGES.values(), ids=lambda language: language.code)
def test_a_language_says_what_is_written_in_its_exam_at_every_level(language):
    assert list(language.writing_levels) == LEVELS
    assert language.writing_unit in ("words", "characters")
    for level in language.writing_levels.values():
        assert level.exam.strip() and level.guide.strip() and level.tasks
        for task in level.tasks:
            assert task.kind in WRITING_KINDS and task.guide.strip() and task.minutes > 0
            assert task.least > 0 and (task.most is None or task.most >= task.least)
            assert task.gives in ("", "text", "table", "pictures")
            # Only the tasks of an exam are named as parts of it.
            assert bool(task.part) == level.in_exam


@pytest.mark.parametrize("language", LANGUAGES.values(), ids=lambda language: language.code)
def test_the_tasks_of_a_level_are_told_apart_by_their_names(language):
    for name, level in language.writing_levels.items():
        kinds = [task.kind for task in level.tasks]
        assert len(set(kinds)) == len(kinds), f"{name}: {kinds}"


def test_the_tasks_of_each_level_are_listed_for_the_language_practised(client, german):
    listed = client.get("/api/writing-tasks").json()
    assert listed["unit"] == "words"
    assert [level["level"] for level in listed["levels"]] == LEVELS
    b1 = listed["levels"][2]
    assert b1["exam"] == "Goethe-Zertifikat B1" and b1["in_exam"] is True
    assert [(task["part"], task["least"], task["most"]) for task in b1["tasks"]] == [
        ("Aufgabe 1", 80, 80), ("Aufgabe 2", 80, 80), ("Aufgabe 3", 40, 40),
    ]


def test_a_level_whose_exam_has_no_writing_says_so(client, korean):
    listed = client.get("/api/writing-tasks").json()
    assert listed["unit"] == "characters"
    assert [level["in_exam"] for level in listed["levels"]] == [False, False, True, True, True, True]


# --- Getting a task ----------------------------------------------------------------------------


def test_a_task_is_made_like_the_one_of_the_exam(client, model, german):
    response = begin(client, "B1", 2)
    assert response.status_code == 201, response.text
    writing, task = response.json(), GERMAN.writing_levels["B1"].tasks[2]
    assert (writing["level"], writing["part"], writing["kind"]) == ("B1", task.part, task.kind)
    assert (writing["least"], writing["most"], writing["minutes"]) == (40, 40, 15)
    assert writing["task"]["title"] == TASK["title"] and writing["task"]["points"] == TASK["points"]
    assert writing["text"] == "" and writing["feedback"] is None
    system, _ = model.calls[0]
    assert "Goethe-Zertifikat B1" in system and task.guide in system and "Korean" in system


def test_empty_paragraphs_of_a_task_are_left_out(client, model):
    assert begin(client).json()["task"]["material"] == [["Hi!", "Where were you?"]]


def test_the_topic_asked_for_is_sent(client, model):
    begin(client, topic="A lost umbrella")
    assert "A lost umbrella" in model.calls[0][1]


def test_without_a_topic_the_tasks_before_are_not_asked_for_again(client, model):
    begin(client)
    begin(client)
    assert TASK["title"] not in model.calls[0][1] and TASK["title"] in model.calls[1][1]


def test_what_is_written_about_is_kept_out_of_the_own_language_when_it_is_the_one_practised(client, model):
    client.put("/api/settings", json={"feedback_language": "English"})
    assert begin(client).json()["task"]["own"] == ""


@pytest.mark.parametrize("body", [{"level": "B3", "task": 0}, {"level": "B1"}, {"level": "B1", "task": -1}])
def test_a_task_needs_a_level_and_its_number(client, model, body):
    assert client.post("/api/writings", json=body).status_code == 422


def test_a_task_the_level_does_not_have_is_refused(client, model):
    assert begin(client, task=99).status_code == 404
    assert model.calls == []


def test_a_task_without_the_figures_it_is_about_is_not_kept(client, model, korean):
    assert begin(client, "B1").status_code == 502
    model.task = {**TASK, "table": [{"label": "20대", "value": "60%"}]}
    assert begin(client, "B1").json()["task"]["table"] == [{"label": "20대", "value": "60%"}]


@pytest.mark.parametrize("reply", [LLMError("The model is busy."), {**TASK, "instructions": [" "]}])
def test_a_task_that_could_not_be_made_is_not_kept(client, model, reply):
    model.task = reply
    assert begin(client).status_code == 502
    assert client.get("/api/writings").json() == []


# --- Writing -----------------------------------------------------------------------------------


def test_a_draft_is_kept(client, model):
    writing = begin(client).json()
    assert client.put(f"/api/writings/{writing['id']}", json={"text": "Hi Sam,\n"}).status_code == 204
    assert client.get(f"/api/writings/{writing['id']}").json()["text"] == "Hi Sam,\n"


def test_the_writings_are_listed_newest_first_with_whether_they_were_handed_in(client, model):
    first, second = begin(client).json(), begin(client, "A2").json()
    hand_in(client, first["id"])
    listed = client.get("/api/writings").json()
    assert [(w["id"], w["level"], w["done"]) for w in listed] == [(second["id"], "A2", False), (first["id"], "B1", True)]
    assert listed[0]["title"] == TASK["title"]


def test_the_writings_of_one_language_are_not_shown_in_another(client, model):
    writing = begin(client).json()
    client.put("/api/language", json={"language": "de"})
    assert client.get("/api/writings").json() == []
    path = f"/api/writings/{writing['id']}"
    assert client.get(path).status_code == client.delete(path).status_code == 404
    assert client.put(path, json={"text": "x"}).status_code == hand_in(client, writing["id"]).status_code == 404


def test_a_writing_can_be_deleted(client, model):
    writing = begin(client).json()
    assert client.delete(f"/api/writings/{writing['id']}").status_code == 204
    assert client.get(f"/api/writings/{writing['id']}").status_code == 404


# --- Feedback ----------------------------------------------------------------------------------


def test_the_feedback_says_what_was_done_of_the_task(client, model):
    writing = begin(client).json()
    response = hand_in(client, writing["id"])
    assert response.status_code == 200, response.text
    done = response.json()
    assert done["text"] == TEXT and done["feedback"] == FEEDBACK
    assert client.get(f"/api/writings/{writing['id']}").json() == done
    system, user = model.calls[1]
    assert "Korean" in system and "B1" in system
    assert TEXT in user and all(point in user for point in TASK["points"])


def test_the_feedback_is_told_how_long_the_text_is(client, model):
    hand_in(client, begin(client).json()["id"])
    assert "The learner wrote 12 words" in model.calls[1][1]


def test_a_korean_text_is_measured_in_characters_with_its_spaces(client, model, korean):
    hand_in(client, begin(client, "A1").json()["id"], "저는 학생이에요.\n좋아요.")
    assert "The learner wrote 13 characters" in model.calls[1][1]


def test_only_corrections_of_what_was_written_are_kept(client, model):
    fix = FEEDBACK["corrections"][0]
    model.feedback = {
        **FEEDBACK,
        "corrections": [
            {**fix, "original": "never written"},
            {**fix, "original": "I was ill.", "improved": "I was ill."},
            {**fix, "original": "Hi Sam, I am sorry"},
        ],
    }
    done = hand_in(client, begin(client).json()["id"]).json()
    # The line break within the last one does not matter.
    assert [c["original"] for c in done["feedback"]["corrections"]] == ["Hi Sam, I am sorry"]


def test_notes_on_points_the_task_does_not_have_are_left_out(client, model):
    note = {"verdict": "met", "note": "좋습니다."}
    model.feedback = {**FEEDBACK, "points": [{"number": 2, **note}, {"number": 3, **note}, {"number": 2, **note}]}
    done = hand_in(client, begin(client).json()["id"]).json()
    assert [point["number"] for point in done["feedback"]["points"]] == [2]


def test_a_text_is_kept_when_the_feedback_fails(client, model):
    model.feedback = LLMError("The model is busy.")
    writing = begin(client).json()
    response = hand_in(client, writing["id"])
    assert response.status_code == 502 and "The model is busy." in response.json()["detail"]
    kept = client.get(f"/api/writings/{writing['id']}").json()
    assert kept["text"] == TEXT and kept["feedback"] is None


def test_a_text_is_handed_in_once(client, model):
    writing = begin(client).json()
    hand_in(client, writing["id"])
    assert hand_in(client, writing["id"]).status_code == 409
    assert client.put(f"/api/writings/{writing['id']}", json={"text": "Other"}).status_code == 409
    assert len(client.get("/api/corrections").json()) == 1


def test_an_empty_text_is_not_handed_in(client, model):
    assert hand_in(client, begin(client).json()["id"], " \n ").status_code == 422
    assert len(model.calls) == 1


# --- Practising the corrections ----------------------------------------------------------------


def test_the_corrections_are_practised_with_the_others(client, model):
    writing = begin(client).json()
    hand_in(client, writing["id"])
    (kept,) = client.get("/api/corrections").json()
    assert (kept["kind"], kept["writing"], kept["title"]) == ("expression", writing["id"], TASK["title"])
    assert (kept["original"], kept["improved"]) == ("I not came", "I didn't come")
    path = f"/api/corrections/{kept['id']}"
    tried = client.post(f"{path}/attempts", json={"text": "I didn't come", "mode": "writing"}).json()
    assert tried["matched"] is True and client.get("/api/corrections").json()[0]["written"] == 1
    assert client.delete(path).status_code == 204
    assert client.get("/api/corrections").json() == []
    # It stays in the feedback.
    assert client.get(f"/api/writings/{writing['id']}").json()["feedback"]["corrections"]


def test_the_corrections_outlive_the_writing(client, model):
    writing = begin(client).json()
    hand_in(client, writing["id"])
    client.delete(f"/api/writings/{writing['id']}")
    (kept,) = client.get("/api/corrections").json()
    assert kept["writing"] is None and kept["title"] == TASK["title"]


# --- Free writing ------------------------------------------------------------------------------


def test_the_same_kinds_of_free_writing_are_there_at_every_level(client, korean):
    levels = client.get("/api/writing-tasks").json()["levels"]
    for level in levels:
        assert [task["kind"] for task in level["free"]] == [
            "A diary entry", "A story", "An opinion", "An explanation", "A review", "Anything",
        ]
        assert all(task["part"] == "" and task["minutes"] == 0 for task in level["free"])
        # Every kind but the last has a length to go by, that grows with the level.
        assert [task["least"] > 0 for task in level["free"]] == [True] * 5 + [False]
    lengths = [level["free"][0]["least"] for level in levels]
    assert lengths == sorted(set(lengths))


def test_an_idea_for_free_writing_has_no_points_and_no_time(client, model):
    response = begin_free(client, STORY, topic="A lost umbrella")
    assert response.status_code == 201, response.text
    writing = response.json()
    assert (writing["free"], writing["kind"], writing["part"], writing["minutes"]) == (True, "A story", "", 0)
    assert writing["task"]["instructions"] and writing["task"]["points"] == writing["task"]["material"] == []
    system, user = model.calls[0]
    assert not re.search(r"\bexam\b", system) and "A lost umbrella" in user


def test_a_task_of_the_exam_is_not_free_writing(client, model):
    assert begin(client).json()["free"] is False


def test_anything_can_be_written_without_a_task(client, model):
    response = begin_free(client, ANYTHING)
    assert response.status_code == 201, response.text
    assert response.json()["task"]["instructions"] == [] and response.json()["title"] == ""
    assert model.calls == []


def test_what_was_written_without_a_task_is_named_after_its_first_line(client, model):
    writing = begin_free(client, ANYTHING).json()
    client.put(f"/api/writings/{writing['id']}", json={"text": "\n  " + "word " * 30 + "\nMore."})
    (listed,) = client.get("/api/writings").json()
    assert listed["title"].startswith("word word") and listed["title"].endswith("…") and len(listed["title"]) <= 61
    hand_in(client, writing["id"], "Hi Sam,\nI not came.")
    model_fix = client.get("/api/corrections").json()
    assert all(fix["title"] == "Hi Sam," for fix in model_fix) and model_fix


def test_the_feedback_on_free_writing_is_not_about_a_task(client, model):
    done = hand_in(client, begin_free(client, DIARY).json()["id"]).json()
    assert done["feedback"]["points"] == [] and done["feedback"]["corrections"]
    system, user = model.calls[1]
    assert not re.search(r"\bexam\b", system) and "their own text" in system
    assert TASK["instructions"][0] in user


def test_the_topics_suggested_suit_the_kind_and_are_others_than_before(client, model):
    body = {"level": "A2", "task": REVIEW, "shown": ["A film about bees"]}
    response = client.post("/api/writings/suggestions", json=body)
    assert response.status_code == 200, response.text
    assert response.json()["topics"] == ["비 오는 날", "첫 출근"]
    system, user = model.calls[0]
    assert "review" in system.lower() and "Korean" in system and "A film about bees" in user


def test_topics_that_could_not_be_suggested_are_reported(client, model):
    model.topics = LLMError("The model is busy.")
    response = client.post("/api/writings/suggestions", json={"level": "A2", "task": DIARY})
    assert response.status_code == 502 and "The model is busy." in response.json()["detail"]


@pytest.mark.parametrize("task", [ANYTHING, 99])
def test_topics_are_suggested_only_for_a_kind_that_has_one(client, model, task):
    assert client.post("/api/writings/suggestions", json={"level": "A2", "task": task}).status_code == 404


def test_texts_from_before_free_writing_are_tasks_of_the_exam(client, model):
    writing = begin(client).json()
    with get_connection() as conn:
        # Made as it was: older versions of SQLite cannot drop a column of a table with comments.
        columns = "id, target, level, part, kind, least, most, minutes, title, task, text, feedback, created_at"
        conn.executescript(
            f"""
            CREATE TABLE older AS SELECT {columns} FROM writings;
            DROP TABLE writings;
            CREATE TABLE writings (
                id INTEGER PRIMARY KEY AUTOINCREMENT, target TEXT NOT NULL, level TEXT NOT NULL, part TEXT NOT NULL,
                kind TEXT NOT NULL, least INTEGER NOT NULL, most INTEGER, minutes INTEGER NOT NULL,
                title TEXT NOT NULL, task TEXT NOT NULL, text TEXT NOT NULL DEFAULT '', feedback TEXT,
                created_at TEXT NOT NULL DEFAULT ''
            );
            INSERT INTO writings SELECT * FROM older;
            DROP TABLE older;
            """
        )
    init_db()
    init_db()
    assert client.get(f"/api/writings/{writing['id']}").json() == writing
