from dispatch.events import Event


def render(event: Event) -> str:
    label = event.event_id
    region = event.data.get("region", "local region")
    lane = event.data.get("lane")
    return f"{label} · Sorted for {region}" + (f" · Lane {lane}" if lane else "")
