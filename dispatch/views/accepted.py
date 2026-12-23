from dispatch.events import Event
from dispatch.labels import event_label


def render(event: Event) -> str:
    label = event_label(event)
    merchant = event.data.get("merchant", "sender")
    return f"{label} · Shipment accepted from {merchant}"
