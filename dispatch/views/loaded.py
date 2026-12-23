from dispatch.events import Event


def render(event: Event) -> str:
    label = event.event_id
    vehicle = event.data.get("vehicle", "delivery vehicle")
    stop = event.data.get("stop")
    return f"{label} · Loaded on {vehicle}" + (f" · Stop {stop}" if stop else "")
