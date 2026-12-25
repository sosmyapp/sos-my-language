"""Moving what the learner keeps to another device: one file, added to what is there."""

import json
import shutil

import pytest

from app.db import choose_language, get_connection, init_db
from app.paths import DATA_DIR

NOW = "2026-12-20T10:00:00.000Z"
LATER = "2026-12-21T10:00:00.000Z"
VIDEO = "abcdefghijk"
EXPLAINED = {
    "lemma": "go", "forms": "went, gone", "pronunciation": "ɡoʊ", "phrase": "", "part_of_speech": "verb",
    "meaning": "to move", "translation": "", "in_translation": "",
}  # fmt: skip
TASK = {"title": "A letter", "instructions": ["Write."], "points": [], "material": [], "table": [], "pictures": [], "own": ""}
NOTE = {"verdict": "met", "note": "Fine."}
FEEDBACK = {
    "summary": "Well done.", "points": [], "structure": NOTE, "style": NOTE, "vocabulary": NOTE, "grammar": NOTE,
    "corrections": [], "example": [],
}  # fmt: skip


def add(table, **values):
    """Adds a row as the app keeps it, and gives its id."""
    with get_connection() as conn:
        names, marks = ", ".join(f'"{name}"' for name in values), ", ".join("?" * len(values))
        return conn.execute(f"INSERT INTO {table} ({names}) VALUES ({marks})", tuple(values.values())).lastrowid


def rows(query, *values):
    with get_connection() as conn:
        return [tuple(row) for row in conn.execute(query, values)]


def add_video(target="en", **line):
    video = add("videos", target=target, video_id=VIDEO, title="A talk", language="en")
    first = add("video_lines", video=video, position=0, start=0.0, end=1.5, text="Hello there.")
    second = add("video_lines", video=video, position=1, start=1.5, end=3.0, text="I went home.", **line)
    return first, second


def add_word(**values):
    word = {"target": "en", "headword": "go", "word": "went", "sentence": "I went home.", "saved_at": NOW, **EXPLAINED}
    return add("saved_words", **{**word, **values})


def add_conversation(*lines, target="en", **values):
    conversation = add(
        "conversations", **{"target": target, "title": "Small talk", "situation": "At work.", "started_at": NOW, **values}
    )
    for i, text in enumerate(lines):
        add("messages", conversation_id=conversation, role="learner" if i % 2 else "tutor", text=text)
    return conversation


def add_reading():
    reading = add(
        "readings", target="en", level="B1", kind="a story", topic="Home", title="Home", words='["home"]', created_at=NOW
    )
    sentence = add("reading_sentences", reading=reading, paragraph=0, position=0, text="I went home.")
    add("reading_translations", sentence=sentence, language="Korean", text="집에 갔다.")
    add("reading_word_meanings", reading=reading, language="Korean", word="home", meaning="집")
    return reading, sentence


def add_writing(text="", feedback=None):
    return add(
        "writings", target="en", level="B1", part="Part 1", kind="A letter", least=50, minutes=10, title="A letter",
        task=json.dumps(TASK), text=text, feedback=json.dumps(feedback) if feedback else None, created_at=NOW,
    )  # fmt: skip


def use_another_device(before=3):
    """What is kept from here on is on another device, where ids stand for other things."""
    shutil.rmtree(DATA_DIR)
    init_db()
    choose_language("en")
    for i in range(before):
        video = add("videos", target="de", video_id=f"other-{i:05}", title="Other", language="de")
        add("video_lines", video=video, position=0, start=0, end=1, text="Etwas anderes.")
        add("own_patterns", target="de", pattern=f"Muster {i}", use="Testing", example="Etwas.")


def export(client):
    response = client.get("/api/backup")
    assert response.status_code == 200
    return response.json()


def restore(client, backup, settings=False):
    text = backup if isinstance(backup, str) else json.dumps(backup)
    return client.post("/api/backup", json={"text": text, "settings": settings})


def restored(client, backup, settings=False):
    response = restore(client, backup, settings)
    assert response.status_code == 200, response.text
    return response.json()


def test_a_backup_says_what_it_is(client):
    backup = export(client)
    assert (backup["format"], backup["version"]) == ("sos-my-language-backup", 1)


def test_a_backup_holds_every_language_practised(client):
    add_conversation("Hello!", target="en")
    add_conversation("Hallo!", target="de")
    assert [kept["target"] for kept in export(client)["conversations"]] == ["en", "de"]


def test_the_key_and_the_model_are_not_in_a_backup(client):
    add("settings", key="llm_api_key", value="a-secret-key")
    add("settings", key="llm_model", value="gemini/some-model")
    text = json.dumps(export(client))
    assert "a-secret-key" not in text and "some-model" not in text


