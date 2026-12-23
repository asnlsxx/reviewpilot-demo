from dispatch.events import Event
from dispatch.labels import event_label


def render(event: Event) -> str:
    label = event_label(event)
    until = event.data.get("hold_until", "further notice")
    return f"{label} · On hold until {until}"
