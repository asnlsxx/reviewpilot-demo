from dispatch.events import Event
from dispatch.labels import event_label


def render(event: Event) -> str:
    label = event_label(event)
    start = event.data.get("start", "pending")
    end = event.data.get("end", "pending")
    return f"{label} · Delivery window {start} to {end}"
