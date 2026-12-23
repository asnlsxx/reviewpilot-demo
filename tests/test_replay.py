import sqlite3
import unittest
from contextlib import closing
from dataclasses import replace
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory

from dispatch.events import Event
from dispatch.inbox import Inbox, ReplayConflict
from dispatch.render import card
from dispatch.stream import ingest
from dispatch.views.refunded import render as render_refund


def scan(carrier="north"):
    return Event(carrier, "23", "PKG-400", "accepted", "2026-01-05T08:45:00Z", {"merchant": "Orchard Books"})


class ReplayTest(unittest.TestCase):
    def test_same_number_can_belong_to_two_carriers(self):
        first, second = scan(), scan("west")
        retry = Event.parse(second.serialize())
        with closing(Inbox(":memory:")) as inbox:
            self.assertTrue(inbox.accept(first))
            self.assertTrue(inbox.accept(second))
            self.assertFalse(inbox.accept(retry))
            cards = [card(event) for event in inbox.events()]
            self.assertEqual([row["id"] for row in cards], ["north/23", "west/23"])
            self.assertTrue(cards[1]["summary"].startswith("west/23 "))

    def test_conflict_cannot_overwrite_recorded_delivery(self):
        original = scan()
        with closing(Inbox(":memory:")) as inbox:
            inbox.accept(original)
            with self.assertRaises(ReplayConflict):
                inbox.accept(replace(original, tracking="PKG-999"))
            self.assertEqual(list(inbox.events()), [original])

    def test_conflict_does_not_abort_the_batch(self):
        first = scan()
        events = [first, first, replace(first, tracking="PKG-999"), scan("west")]
        stream = StringIO("\n".join(event.serialize() for event in events))
        errors = StringIO()
        with closing(Inbox(":memory:")) as inbox:
            counts = ingest(inbox, stream, errors)
            self.assertEqual(counts, {"inserted": 2, "replayed": 1, "rejected": 1, "conflicts": 1})
            self.assertIn("line 3: Conflicting delivery for north/23", errors.getvalue())

    def test_refund_renderer_keeps_its_one_argument_contract(self):
        event = replace(scan(), kind="refunded", data={"amount_cents": "1250"})
        self.assertIn("USD 12.50", render_refund(event))
        self.assertEqual(card(event)["summary"], "north/23 · Refunded USD 12.50")


class MigrationTest(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = str(Path(temp.name) / "legacy.sqlite3")

    def old_database(self, payload):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute(
                "CREATE TABLE events (sequence INTEGER PRIMARY KEY, "
                "event_id TEXT NOT NULL UNIQUE, payload TEXT NOT NULL)"
            )
            db.execute("INSERT INTO events VALUES (47, '23', ?)", (payload,))
            db.execute("PRAGMA user_version = 1")

    def test_legacy_sequence_and_idempotency_survive_migration(self):
        self.old_database(scan().serialize())
        with closing(Inbox(self.path)) as inbox:
            self.assertFalse(inbox.accept(scan()))
            self.assertTrue(inbox.accept(scan("west")))
            self.assertEqual(list(inbox.events()), [scan(), scan("west")])
            self.assertEqual(list(inbox.db.execute("SELECT sequence FROM events ORDER BY sequence")), [(47,), (48,)])

    def test_invalid_payload_rolls_back_both_schema_and_data(self):
        self.old_database("broken")
        with self.assertRaises(ValueError):
            Inbox(self.path)
        with closing(sqlite3.connect(self.path)) as db:
            self.assertEqual(db.execute("PRAGMA user_version").fetchone()[0], 1)
            self.assertEqual(db.execute("SELECT * FROM events").fetchone(), (47, "23", "broken"))
