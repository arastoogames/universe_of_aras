from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any
from mue.core.identifiers import EntityId, new_id


@dataclass(slots=True)
class DatasetDescriptor:
    """Metadata for a dataset; the actual payload lives in a storage backend."""
    name: str
    shape: tuple[int, ...]
    dtype: str
    id: EntityId = field(default_factory=new_id)
    metadata: dict[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.shape:
            raise ValueError("Dataset shape must contain at least one dimension.")
        if any(size < 0 for size in self.shape):
            raise ValueError("Dataset dimensions cannot be negative.")
