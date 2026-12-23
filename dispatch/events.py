"""The normalized event accepted from a carrier adapter."""

import json
from dataclasses import asdict, dataclass
from datetime import datetime


@dataclass(frozen=True)
class Event:
    carrier: str
    event_id: str
    tracking: str
    kind: str
    occurred_at: str
    data: dict[str, str]

    def __post_init__(self):
        for name in ("carrier", "event_id", "tracking", "kind"):
            value = getattr(self, name)
            if not isinstance(value, str) or not value or not value.isascii() or not value.replace("-", "").isalnum():
                raise ValueError(f"Invalid {name}")
        if not isinstance(self.occurred_at, str) or datetime.fromisoformat(self.occurred_at).tzinfo is None:
            raise ValueError("Expected a timestamp with a UTC offset")
        if not isinstance(self.data, dict) or any(not isinstance(value, str) for value in self.data.values()):
            raise ValueError("Event data must be an object of strings")

    def serialize(self) -> str:
        return json.dumps(asdict(self), sort_keys=True, separators=(",", ":"))

    @classmethod
    def parse(cls, line: str) -> "Event":
        try:
            return cls(**json.loads(line))
        except TypeError as exc:
            raise ValueError("Expected a complete event object") from exc
