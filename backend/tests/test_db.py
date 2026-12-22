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
