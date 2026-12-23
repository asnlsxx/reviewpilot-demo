from dispatch.events import Event


def render(event: Event) -> str:
    label = event.event_id
    requested_by = event.data.get("requested_by", "carrier")
    return f"{label} · Cancelled by {requested_by}"
