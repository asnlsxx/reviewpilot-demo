from dispatch.events import Event
from dispatch.labels import event_label


def render(event: Event) -> str:
    label = event_label(event)
    vehicle = event.data.get("vehicle", "delivery vehicle")
    stop = event.data.get("stop")
    return f"{label} · Loaded on {vehicle}" + (f" · Stop {stop}" if stop else "")