def test_built_in_topics_are_not_in_a_backup(client):
    add("topics", target="en", title="My topic", situation="Here.", opener="Hi!", custom=1)
    assert [topic["title"] for topic in export(client)["topics"]] == ["My topic"]


def test_a_word_explained_before_translations_were_kept_is_left_out(client):
    old = {key: EXPLAINED[key] for key in ("lemma", "phrase", "part_of_speech", "meaning")}
    for word, explained in (("went", EXPLAINED), ("home", old)):
        add("word_lookups", target="en", language="Korean", word=word, sentence="I went home.", explained=json.dumps(explained))
    assert [kept["word"] for kept in export(client)["lookups"]] == ["went"]


def fill():
    """Something of everything the learner can keep, with what refers to what."""
    add("topics", target="en", title="My topic", situation="Here.", opener="Hi!", custom=1)
    topic = rows("SELECT id FROM topics WHERE title = 'My topic'")[0][0]
    conversation = add_conversation("Hello!", "I goed home.", topic_id=topic, level="B1", mode="writing", review=json.dumps({"summary": "Good."}))
    with get_connection() as conn:
        conn.execute(
            "UPDATE messages SET correction_original = 'goed', correction_improved = 'went', correction_explanation = 'Irregular.',"
            " corrected_at = ?, practiced = 2, practiced_at = ?, clarity = 80, unclear_words = '[\"home\"]', words_per_minute = 90"
            " WHERE conversation_id = ? AND role = 'learner'",
            (NOW, NOW, conversation),
        )
    _, line = add_video(shadowed=3, best=90, written=1, best_written=70)
    add("line_translations", line=line, language="Korean", text="집에 갔다.")
    _, sentence = add_reading()
    add_word(line=line, reading_line=sentence)
    add("word_lookups", target="en", language="Korean", word="went", sentence="I went home.", explained=json.dumps(EXPLAINED))
    writing = add_writing("Dear Sir", FEEDBACK)
    own = add("own_patterns", target="en", pattern="I went + place", use="Saying where", example="I went home.", line=line, created_at=NOW)
    for pattern in (f"own-{own}", "used-to"):
        add("pattern_progress", target="en", pattern_id=pattern, sessions=2, last_correct=4, last_total=5, practiced_at=NOW)
    mistake = {"target": "en", "said": "I goed", "improved": "I went", "created_at": NOW}
    add("pattern_mistakes", **mistake, pattern_id=f"own-{own}", pattern="I went + place", prompt="집에 갔다.")
    add("shadowing_mistakes", **mistake, line=line, title="A talk", explanation="Not heard: went.")
    add("writing_mistakes", **mistake, writing=writing, title="A letter", explanation="Irregular.")
    add("shadowing_attempts", target="en", line=line, sentence="I went home.", said="I home", accuracy=67, created_at=NOW)


def meant(backup):
    """A backup with what each id stands for in its place, to compare those of two devices."""
    lines = {line["id"]: (video["video_id"], line["position"]) for video in backup["videos"] for line in video["lines"]}
    sentences = {s["id"]: (r["title"], s["paragraph"], s["position"]) for r in backup["readings"] for s in r["sentences"]}
    writings = {writing["id"]: writing["title"] for writing in backup["writings"]}
    patterns = {f"own-{pattern['id']}": pattern["pattern"] for pattern in backup["patterns"]}
    stands_for = {"id": {}, "line": lines, "reading_line": sentences, "writing": writings, "pattern_id": patterns}

    def named(value):
        if isinstance(value, list):
            return [named(item) for item in value]
        if not isinstance(value, dict):
            return value
        return {
            key: (stands_for[key].get(item, item) if key != "id" else None) if key in stands_for else named(item)
            for key, item in value.items()
        }

    mine = named(backup)
    for part in ("videos", "patterns"):
        mine[part] = [kept for kept in mine[part] if kept["target"] == "en"]  # Not those of `use_another_device`.
    return mine


def test_everything_is_there_on_another_device(client):
    fill()
    backup = export(client)
    use_another_device()
    assert restored(client, backup) == {"conversations": 1, "videos": 1, "readings": 1, "writings": 1, "words": 1}
    there = export(client)
    assert there["words"][0]["line"] != backup["words"][0]["line"]
    assert there["patterns"][-1]["id"] != backup["patterns"][0]["id"]
    assert meant(there) == meant(backup)


def test_a_backup_restored_again_adds_nothing(client):
    fill()
    backup = export(client)
    use_another_device()
    restored(client, backup)
    once = export(client)
    assert set(restored(client, backup).values()) == {0}
    assert export(client) == once


def test_restoring_on_the_same_device_changes_nothing(client):
    fill()
    backup = export(client)
    restored(client, backup)
    assert export(client) == backup


