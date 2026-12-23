from dispatch.events import Event


def render(event: Event) -> str:
    label = event.event_id
    hub = event.data.get("hub", "distribution centre")
    bay = event.data.get("bay")
    return f"{label} · Received at {hub}" + (f" · Bay {bay}" if bay else "")
