from dispatch.events import Event
from dispatch.labels import event_label


def render(event: Event) -> str:
    label = event_label(event)
    region = event.data.get("region", "local region")
    lane = event.data.get("lane")
    return f"{label} · Sorted for {region}" + (f" · Lane {lane}" if lane else "")
