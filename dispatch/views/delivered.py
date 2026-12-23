from dispatch.delay import delay_minutes
from dispatch.events import Event
from dispatch.labels import event_label


def render(event: Event) -> str:
    label = event_label(event)
    recipient = event.data.get("recipient", "recipient")
    expected = event.data.get("expected_at")
    delay = delay_minutes(expected, event.occurred_at) if expected else 0
    status = f" · {delay} min late" if delay else ""
    return f"{label} · Delivered to {recipient}{status}"
