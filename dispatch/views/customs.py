from dispatch.events import Event


def render(event: Event) -> str:
    label = event.event_id
    state = event.data.get("status", "pending")
    port = event.data.get("port", "border")
    return f"{label} · Customs {state} at {port}"
