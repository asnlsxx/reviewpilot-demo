from dispatch.events import Event
from dispatch.labels import event_label


def render(event: Event) -> str:
    label = event_label(event)
    eta = event.data.get("eta", "pending update")
    reason = event.data.get("reason", "operational delay")
    return f"{label} · Delayed ({reason}), new ETA {eta}"
