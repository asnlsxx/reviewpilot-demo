"""Public shape of the JSONL feed consumed by the web console."""

from .events import Event
from .labels import event_label
from .views.accepted import render as render_accepted
from .views.address import render as render_address
from .views.attempted import render as render_attempted
from .views.cancelled import render as render_cancelled
from .views.collected import render as render_collected
from .views.customs import render as render_customs
from .views.damaged import render as render_damaged
from .views.delayed import render as render_delayed
from .views.delivered import render as render_delivered
from .views.departed import render as render_departed
from .views.held import render as render_held
from .views.loaded import render as render_loaded
from .views.lost import render as render_lost
from .views.received import render as render_received
from .views.refunded import render as render_refunded
from .views.returned import render as render_returned
from .views.scheduled import render as render_scheduled
from .views.sorted import render as render_sorted

RENDERERS = {
    "accepted": render_accepted,
    "address": render_address,
    "attempted": render_attempted,
    "cancelled": render_cancelled,
    "collected": render_collected,
    "customs": render_customs,
    "damaged": render_damaged,
    "delayed": render_delayed,
    "delivered": render_delivered,
    "departed": render_departed,
    "held": render_held,
    "loaded": render_loaded,
    "lost": render_lost,
    "received": render_received,
    "refunded": render_refunded,
    "returned": render_returned,
    "scheduled": render_scheduled,
    "sorted": render_sorted,
}


def card(event: Event) -> dict[str, str]:
    try:
        render = RENDERERS[event.kind]
    except KeyError as exc:
        raise ValueError(f"Unknown event kind: {event.kind}") from exc
    try:
        summary = render(event)
    except KeyError as exc:
        raise ValueError(f"Missing {event.kind} field: {exc.args[0]}") from exc
    return {
        "id": event_label(event),
        "carrier": event.carrier,
        "tracking": event.tracking,
        "occurred_at": event.occurred_at,
        "summary": summary,
    }
