import unittest
from contextlib import closing
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory

from dispatch.events import Event
from dispatch.inbox import Inbox
from dispatch.render import card
from dispatch.stream import ingest


def delivery():
    return Event("north", "700", "PKG-71", "delivered", "2026-01-05T08:45:00Z", {
        "expected_at": "2026-01-05T08:30:00Z",
        "recipient": "front desk",
    })


class InboxTest(unittest.TestCase):
    def test_feed_survives_reopen(self):
        with TemporaryDirectory() as folder:
            db = str(Path(folder) / "journal.sqlite3")
            with closing(Inbox(db)) as inbox:
                self.assertTrue(inbox.accept(delivery()))
            with closing(Inbox(db)) as inbox:
                self.assertEqual(list(inbox.events()), [delivery()])

    def test_replay_is_idempotent(self):
        with closing(Inbox(":memory:")) as inbox:
            self.assertTrue(inbox.accept(delivery()))
            self.assertFalse(inbox.accept(delivery()))
            self.assertEqual(len(list(inbox.events())), 1)

    def test_import_keeps_valid_records_after_an_invalid_line(self):
        source = StringIO("not-json\n\n" + delivery().serialize() + "\n")
        errors = StringIO()
        with closing(Inbox(":memory:")) as inbox:
            counts = ingest(inbox, source, errors)
            self.assertEqual(counts["inserted"], 1)
            self.assertEqual(counts["rejected"], 1)
            self.assertIn("line 1", errors.getvalue())

    def test_delivery_card_displays_lateness(self):
        record = card(delivery())
        self.assertIn("15 min late", record["summary"])
        self.assertEqual(record["tracking"], "PKG-71")

    def test_rejects_local_timestamp(self):
        with self.assertRaises(ValueError):
            Event.parse(delivery().serialize().replace("08:45:00Z", "08:45:00"))
