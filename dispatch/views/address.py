from dispatch.events import Event
from dispatch.labels import event_label


def render(event: Event) -> str:
    label = event_label(event)
    city = event.data.get("city")
    destination = f" to {city}" if city else ""
    return f"{label} · Delivery redirected{destination}"
