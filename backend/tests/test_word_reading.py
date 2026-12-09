"""The way back from a saved word to the sentence of the reading it was saved from."""

from app.db import get_connection, init_db
from tests.test_readings import model as reading_model  # noqa: F401
from tests.test_readings import write
from tests.test_word_lookup import CORTEX, SENTENCE, model  # noqa: F401

NOWHERE = {"reading_line": None, "reading": None, "reading_title": None}


def first_sentence(reading):
    return reading["paragraphs"][1][0]


def save(client, sentence, word="stalls"):
    body = {"word": word, "sentence": sentence["text"], "reading_line": sentence["id"]}
    response = client.post("/api/words", json=body)
    assert response.status_code == 201, response.text
    return response.json()


def place(word):
    return {key: word[key] for key in NOWHERE}


def test_a_word_saved_from_a_reading_leads_back_to_its_sentence(client, model, reading_model):
    reading = write(client).json()
    sentence = first_sentence(reading)
    expected = {"reading_line": sentence["id"], "reading": reading["id"], "reading_title": reading["title"]}
    assert place(save(client, sentence)) == expected
    assert [place(w) for w in client.get("/api/words").json()] == [expected]


def test_a_word_saved_elsewhere_leads_to_no_reading(client, model):
    response = client.post("/api/words", json={"word": "cortex", "sentence": SENTENCE})
    assert place(response.json()) == NOWHERE


def test_a_word_saved_again_without_its_reading_keeps_the_way_back(client, model, reading_model):
    sentence = first_sentence(write(client).json())
    first = save(client, sentence)
    again = client.post("/api/words", json={"word": "stalls", "sentence": sentence["text"]}).json()
    assert place(again) == place(first)


def test_a_word_outlives_its_reading_without_a_link_to_it(client, model, reading_model):
    reading = write(client).json()
    save(client, first_sentence(reading))
    assert client.delete(f"/api/readings/{reading['id']}").status_code == 204
    (word,) = client.get("/api/words").json()
    assert place(word) == NOWHERE
    assert word["meaning"] == CORTEX["meaning"]


def test_a_word_does_not_lead_to_a_reading_of_another_language(client, model, reading_model):
    sentence = first_sentence(write(client).json())
    client.put("/api/language", json={"language": "de"})
    assert place(save(client, sentence)) == NOWHERE


def test_a_word_does_not_lead_to_a_sentence_it_is_not_in(client, model, reading_model):
    reading = write(client).json()
    other = reading["paragraphs"][0][0]
    body = {"word": "cortex", "sentence": SENTENCE, "reading_line": other["id"]}
    assert place(client.post("/api/words", json=body).json()) == NOWHERE


def test_words_saved_before_readings_were_kept_are_still_there(client, model):
    client.post("/api/words", json={"word": "cortex", "sentence": SENTENCE})
    with get_connection() as conn:
        conn.execute("ALTER TABLE saved_words DROP COLUMN reading_line")
    init_db()
    init_db()
    (word,) = client.get("/api/words").json()
    assert place(word) == NOWHERE
