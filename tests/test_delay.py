import unittest

from dispatch.delay import delay_minutes


class DeliveryDelayTest(unittest.TestCase):
    def test_early_delivery_has_zero_delay(self):
        self.assertEqual(delay_minutes("2026-01-05T08:30:00Z", "2026-01-05T08:12:00Z"), 0)

    def test_reports_complete_minutes(self):
        self.assertEqual(delay_minutes("2026-01-05T08:30:00Z", "2026-01-05T08:33:59Z"), 3)

    def test_same_instant_at_different_offsets(self):
        self.assertEqual(delay_minutes("2026-01-05T09:00:00Z", "2026-01-05T14:30:00+05:30"), 0)

    def test_next_day_local_time_can_be_early(self):
        self.assertEqual(delay_minutes("2026-01-05T23:30:00Z", "2026-01-06T00:10:00+01:00"), 0)

    def test_delay_across_clocks_falling_back(self):
        self.assertEqual(delay_minutes("2026-11-01T01:55:00-04:00", "2026-11-01T01:05:00-05:00"), 10)

    def test_ambiguous_wall_time_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "UTC offset"):
            delay_minutes("2026-01-05T09:00:00", "2026-01-05T09:10:00Z")
