import unittest

from dispatch.delay import delay_minutes


class DeliveryDelayTest(unittest.TestCase):
    def test_early_delivery_has_zero_delay(self):
        self.assertEqual(delay_minutes("2026-01-05T08:30:00Z", "2026-01-05T08:12:00Z"), 0)

    def test_reports_complete_minutes(self):
        self.assertEqual(delay_minutes("2026-01-05T08:30:00Z", "2026-01-05T08:33:59Z"), 3)
