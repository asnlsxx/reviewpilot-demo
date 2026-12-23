from dispatch.events import Event
from dispatch.labels import event_label


def render(event: Event) -> str:
    label = event_label(event)
    reason = event.data.get("reason", "delivery exception")
    return f"{label} · Returning to sender ({reason})"
