"""SQLite schema for the durable event inbox."""

import sqlite3


def connect(path: str) -> sqlite3.Connection:
    db = sqlite3.connect(path)
    db.execute(
        """CREATE TABLE IF NOT EXISTS events (
            sequence INTEGER PRIMARY KEY,
            event_id TEXT NOT NULL UNIQUE,
            payload TEXT NOT NULL
        )"""
    )
    db.execute("PRAGMA user_version = 1")
    return db
