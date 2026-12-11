"""Conversations held at a level, as the speaking part of the language's exam of the level asks,
and the built-in topics that practise the tasks of that exam, level by level."""

import json

import pytest

from app import conversation
from app.db import EXAM_TASKS, SEED_TOPICS
from app.languages import LANGUAGES
from app.languages.base import LEVELS


@pytest.fixture
def model(monkeypatch):
    def complete(system, user, **params):
        complete.system = system
        return json.dumps({"reply": "Fine.", "correction": None})

    monkeypatch.setattr(conversation, "complete", complete)
    return complete


def topic(client, title: str) -> dict:
    return next(t for t in client.get("/api/topics").json() if t["title"] == title)


def reply(client, topic_id: int, level: str | None = None) -> None:
    body = {"topic_id": topic_id} | ({"level": level} if level else {})
    started = client.post("/api/conversations", json=body)
    assert started.status_code == 201, started.text
    client.post(f"/api/conversations/{started.json()['id']}/messages", json={"text": "Hello."})
    assert client.post(f"/api/conversations/{started.json()['id']}/reply").status_code == 200
    return started.json()


def test_every_language_says_how_its_exam_speaks_at_every_level():
    titles = {title for title, _ in EXAM_TASKS}
    for language in LANGUAGES.values():
        assert set(language.speaking_levels) == set(LEVELS), language.code
        for level, speaking in language.speaking_levels.items():
            assert speaking.guide.strip(), (language.code, level)
            assert speaking.tasks and set(speaking.tasks) <= titles, (language.code, level)


def test_the_tasks_of_the_exams_are_built_in_topics_in_every_language():
    for title, _ in EXAM_TASKS:
        assert (title, dict(EXAM_TASKS)[title], "Exam") in SEED_TOPICS
        for language in LANGUAGES.values():
            assert language.openers[title].strip(), (language.code, title)


def test_a_task_of_the_exam_is_listed_with_the_levels_it_is_asked_at(client):
    client.put("/api/language", json={"language": "de"})
    assert topic(client, "Planning something together")["levels"] == ["A2", "B1"]
    assert topic(client, "Small talk")["levels"] == []


def test_a_conversation_is_held_at_the_level_it_was_started_at(client, model):
    client.put("/api/language", json={"language": "de"})
    started = reply(client, topic(client, "Planning something together")["id"], "B1")
    assert started["level"] == "B1"
    assert LANGUAGES["de"].speaking_levels["B1"].guide in model.system
    assert "slightly above" not in model.system


def test_a_conversation_is_held_at_the_learners_level_when_none_was_chosen(client, model):
    client.put("/api/settings", json={"level": "A2"})
    started = reply(client, topic(client, "Small talk")["id"])
    assert started["level"] == "A2"
    assert LANGUAGES["en"].speaking_levels["A2"].guide in model.system


def test_a_conversation_without_a_level_is_held_slightly_above_the_learner(client, model):
    started = reply(client, topic(client, "Small talk")["id"])
    assert started["level"] is None
    assert "slightly above" in model.system


def test_only_a_known_level_can_be_chosen(client):
    assert client.post("/api/conversations", json={"topic_id": 1, "level": "D9"}).status_code == 422


def test_every_task_of_a_level_opens_with_a_line_of_its_own_level():
    for language in LANGUAGES.values():
        for level, speaking in language.speaking_levels.items():
            assert all(speaking.openers[task].strip() for task in speaking.tasks), (language.code, level)


def test_every_level_names_its_exam_and_every_task_its_part():
    for language in LANGUAGES.values():
        for level, speaking in language.speaking_levels.items():
            assert speaking.exam.strip(), (language.code, level)
            for title, task in speaking.tasks.items():
                assert task.part.strip() and task.seconds >= 0, (language.code, level, title)


def test_a_card_shows_a_scene_figures_a_text_or_points():
    for language in LANGUAGES.values():
        for level, speaking in language.speaking_levels.items():
            for title, task in speaking.tasks.items():
                if task.card is None:
                    continue
                where = (language.code, level, title)
                assert task.card.kind in ("scene", "data", "text", "points"), where
                assert task.card.lines and all(line.strip() for line in task.card.lines), where
                if task.card.kind == "data":
                    assert all(" | " in row for row in task.card.lines[1:]), where


