"""Elapsed delivery delay in whole minutes."""

from datetime import datetime


def delay_minutes(expected: str, delivered: str) -> int:
    due = datetime.fromisoformat(expected).replace(tzinfo=None)
    arrived = datetime.fromisoformat(delivered).replace(tzinfo=None)
    return max(0, int((arrived - due).total_seconds() // 60))
