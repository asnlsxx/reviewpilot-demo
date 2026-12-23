from dispatch.events import Event


def render(event: Event) -> str:
    label = event.event_id
    reason = event.data.get("last_seen", "location unknown")
    return f"{label} · Missing parcel, last scan at {reason}"
