from __future__ import annotations
from dataclasses import dataclass, field
from pathlib import Path
from mue.core.identifiers import EntityId, new_id


@dataclass(slots=True)
class Project:
    name: str
    root: Path | None = None
    id: EntityId = field(default_factory=new_id)
    format_version: int = 1

    def set_root(self, path: str | Path) -> None:
        self.root = Path(path).expanduser().resolve()
