from dispatch.events import Event


def render(event: Event) -> str:
    label = event.event_id
    city = event.data.get("city")
    destination = f" to {city}" if city else ""
    return f"{label} · Delivery redirected{destination}"
