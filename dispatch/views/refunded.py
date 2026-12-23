from dispatch.events import Event


def render(event: Event, currency: str = "USD") -> str:
    label = event.event_id
    cents = int(event.data["amount_cents"])
    if cents < 0:
        raise ValueError("Refund amount cannot be negative")
    return f"{label} · Refunded {currency} {cents // 100}.{cents % 100:02d}"
