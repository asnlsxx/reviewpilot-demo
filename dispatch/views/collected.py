from dispatch.events import Event
from dispatch.labels import event_label


def render(event: Event) -> str:
    label = event_label(event)
    point = event.data.get("pickup_point", "collection point")
    return f"{label} · Collected at {point}"
