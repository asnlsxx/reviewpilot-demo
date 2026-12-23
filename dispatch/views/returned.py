from dispatch.events import Event


def render(event: Event) -> str:
    label = event.event_id
    reason = event.data.get("reason", "delivery exception")
    return f"{label} · Returning to sender ({reason})"
