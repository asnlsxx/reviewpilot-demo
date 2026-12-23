from dispatch.events import Event
from dispatch.labels import event_label


def render(event: Event) -> str:
    label = event_label(event)
    hub = event.data.get("hub", "distribution centre")
    bay = event.data.get("bay")
    return f"{label} · Received at {hub}" + (f" · Bay {bay}" if bay else "")
