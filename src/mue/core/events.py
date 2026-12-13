from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any


@dataclass(frozen=True, slots=True)
class DomainEvent:
    name: str
    entity_id: str
    payload: dict[str, Any]
    occurred_at: datetime

    @classmethod
    def create(cls, name: str, entity_id: str, payload: dict[str, Any]) -> "DomainEvent":
        return cls(name, entity_id, payload, datetime.now(timezone.utc))
