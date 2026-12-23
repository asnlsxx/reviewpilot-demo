from dispatch.events import Event
from dispatch.labels import event_label


def render(event: Event) -> str:
    label = event_label(event)
    requested_by = event.data.get("requested_by", "carrier")
    return f"{label} · Cancelled by {requested_by}"