def test_what_is_kept_here_stays(client):
    add_conversation("Hello!")
    backup = export(client)
    use_another_device(before=0)
    add_conversation("Good evening!", title="Dinner")
    add_word()
    restored(client, backup)
    assert rows("SELECT title FROM conversations ORDER BY id") == [("Dinner",), ("Small talk",)]
    assert len(rows("SELECT id FROM saved_words")) == 1


def test_a_conversation_that_went_on_elsewhere_goes_on_here(client):
    add_conversation("Hello!", "Hi.", "How are you?", "Fine.", "Good.", review=json.dumps({"summary": "All of it."}))
    backup = export(client)
    use_another_device()
    add_conversation("Hello!", "Hi.", "How are you?", review=json.dumps({"summary": "The start."}))
    assert restored(client, backup)["conversations"] == 0
    (kept,) = export(client)["conversations"]
    assert [message["text"] for message in kept["messages"]] == ["Hello!", "Hi.", "How are you?", "Fine.", "Good."]
    assert kept["review"]["summary"] == "All of it."


def test_a_conversation_that_went_on_in_both_stays_as_it_is_here(client):
    add_conversation("Hello!", "Hi.", "How are you?", "Fine.", "Good.")
    backup = export(client)
    use_another_device()
    add_conversation("Hello!", "Hi.", "How are you?", "Tired.")
    restored(client, backup)
    assert [text for (text,) in rows("SELECT text FROM messages ORDER BY id")][-1] == "Tired."


def test_practice_counts_as_where_it_went_further(client):
    add_conversation("Hello!", "Hi.")
    add_video(shadowed=5, best=80, written=1, best_written=60)
    backup = export(client)
    backup["conversations"][0]["messages"][1].update(practiced=1, written=4, practiced_at=LATER)
    use_another_device()
    conversation = add_conversation("Hello!")
    add("messages", conversation_id=conversation, role="learner", text="Hi.", practiced=3, practiced_at=NOW)
    add_video(shadowed=2, best=95)
    restored(client, backup)
    assert rows("SELECT practiced, written, practiced_at FROM messages WHERE role = 'learner'") == [(3, 4, LATER)]
    assert rows("SELECT shadowed, best, written, best_written FROM video_lines WHERE text = 'I went home.'") == [(5, 95, 1, 60)]


def test_a_draft_is_replaced_by_the_text_handed_in(client):
    add_writing("Dear Sir, thank you.", FEEDBACK)
    backup = export(client)
    use_another_device()
    add_writing("Dear")
    restored(client, backup)
    (kept,) = export(client)["writings"]
    assert (kept["text"], kept["feedback"]["summary"]) == ("Dear Sir, thank you.", "Well done.")


@pytest.mark.parametrize(
    ("here", "there", "after"),
    [("", "Dear Sir", "Dear Sir"), ("Dear", "Dear Sir", "Dear Sir"), ("Dear Madam", "Dear Sir", "Dear Madam")],
)
def test_a_draft_goes_on_but_is_never_lost(client, here, there, after):
    add_writing(there)
    backup = export(client)
    use_another_device()
    add_writing(here)
    restored(client, backup)
    assert rows("SELECT text FROM writings") == [(after,)]


def test_a_text_handed_in_here_stays(client):
    add_writing("Dear Sir, thank you very much.")
    backup = export(client)
    use_another_device()
    add_writing("Dear Sir", FEEDBACK)
    restored(client, backup)
    assert rows("SELECT text FROM writings") == [("Dear Sir",)]


def test_the_progress_on_a_pattern_is_that_of_the_last_round(client):
    for pattern, at, correct in (("older", NOW, 1), ("newer", LATER, 5)):
        add("pattern_progress", target="en", pattern_id=pattern, sessions=1, last_correct=correct, last_total=5, practiced_at=at)
    backup = export(client)
    use_another_device()
    for pattern, at in (("older", LATER), ("newer", NOW)):
        add("pattern_progress", target="en", pattern_id=pattern, sessions=7, last_correct=3, last_total=5, practiced_at=at)
    restored(client, backup)
    kept = "SELECT pattern_id, sessions, last_correct FROM pattern_progress ORDER BY pattern_id"
    assert rows(kept) == [("newer", 7, 5), ("older", 7, 3)]


def test_a_mistake_made_again_elsewhere_has_to_be_practised_again(client):
    mistake = {"target": "en", "pattern_id": "used-to", "pattern": "used to", "prompt": "Früher", "improved": "I used to"}
    add("pattern_mistakes", **mistake, said="I use to", created_at=LATER)
    backup = export(client)
    use_another_device()
    add("pattern_mistakes", **mistake, said="I was", created_at=NOW, practiced=2, practiced_at=NOW)
    restored(client, backup)
    assert rows("SELECT said, practiced, practiced_at FROM pattern_mistakes") == [("I use to", 0, None)]


