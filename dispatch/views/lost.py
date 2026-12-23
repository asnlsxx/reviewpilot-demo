from dispatch.events import Event
from dispatch.labels import event_label


def render(event: Event) -> str:
    label = event_label(event)
    reason = event.data.get("last_seen", "location unknown")
    return f"{label} · Missing parcel, last scan at {reason}"
