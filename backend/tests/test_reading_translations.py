"""The sentences of a text to read, translated into the learner's language when asked for."""

import json
import re

import pytest

from app import readings, translations
from app.db import get_connection
from app.llm import LLMError

WRITTEN = {
    "title": "A Morning at the Market",
    "paragraphs": [
        ["Every Saturday, Mia goes to the market.", "She buys fresh bread and cheese."],
        ["The stalls are busy and loud."],
    ],
    "words": ["market", "fresh"],
}


@pytest.fixture
def written(monkeypatch):
    """The model writes every reading as WRITTEN."""
    monkeypatch.setattr(readings, "complete", lambda system, user, **params: json.dumps(WRITTEN))


@pytest.fixture
def model(monkeypatch):
    """The model "translates" each numbered sentence it is sent as "<language>: <sentence>"."""

    def complete(system, user, **params):
        complete.calls.append((system, user))
        if complete.fail:
            raise LLMError("The model is down.")
        language = re.search(r"into (\w+)", system).group(1)
        found = re.findall(r"^\[(\d+)\] (.+)$", user, flags=re.MULTILINE)
        words = [] if complete.no_words else re.findall(r"^- (.+)$", user, flags=re.MULTILINE)
        return json.dumps(
            {
                "translations": [{"id": int(i), "text": f"{language}: {text}"} for i, text in found],
                "words": [{"word": word, "meaning": f"{language}: {word}"} for word in words],
            }
        )

    complete.calls = []
    complete.fail = False
    complete.no_words = False
    monkeypatch.setattr(translations, "complete", complete)
    return complete


def write(client) -> dict:
    response = client.post("/api/readings", json={"topic": "A market", "level": "A2"})
    assert response.status_code == 201, response.text
    return response.json()


def translate(client, reading: dict):
    return client.post(f"/api/readings/{reading['id']}/translations")


def test_every_sentence_of_a_text_is_translated_into_the_feedback_language(client, written, model):
    client.put("/api/settings", json={"feedback_language": "Korean"})
    reading = write(client)
    response = translate(client, reading)
    assert response.status_code == 200, response.text
    sentences = [s for paragraph in reading["paragraphs"] for s in paragraph]
    assert response.json() == {
        "language": "Korean",
        "lines": [{"line": s["id"], "text": f"Korean: {s['text']}"} for s in sentences],
        "missing": 0,
        "words": [{"word": "market", "meaning": "Korean: market"}, {"word": "fresh", "meaning": "Korean: fresh"}],
    }
    system, user = model.calls[0]
    assert "English" in system and "A Morning at the Market" in user


def test_a_text_is_translated_once_for_each_language(client, written, model):
    client.put("/api/settings", json={"feedback_language": "Korean"})
    reading = write(client)
    translate(client, reading)
    assert translate(client, reading).json()["lines"][0]["text"].startswith("Korean: ")
    assert len(model.calls) == 1
    client.put("/api/settings", json={"feedback_language": "Japanese"})
    assert translate(client, reading).json()["lines"][0]["text"].startswith("Japanese: ")
    assert len(model.calls) == 2


def test_there_is_nothing_to_translate_a_text_into_in_its_own_language(client, written, model):
    client.put("/api/settings", json={"feedback_language": "English"})
    assert translate(client, write(client)).status_code == 422
    assert model.calls == []


def test_a_translation_of_a_text_that_cannot_be_written_is_reported(client, written, model):
    client.put("/api/settings", json={"feedback_language": "Korean"})
    model.fail = True
    assert translate(client, write(client)).status_code == 502


def test_only_a_text_of_the_language_practised_is_translated(client, written, model):
    client.put("/api/settings", json={"feedback_language": "Korean"})
    reading = write(client)
    assert client.post("/api/readings/999/translations").status_code == 404
    client.put("/api/language", json={"language": "de"})
    assert translate(client, reading).status_code == 404
    assert model.calls == []


def test_deleting_a_text_deletes_its_translations(client, written, model):
    client.put("/api/settings", json={"feedback_language": "Korean"})
    reading = write(client)
    translate(client, reading)
    client.delete(f"/api/readings/{reading['id']}")
    with get_connection() as conn:
        assert conn.execute("SELECT COUNT(*) FROM reading_translations").fetchone()[0] == 0
        assert conn.execute("SELECT COUNT(*) FROM reading_word_meanings").fetchone()[0] == 0


def test_the_meanings_of_the_words_to_learn_are_asked_for_with_the_sentences(client, written, model):
    client.put("/api/settings", json={"feedback_language": "Korean"})
    reading = write(client)
    translate(client, reading)
    (call,) = model.calls
    assert "- market" in call[1] and "[" in call[1]
    assert translate(client, reading).json()["words"][0] == {"word": "market", "meaning": "Korean: market"}
    assert len(model.calls) == 1


def test_meanings_missing_from_a_text_translated_before_are_asked_for_on_their_own(client, written, model):
    client.put("/api/settings", json={"feedback_language": "Korean"})
    reading = write(client)
    model.no_words = True
    assert translate(client, reading).json()["words"] == []
    model.no_words = False
    assert len(translate(client, reading).json()["words"]) == 2
    _, user = model.calls[1]
    assert "- market" in user and not re.search(r"^\[\d+\]", user, flags=re.MULTILINE)
