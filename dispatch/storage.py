"""SQLite schema and migration for the carrier-scoped delivery journal."""

import sqlite3

from .events import Event

SCHEMA = """
CREATE TABLE events (
    sequence INTEGER PRIMARY KEY,
    carrier TEXT NOT NULL,
    event_id TEXT NOT NULL,
    payload TEXT NOT NULL,
    UNIQUE (carrier, event_id)
)
"""


def migrate_legacy(db: sqlite3.Connection):
    """Recover carrier IDs from the original payload without changing feed order."""
    db.execute("ALTER TABLE events RENAME TO legacy_events")
    db.execute(SCHEMA)
    rows = db.execute("SELECT sequence, event_id, payload FROM legacy_events ORDER BY sequence")
    for sequence, event_id, payload in rows:
        event = Event.parse(payload)
        if event.event_id != event_id:
            raise ValueError(f"Invalid event number in row {sequence}")
        db.execute(
            "INSERT INTO events (sequence, carrier, event_id, payload) VALUES (?, ?, ?, ?)",
            (sequence, event.carrier, event_id, event.serialize()),
        )
    db.execute("DROP TABLE legacy_events")


def connect(path: str) -> sqlite3.Connection:
    db = sqlite3.connect(path)
    try:
        with db:
            # Serialize initialization and keep the entire schema change atomic.
            db.execute("BEGIN IMMEDIATE")
            version = db.execute("PRAGMA user_version").fetchone()[0]
            if version == 0:
                db.execute(SCHEMA)
            elif version == 1:
                migrate_legacy(db)
            elif version != 2:
                raise ValueError(f"Unsupported inbox version {version}")
            if version < 2:
                db.execute("PRAGMA user_version = 2")
    except Exception:
        db.close()
        raise
    return db
