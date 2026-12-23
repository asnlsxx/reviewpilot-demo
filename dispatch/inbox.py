"""Persistent inbox for JSON events."""

from collections.abc import Iterator

from .events import Event
from .storage import connect


class Inbox:
    def __init__(self, path: str):
        self.db = connect(path)

    def accept(self, event: Event) -> bool:
        """Return True when a delivery was first recorded."""
        with self.db:
            cursor = self.db.execute(
                "INSERT OR IGNORE INTO events (event_id, payload) VALUES (?, ?)",
                (event.event_id, event.serialize()),
            )
            return cursor.rowcount == 1

    def events(self) -> Iterator[Event]:
        rows = self.db.execute("SELECT payload FROM events ORDER BY sequence")
        for (payload,) in rows:
            yield Event.parse(payload)

    def close(self):
        self.db.close()
