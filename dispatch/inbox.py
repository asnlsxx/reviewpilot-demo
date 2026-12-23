"""Persistent inbox for JSON events."""

from collections.abc import Iterator

from .events import Event
from .storage import connect


class ReplayConflict(ValueError):
    """Two different payloads arrived under the same carrier and event number."""


class Inbox:
    def __init__(self, path: str):
        self.db = connect(path)

    def accept(self, event: Event) -> bool:
        """Return True when a delivery was first recorded."""
        payload = event.serialize()
        key = (event.carrier, event.event_id)
        with self.db:
            cursor = self.db.execute(
                "INSERT INTO events (carrier, event_id, payload) VALUES (?, ?, ?) "
                "ON CONFLICT(carrier, event_id) DO NOTHING",
                (*key, payload),
            )
            if cursor.rowcount == 1:
                return True

            # Check only the duplicate path, inside the same write transaction.
            (existing,) = self.db.execute(
                "SELECT payload FROM events WHERE carrier = ? AND event_id = ?", key
            ).fetchone()
            if existing != payload:
                raise ReplayConflict(f"Conflicting delivery for {event.carrier}/{event.event_id}")
            return False

    def events(self) -> Iterator[Event]:
        rows = self.db.execute("SELECT payload FROM events ORDER BY sequence")
        for (payload,) in rows:
            yield Event.parse(payload)

    def close(self):
        self.db.close()
