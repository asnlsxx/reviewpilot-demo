from dispatch.events import Event


def render(event: Event) -> str:
    label = event.event_id
    start = event.data.get("start", "pending")
    end = event.data.get("end", "pending")
    return f"{label} · Delivery window {start} to {end}"