def test_a_task_that_shows_something_in_the_exam_has_a_card():
    for language in LANGUAGES.values():
        for level, speaking in language.speaking_levels.items():
            for title in ("Describing a scene", "Explaining data", "Talking about a text"):
                if title in speaking.tasks:
                    assert speaking.tasks[title].card is not None, (language.code, level, title)


def test_a_task_of_the_exam_lists_how_it_goes_at_each_level(client):
    client.put("/api/language", json={"language": "en"})
    listed = topic(client, "Describing a scene")
    task = LANGUAGES["en"].speaking_levels["B2"].tasks["Describing a scene"]
    assert listed["tasks"]["B2"] == {
        "exam": LANGUAGES["en"].speaking_levels["B2"].exam,
        "part": task.part,
        "seconds": task.seconds,
        "opener": task.opener,
        "card": {"kind": task.card.kind, "lines": list(task.card.lines)},
    }
    assert set(listed["tasks"]) == set(listed["levels"])
    assert topic(client, "Small talk")["tasks"] == {}


def test_the_tutor_knows_the_card_the_learner_sees(client):
    client.put("/api/language", json={"language": "en"})
    task = topic(client, "Describing a scene")
    started = client.post("/api/conversations", json={"topic_id": task["id"], "level": "B1"}).json()
    card = LANGUAGES["en"].speaking_levels["B1"].tasks["Describing a scene"].card
    assert all(line in started["background"] for line in card.lines)


def test_a_scene_is_shown_in_the_learners_own_language(client, monkeypatch):
    from app import topics

    def complete(system, user, **params):
        complete.user = user
        return json.dumps({"lines": ["공원", "개 한 마리"]})

    monkeypatch.setattr(topics, "complete", complete)
    client.put("/api/settings", json={"feedback_language": "Korean"})
    shown = client.post("/api/topics/scene", json={"lines": ["A park", "A dog"]})
    assert shown.status_code == 200, shown.text
    assert shown.json() == {"lines": ["공원", "개 한 마리"]}
    assert "A dog" in complete.user


def test_a_scene_stays_as_it_is_when_it_cannot_be_written_again(client, monkeypatch):
    from app import topics

    monkeypatch.setattr(topics, "complete", lambda system, user, **params: json.dumps({"lines": ["하나뿐"]}))
    client.put("/api/settings", json={"feedback_language": "Japanese"})
    assert client.post("/api/topics/scene", json={"lines": ["A park", "A dog"]}).json() == {"lines": ["A park", "A dog"]}


def test_a_scene_in_english_is_not_sent_to_the_model_for_an_english_speaker(client, monkeypatch):
    from app import topics

    monkeypatch.setattr(topics, "complete", lambda *args, **params: pytest.fail("no request expected"))
    client.put("/api/settings", json={"feedback_language": "English"})
    assert client.post("/api/topics/scene", json={"lines": ["A park"]}).json() == {"lines": ["A park"]}


def test_a_conversation_at_a_level_opens_with_the_line_of_that_level(client):
    client.put("/api/language", json={"language": "de"})
    task = topic(client, "Giving a short talk")
    started = client.post("/api/conversations", json={"topic_id": task["id"], "level": "C2"}).json()
    assert started["messages"][0]["text"] == LANGUAGES["de"].speaking_levels["C2"].openers["Giving a short talk"]


def test_a_database_from_before_calls_the_picture_task_a_scene(client):
    from app.db import get_connection, init_db

    with get_connection() as conn:
        conn.execute("UPDATE topics SET title = 'Describing a picture', situation = 'old' WHERE title = 'Describing a scene'")
    init_db()
    titles = [t["title"] for t in client.get("/api/topics").json()]
    assert "Describing a scene" in titles and "Describing a picture" not in titles
    assert topic(client, "Describing a scene")["situation"] == dict(EXAM_TASKS)["Describing a scene"]
