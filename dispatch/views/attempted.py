from dispatch.events import Event


def render(event: Event) -> str:
    label = event.event_id
    attempt = event.data.get("attempt", "1")
    reason = event.data.get("reason", "recipient unavailable")
    return f"{label} · Attempt {attempt} failed ({reason})"
