"""Event numbers are unique only within a carrier's feed."""

from .events import Event


def event_label(event: Event) -> str:
    # Both identifiers exclude slashes, so the label is reversible.
    return f"{event.carrier}/{event.event_id}"