def test_mistakes_of_removed_patterns_are_not_those_of_other_patterns(client):
    for number, pattern in ((1, "gone"), (2, "gone too")):
        mistake = {"pattern_id": f"own-{number}", "pattern": pattern, "prompt": "Weg", "said": "x", "improved": "y"}
        add("pattern_mistakes", target="en", **mistake, created_at=NOW)
    backup = export(client)
    use_another_device()
    for i in range(3):
        add("own_patterns", target="en", pattern=f"Mine {i}", use="Testing", example="Mine.")
    for _ in range(2):
        restored(client, backup)
    kept = client.get("/api/corrections").json()
    assert sorted(mistake["title"] for mistake in kept) == ["gone", "gone too"]
    assert not {mistake["pattern_id"] for mistake in kept} & {pattern["id"] for pattern in client.get("/api/patterns").json()}


def test_the_correction_of_a_line_not_yet_answered_here_comes_along(client):
    conversation = add_conversation("Hello!")
    fix = {"correction_original": "goed", "correction_improved": "went", "correction_explanation": "Irregular."}
    add("messages", conversation_id=conversation, role="learner", text="I goed.", corrected_at=NOW, **fix)
    add("messages", conversation_id=conversation, role="tutor", text="Where?")
    backup = export(client)
    use_another_device()
    add_conversation("Hello!", "I goed.")
    restored(client, backup)
    assert export(client)["conversations"][0]["messages"] == backup["conversations"][0]["messages"]


def test_a_mistake_is_linked_again_to_a_video_that_comes_back(client):
    _, line = add_video()
    add("shadowing_mistakes", target="en", line=line, title="A talk", said="I home", improved="I went home.", explanation="", created_at=NOW)
    backup = export(client)
    with get_connection() as conn:
        conn.execute("DELETE FROM videos")
    restored(client, backup)
    assert rows("SELECT l.text FROM shadowing_mistakes s JOIN video_lines l ON l.id = s.line") == [("I went home.",)]


def test_a_word_is_linked_to_its_video_when_that_comes_along(client):
    _, line = add_video()
    add_word(line=line)
    backup = export(client)
    use_another_device()
    add_word()
    restored(client, backup)
    assert rows("SELECT l.text FROM saved_words w JOIN video_lines l ON l.id = w.line") == [("I went home.",)]


def test_settings_are_taken_over_only_when_asked_for(client):
    client.put("/api/settings", json={"feedback_language": "Korean", "theme": "sos-night", "level": "B2"})
    backup = export(client)
    use_another_device()
    client.put("/api/settings", json={"feedback_language": "German", "theme": "sos"})
    add("settings", key="llm_api_key", value="mine")
    restored(client, backup)
    assert client.get("/api/settings").json()["theme"] == "sos"
    restored(client, backup, settings=True)
    chosen = client.get("/api/settings").json()
    assert (chosen["feedback_language"], chosen["theme"], chosen["level"]) == ("Korean", "sos-night", "B2")
    assert rows("SELECT value FROM settings WHERE key = 'llm_api_key'") == [("mine",)]


@pytest.mark.parametrize("text", ["", "not json", "[]", "null", "{}", '{"format": "sos-my-feed-backup", "version": 1}'])
def test_another_file_is_refused(client, text):
    response = restore(client, text)
    assert (response.status_code, response.json()["detail"]) == (422, "Not a backup of this app.")


def test_a_backup_of_a_newer_version_is_refused(client):
    response = restore(client, {"format": "sos-my-language-backup", "version": 2})
    assert (response.status_code, response.json()["detail"]) == (422, "This backup was made by a newer version of the app.")


def test_a_language_this_version_does_not_teach_is_refused(client):
    add_conversation("Hello!")
    backup = export(client)
    backup["conversations"][0]["target"] = "xx"
    response = restore(client, backup)
    assert (response.status_code, response.json()["detail"]) == (422, "This backup was made by a newer version of the app.")


def test_a_file_with_a_bad_part_is_refused_whole(client):
    fill()
    backup = export(client)
    use_another_device(before=0)
    bad = [
        ("videos", "video_id", "x/../../evil"),
        ("conversations", "started_at", "yesterday"),
        ("conversations", "messages", []),
        ("writings", "task", {}),
        ("words", "meaning", ""),
        ("shadowing_attempts", "accuracy", 10**30),
    ]
    for part, key, value in bad:
        changed = {**backup, part: [{**backup[part][0], key: value}]}
        assert restore(client, changed).status_code == 422, (part, key)
    assert rows("SELECT id FROM conversations") == []
