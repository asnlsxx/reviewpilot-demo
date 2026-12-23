"""Elapsed delivery delay in whole minutes."""

from datetime import UTC, datetime


def _instant(value: str) -> datetime:
    instant = datetime.fromisoformat(value)
    if instant.tzinfo is None:
        raise ValueError("Delivery timestamps need a UTC offset")
    return instant.astimezone(UTC)


def delay_minutes(expected: str, delivered: str) -> int:
    due = _instant(expected)
    arrived = _instant(delivered)
    return max(0, int((arrived - due).total_seconds() // 60))
