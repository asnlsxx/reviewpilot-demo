from dispatch.events import Event


def render(event: Event) -> str:
    label = event.event_id
    report = event.data.get("report")
    suffix = f" · Claim {report}" if report else ""
    return f"{label} · Damage reported{suffix}"
