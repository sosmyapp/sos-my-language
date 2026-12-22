"""Database connections."""

import sqlite3

import pytest

from app.db import get_connection, init_db


def test_a_connection_is_closed_when_its_block_ends():
    # An open connection keeps the database file locked on Windows, where it then cannot be
    # replaced or removed.
    with get_connection() as conn:
        conn.execute("SELECT 1")
    with pytest.raises(sqlite3.ProgrammingError):
        conn.execute("SELECT 1")


def test_changes_are_saved_when_the_block_ends_and_dropped_when_it_fails():
    with get_connection() as conn:
        conn.execute("INSERT INTO settings (key, value) VALUES ('kept', '1')")
    with pytest.raises(RuntimeError), get_connection() as conn:
        conn.execute("INSERT INTO settings (key, value) VALUES ('dropped', '1')")
        raise RuntimeError("Something went wrong.")
    with get_connection() as conn:
        assert [row["key"] for row in conn.execute("SELECT key FROM settings WHERE value = '1'")] == ["kept"]


def test_progress_from_before_writing_is_kept_as_speaking():
    with get_connection() as conn:
        conn.executescript(
            """
            DROP TABLE pattern_progress;
            CREATE TABLE pattern_progress (
                target TEXT NOT NULL, pattern_id TEXT NOT NULL, sessions INTEGER NOT NULL DEFAULT 0,
                last_correct INTEGER, last_total INTEGER, practiced_at TEXT, PRIMARY KEY (target, pattern_id)
            );
            INSERT INTO pattern_progress VALUES ('en', 'should-have', 2, 4, 5, '2026-12-01T10:00:00Z');
            """
        )
    # Starting twice changes nothing more.
    init_db()
    init_db()
    with get_connection() as conn:
        rows = [dict(row) for row in conn.execute("SELECT * FROM pattern_progress")]
    assert rows == [
        {
            "target": "en", "pattern_id": "should-have", "mode": "speaking", "sessions": 2,
            "last_correct": 4, "last_total": 5, "practiced_at": "2026-12-01T10:00:00Z",
        }
    ]


def test_conversations_from_before_writing_are_kept_as_spoken():
    with get_connection() as conn:
        # Made as it was, not by dropping the column: older versions of SQLite cannot drop the last
        # column of a table with comments.
        conn.executescript(
            """
            DROP TABLE conversations;
            CREATE TABLE conversations (
                id INTEGER PRIMARY KEY AUTOINCREMENT, target TEXT NOT NULL,
                topic_id INTEGER REFERENCES topics(id) ON DELETE SET NULL, title TEXT NOT NULL,
                situation TEXT NOT NULL, started_at TEXT NOT NULL DEFAULT '', review TEXT,
                background TEXT, level TEXT
            );
            INSERT INTO conversations (target, title, situation) VALUES ('en', 'Small talk', 'A chat.');
            """
        )
    init_db()
    init_db()
    with get_connection() as conn:
        assert [row["mode"] for row in conn.execute("SELECT mode FROM conversations")] == ["speaking"]


def test_corrections_from_before_writing_have_not_been_written():
    with get_connection() as conn:
        conn.executescript(
            """
            DROP TABLE shadowing_mistakes;
            CREATE TABLE shadowing_mistakes (
                id INTEGER PRIMARY KEY AUTOINCREMENT, target TEXT NOT NULL, line INTEGER, title TEXT NOT NULL,
                said TEXT NOT NULL, improved TEXT NOT NULL, explanation TEXT NOT NULL,
                practiced INTEGER NOT NULL DEFAULT 0, practiced_at TEXT, created_at TEXT NOT NULL DEFAULT ''
            );
            INSERT INTO shadowing_mistakes (target, title, said, improved, explanation, practiced)
            VALUES ('en', 'A video', 'a', 'b', 'c', 3);
            """
        )
    init_db()
    init_db()
    with get_connection() as conn:
        assert [tuple(row) for row in conn.execute("SELECT practiced, written FROM shadowing_mistakes")] == [(3, 0)]


def test_sentences_of_videos_from_before_dictation_have_not_been_written():
    with get_connection() as conn:
        conn.executescript(
            """
            DROP TABLE video_lines;
            CREATE TABLE video_lines (
                id INTEGER PRIMARY KEY AUTOINCREMENT, video INTEGER NOT NULL, position INTEGER NOT NULL,
                start REAL NOT NULL, end REAL NOT NULL, text TEXT NOT NULL,
                shadowed INTEGER NOT NULL DEFAULT 0, best INTEGER
            );
            INSERT INTO video_lines (video, position, start, end, text, shadowed, best) VALUES (1, 0, 0, 1, 'One.', 2, 80);
            """
        )
    init_db()
    init_db()
    with get_connection() as conn:
        rows = conn.execute("SELECT shadowed, best, written, best_written FROM video_lines")
        assert [tuple(row) for row in rows] == [(2, 80, 0, None)]


def test_a_database_that_is_behind_by_several_changes_is_brought_up_to_date():
    # Each change on its own is tested above; an update of the app makes them all at once.
    with get_connection() as conn:
        conn.executescript(
            """
            DROP TABLE saved_words;
            CREATE TABLE saved_words (
                id INTEGER PRIMARY KEY AUTOINCREMENT, target TEXT NOT NULL, sentence TEXT NOT NULL DEFAULT ''
            );
            DROP TABLE pattern_progress;
            CREATE TABLE pattern_progress (
                target TEXT NOT NULL, pattern_id TEXT NOT NULL, sessions INTEGER NOT NULL DEFAULT 0,
                last_correct INTEGER, last_total INTEGER, practiced_at TEXT, PRIMARY KEY (target, pattern_id)
            );
            INSERT INTO pattern_progress VALUES ('en', 'should-have', 2, 4, 5, '2026-12-01T10:00:00Z');
            DROP TABLE video_lines;
            CREATE TABLE video_lines (
                id INTEGER PRIMARY KEY AUTOINCREMENT, video INTEGER NOT NULL, position INTEGER NOT NULL,
                start REAL NOT NULL, end REAL NOT NULL, text TEXT NOT NULL,
                shadowed INTEGER NOT NULL DEFAULT 0, best INTEGER
            );
            """
        )
    init_db()
    with get_connection() as conn:
        assert [tuple(row) for row in conn.execute("SELECT mode, sessions FROM pattern_progress")] == [("speaking", 2)]
        assert "best_written" in [column["name"] for column in conn.execute("PRAGMA table_info(video_lines)")]
        assert "line" in [column["name"] for column in conn.execute("PRAGMA table_info(saved_words)")]
