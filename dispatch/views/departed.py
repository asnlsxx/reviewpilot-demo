from dispatch.events import Event
from dispatch.labels import event_label


def render(event: Event) -> str:
    label = event_label(event)
    origin = event.data.get("origin", "depot")
    next_hub = event.data.get("next_hub")
    route = f" towards {next_hub}" if next_hub else ""
    return f"{label} · Left {origin}{route}"
