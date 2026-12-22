"""Dictation: a sentence of a video is written down as it was heard."""

import pytest

from app import videos
from app.videos import Snippet

SPEECH = [
    Snippet(0.0, 4.0, "Well, I don't have 3 long-term plans."),
    Snippet(4.0, 4.0, "Write and speak at the same time."),
]


@pytest.fixture
def video(client, monkeypatch):
    monkeypatch.setattr(videos, "_transcript", lambda video_id: (SPEECH, "en", False))
    monkeypatch.setattr(videos, "_about", lambda video_id: ("How to learn", "A channel"))
    return client.post("/api/videos", json={"url": "https://youtu.be/UF8uR6Z6KLc"}).json()


def dictate(client, line: dict, text: str) -> dict:
    response = client.post(f"/api/video-lines/{line['id']}/dictations", json={"text": text})
    assert response.status_code == 200, response.text
    return response.json()


def pieces(result: dict) -> list[tuple]:
    return [(piece["text"], piece["right"], piece["missing"]) for piece in result["marked"]]


def corrections(client) -> list[dict]:
    return client.get("/api/corrections").json()


def test_a_sentence_written_as_heard_is_right(client, video):
    result = dictate(client, video["lines"][1], "Write and speak at the same time.")
    assert (result["matched"], result["accuracy"], result["marked"]) == (True, 100, [])


def test_what_cannot_be_heard_is_not_checked(client, video):
    # Capitals, punctuation, hyphens, and whether a number is written as a figure.
    assert dictate(client, video["lines"][0], "well i don’t have three long term plans")["matched"] is True


def test_spelling_is_checked(client, video):
    result = dictate(client, video["lines"][1], "Rite and speak at same time")
    assert result["matched"] is False
    assert pieces(result) == [
        ("Rite", False, ""), ("and", True, ""), ("speak", True, ""), ("at", True, ""),
        ("", False, "the"), ("same", True, ""), ("time", True, ""),
    ]
    assert result["accuracy"] == 71
    assert dictate(client, video["lines"][0], "well i dont have 3 long-term plans")["matched"] is False


def test_a_word_too_many_is_not_right(client, video):
    result = dictate(client, video["lines"][1], "Write and speak at the same time again")
    assert result["matched"] is False and result["accuracy"] < 100
    assert pieces(result)[-1] == ("again", False, "")


def test_marks_alone_are_no_words(client, video):
    result = dictate(client, video["lines"][1], "...")
    assert (result["matched"], result["accuracy"]) == (False, 0)


def test_the_best_score_is_kept_apart_from_speaking(client, video):
    line = video["lines"][1]
    dictate(client, line, "Write and speak at the same time")
    worse = dictate(client, line, "Write")
    assert (worse["written"], worse["best_written"]) == (2, 100)
    kept = client.get(f"/api/videos/{video['id']}").json()["lines"][1]
    assert (kept["written"], kept["best_written"], kept["shadowed"], kept["best"]) == (2, 100, 0, None)


def test_only_a_saved_sentence_can_be_dictated(client):
    assert client.post("/api/video-lines/999/dictations", json={"text": "Hello"}).status_code == 404


def test_a_sentence_not_written_right_is_listed_with_the_corrections(client, video):
    dictate(client, video["lines"][1], "Rite and speak")
    [mistake] = corrections(client)
    assert (mistake["kind"], mistake["improved"]) == ("shadowing", "Write and speak at the same time.")
    # Nothing was said, so there is nothing that was heard.
    assert (mistake["original"], mistake["explanation"]) == ("", "")
    assert (mistake["video"], mistake["position"], mistake["title"]) == (video["id"], 1, "How to learn")
    # There it is written as heard, too: capitals and marks do not count, spelling does.
    path = f"/api/corrections/{mistake['id']}/attempts"
    wrong = client.post(path, json={"text": "rite and speak at the same time", "mode": "writing"}).json()
    assert wrong["matched"] is False and wrong["marked"][0] == {"text": "rite", "right": False, "missing": ""}
    right = client.post(path, json={"text": "write and speak at the same time", "mode": "writing"}).json()
    assert (right["matched"], right["marked"], right["practiced"]) == (True, [], 1)


def test_a_sentence_written_right_is_not_listed(client, video):
    dictate(client, video["lines"][1], "write and speak at the same time")
    assert corrections(client) == []


def test_a_wrong_dictation_keeps_what_was_said(client, video):
    line = video["lines"][1]
    client.post(f"/api/video-lines/{line['id']}/attempts", json={"text": "Write and speak at the time"})
    path = f"/api/corrections/{corrections(client)[0]['id']}/attempts"
    client.post(path, json={"text": line["text"]})
    client.post(path, json={"text": line["text"], "mode": "writing"})
    dictate(client, line, "Rite")
    [mistake] = corrections(client)
    assert (mistake["original"], mistake["explanation"]) == ("Write and speak at the time", "Not heard: “same”.")
    # It has to be written again, not said again.
    assert (mistake["practiced"], mistake["written"]) == (1, 0)
