from __future__ import annotations
from collections.abc import Iterator
from typing import Generic, TypeVar

T = TypeVar("T")


class Registry(Generic[T]):
    """Small in-memory index only; never intended for bulk scientific arrays."""

    def __init__(self) -> None:
        self._items: dict[str, T] = {}

    def add(self, item_id: str, item: T) -> None:
        if item_id in self._items:
            raise KeyError(f"Duplicate registry id: {item_id}")
        self._items[item_id] = item

    def get(self, item_id: str) -> T:
        return self._items[item_id]

    def remove(self, item_id: str) -> T:
        return self._items.pop(item_id)

    def __contains__(self, item_id: str) -> bool:
        return item_id in self._items

    def __len__(self) -> int:
        return len(self._items)

    def values(self) -> Iterator[T]:
        return iter(self._items.values())
