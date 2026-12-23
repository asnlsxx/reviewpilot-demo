from dispatch.events import Event


def render(event: Event) -> str:
    label = event.event_id
    point = event.data.get("pickup_point", "collection point")
    return f"{label} · Collected at {point}"
