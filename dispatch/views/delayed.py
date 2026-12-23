from dispatch.events import Event


def render(event: Event) -> str:
    label = event.event_id
    eta = event.data.get("eta", "pending update")
    reason = event.data.get("reason", "operational delay")
    return f"{label} · Delayed ({reason}), new ETA {eta}"
