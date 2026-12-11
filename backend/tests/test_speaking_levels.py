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


def test_a_task_of_the_exam_lists_its_first_line_at_each_level(client):
    client.put("/api/language", json={"language": "de"})
    listed = topic(client, "Giving a short talk")
    speaking = LANGUAGES["de"].speaking_levels
    assert listed["openers"] == {level: speaking[level].openers["Giving a short talk"] for level in listed["levels"]}
    assert topic(client, "Small talk")["openers"] == {}


def test_a_conversation_at_a_level_opens_with_the_line_of_that_level(client):
    client.put("/api/language", json={"language": "de"})
    task = topic(client, "Giving a short talk")
    started = client.post("/api/conversations", json={"topic_id": task["id"], "level": "C2"}).json()
    assert started["messages"][0]["text"] == LANGUAGES["de"].speaking_levels["C2"].openers["Giving a short talk"]
