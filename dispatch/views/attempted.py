from dispatch.events import Event
from dispatch.labels import event_label


def render(event: Event) -> str:
    label = event_label(event)
    attempt = event.data.get("attempt", "1")
    reason = event.data.get("reason", "recipient unavailable")
    return f"{label} · Attempt {attempt} failed ({reason})"
