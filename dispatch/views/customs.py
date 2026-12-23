from dispatch.events import Event
from dispatch.labels import event_label


def render(event: Event) -> str:
    label = event_label(event)
    state = event.data.get("status", "pending")
    port = event.data.get("port", "border")
    return f"{label} · Customs {state} at {port}"
