from dispatch.events import Event


def render(event: Event) -> str:
    label = event.event_id
    until = event.data.get("hold_until", "further notice")
    return f"{label} · On hold until {until}"
