"""Texts to read, written by the model at the learner's level, and kept to read again."""

import json

import pytest

from app import readings
from app.languages.german import GERMAN
from app.llm import LLMError

WRITTEN = {
    "title": "A Morning at the Market",
    "paragraphs": [
        ["Every Saturday, Mia goes to the market.", "She buys fresh bread and cheese."],
        ["The stalls are busy and loud.", "Mia likes the smell of the bakery."],
    ],
    "words": ["market", "fresh", "stalls", "bakery", "smell"],
}


@pytest.fixture
def model(monkeypatch):
    """The model writes every reading as `model.reply`."""

    def complete(system, user, **params):
        complete.calls.append((system, user))
        if isinstance(complete.reply, Exception):
            raise complete.reply
        return json.dumps(complete.reply)

    complete.calls = []
    complete.reply = WRITTEN
    monkeypatch.setattr(readings, "complete", complete)
    return complete


def write(client, topic="A market on Saturday", level="A2"):
    return client.post("/api/readings", json={"topic": topic, "level": level})


def test_a_reading_is_written_at_the_level_asked_for(client, model):
    response = write(client, level="B1")
    assert response.status_code == 201, response.text
    reading = response.json()
    assert reading["title"] == "A Morning at the Market"
    assert reading["level"] == "B1"
    assert reading["topic"] == "A market on Saturday"
    assert [[s["text"] for s in paragraph] for paragraph in reading["paragraphs"]] == WRITTEN["paragraphs"]
    system, user = model.calls[0]
    assert "B1" in system and "English" in system
    assert "A market on Saturday" in user



def test_a_text_is_written_like_the_reading_texts_of_the_exam_of_its_level(client, model):
    client.put("/api/language", json={"language": "de"})
    write(client, level="A2")
    system, _ = model.calls[0]
    assert "Goethe-Zertifikat A2" in system


def test_the_prompt_says_what_a_reader_of_the_level_can_read(client, model):
    write(client, level="A1")
    system, _ = model.calls[0]
    assert readings.READERS["A1"] in system and readings.READERS["B1"] not in system

def test_a_reading_is_kept_to_be_read_again(client, model):
    written = write(client).json()
    assert client.get(f"/api/readings/{written['id']}").json() == written
    (listed,) = client.get("/api/readings").json()
    assert {key: listed[key] for key in ("id", "title", "level", "topic")} == {
        key: written[key] for key in ("id", "title", "level", "topic")
    }


def test_the_readings_are_listed_newest_first(client, model):
    first = write(client).json()
    second = write(client, "A walk in the park").json()
    assert [r["id"] for r in client.get("/api/readings").json()] == [second["id"], first["id"]]


def test_each_sentence_of_a_reading_has_an_id_of_its_own(client, model):
    sentences = [s for paragraph in write(client).json()["paragraphs"] for s in paragraph]
    assert len({s["id"] for s in sentences}) == 4


def test_the_words_to_learn_are_those_that_are_in_the_text(client, model):
    model.reply = {**WRITTEN, "words": ["market", " Fresh ", "market", "volcano", ""]}
    assert write(client).json()["words"] == ["market", "Fresh"]


def test_the_words_of_recent_readings_are_not_asked_for_again(client, model):
    write(client)
    write(client, "A walk in the park")
    user = model.calls[1][1]
    assert all(word in user for word in WRITTEN["words"])


def test_readings_one_after_another_are_of_different_kinds(client, model):
    write(client)
    write(client)
    assert model.calls[0][0] != model.calls[1][0]



def test_the_kinds_of_text_are_those_of_the_exam_of_the_level(client, model):
    client.put("/api/language", json={"language": "de"})
    write(client, level="A1")
    write(client, level="A1")
    kinds = GERMAN.reading_levels["A1"].kinds
    assert kinds[0] in model.calls[0][0] and kinds[1] in model.calls[1][0]

def test_empty_sentences_and_paragraphs_are_left_out(client, model):
    model.reply = {**WRITTEN, "paragraphs": [["  ", "Every Saturday, Mia goes to the market. "], []]}
    reading = write(client).json()
    assert [[s["text"] for s in p] for p in reading["paragraphs"]] == [["Every Saturday, Mia goes to the market."]]


