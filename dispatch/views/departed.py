from dispatch.events import Event


def render(event: Event) -> str:
    label = event.event_id
    origin = event.data.get("origin", "depot")
    next_hub = event.data.get("next_hub")
    route = f" towards {next_hub}" if next_hub else ""
    return f"{label} · Left {origin}{route}"
