from dispatch.events import Event
from dispatch.labels import event_label


def render(event: Event) -> str:
    label = event_label(event)
    report = event.data.get("report")
    suffix = f" · Claim {report}" if report else ""
    return f"{label} · Damage reported{suffix}"
