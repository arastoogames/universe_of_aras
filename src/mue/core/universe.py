from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any

from mue.core.identifiers import EntityId, new_id
from mue.core.registry import Registry


@dataclass(slots=True)
class Universe:
    name: str
    id: EntityId = field(default_factory=new_id)
    spaces: Registry[Any] = field(default_factory=Registry, repr=False)
    datasets: Registry[Any] = field(default_factory=Registry, repr=False)
    relations: Registry[Any] = field(default_factory=Registry, repr=False)
    functions: Registry[Any] = field(default_factory=Registry, repr=False)
    metadata: dict[str, Any] = field(default_factory=dict)

    def add_space(self, space: Any) -> None:
        self.spaces.add(str(space.id), space)

    def add_dataset(self, dataset: Any) -> None:
        self.datasets.add(str(dataset.id), dataset)

    def add_relation(self, relation: Any) -> None:
        self.relations.add(str(relation.id), relation)

    def get_space(self, space_id: str) -> Any:
        return self.spaces.get(space_id)
