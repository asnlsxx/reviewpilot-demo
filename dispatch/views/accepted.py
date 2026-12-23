from dispatch.events import Event


def render(event: Event) -> str:
    label = event.event_id
    merchant = event.data.get("merchant", "sender")
    return f"{label} · Shipment accepted from {merchant}"