def test_a_reading_with_no_text_is_not_kept(client, model):
    model.reply = {**WRITTEN, "paragraphs": [[" "]]}
    assert write(client).status_code == 502
    assert client.get("/api/readings").json() == []


def test_a_failed_reading_is_reported_and_not_kept(client, model):
    model.reply = LLMError("The model is busy.")
    response = write(client)
    assert response.status_code == 502
    assert "The model is busy." in response.json()["detail"]
    assert client.get("/api/readings").json() == []


@pytest.mark.parametrize("body", [{"topic": "", "level": "A1"}, {"topic": "Cats", "level": "B3"}, {"topic": "Cats"}])
def test_a_reading_needs_a_topic_and_a_level(client, model, body):
    assert client.post("/api/readings", json=body).status_code == 422
    assert model.calls == []


def test_the_readings_of_one_language_are_not_shown_in_another(client, model):
    written = write(client).json()
    client.put("/api/language", json={"language": "de"})
    assert client.get("/api/readings").json() == []
    assert client.get(f"/api/readings/{written['id']}").status_code == 404


def test_a_reading_is_deleted(client, model):
    written = write(client).json()
    assert client.delete(f"/api/readings/{written['id']}").status_code == 204
    assert client.get("/api/readings").json() == []
    assert client.get(f"/api/readings/{written['id']}").status_code == 404
    assert client.delete(f"/api/readings/{written['id']}").status_code == 404


SUGGESTED = {"topics": ["주말 시장 구경", "새로 생긴 카페", "비 오는 날의 산책", "이웃과의 대화", "기차 여행"]}


def suggest(client, model, level="A2"):
    model.reply = SUGGESTED
    return client.post("/api/readings/suggestions", json={"level": level})


def test_topics_for_the_level_are_suggested_in_the_learners_language(client, model):
    client.put("/api/settings", json={"feedback_language": "Korean"})
    response = suggest(client, model, "B2")
    assert response.status_code == 200, response.text
    assert response.json() == SUGGESTED
    system, _ = model.calls[0]
    assert "B2" in system and "Korean" in system and "English" in system



def named(system: str, areas) -> list[str]:
    # Each area is a line of its own; "sport" must not be found in "transport".
    return [area for area in areas if f"\n- {area} —" in system]


def test_topics_are_suggested_from_five_of_the_areas_of_the_exam_of_the_level_each_from_its_own_angle(client, model):
    client.put("/api/language", json={"language": "de"})
    suggest(client, model, "B1")
    system, _ = model.calls[0]
    assert len(named(system, GERMAN.reading_levels["B1"].topics)) == 5
    assert sum(f"— {angle}" in system for angle in readings.ANGLES) >= 1


def test_the_areas_change_from_one_suggestion_to_the_next(client, model):
    areas = GERMAN.reading_levels["B1"].topics
    client.put("/api/language", json={"language": "de"})
    for _ in range(8):
        suggest(client, model, "B1")
    picked = {tuple(named(system, areas)) for system, _ in model.calls}
    assert len(picked) > 1


def test_topics_beyond_the_exam_come_from_any_area_of_life_and_knowledge(client, model):
    model.reply = SUGGESTED
    client.post("/api/readings/suggestions", json={"level": "A2", "scope": "any"})
    system, _ = model.calls[0]
    assert len(named(system, readings.ANY_AREAS)) == 5
    assert "exam" not in system


def test_topics_suggested_a_moment_ago_are_not_suggested_again(client, model):
    model.reply = SUGGESTED
    client.post("/api/readings/suggestions", json={"level": "A2", "shown": ["기차 여행", "이웃과의 대화"]})
    assert "기차 여행" in model.calls[0][1] and "이웃과의 대화" in model.calls[0][1]

def test_the_topics_of_earlier_readings_are_not_suggested_again(client, model):
    write(client)
    suggest(client, model)
    assert "A market on Saturday" in model.calls[-1][1]


def test_empty_suggestions_are_left_out(client, model):
    model.reply = {"topics": [" Cats ", "", "  "]}
    assert client.post("/api/readings/suggestions", json={"level": "A1"}).json() == {"topics": ["Cats"]}


def test_failed_suggestions_are_reported(client, model):
    model.reply = LLMError("The model is busy.")
    response = client.post("/api/readings/suggestions", json={"level": "A1"})
    assert response.status_code == 502
    assert "The model is busy." in response.json()["detail"]
