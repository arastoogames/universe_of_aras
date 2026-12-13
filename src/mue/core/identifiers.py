from __future__ import annotations
from typing import NewType
from uuid import uuid4

EntityId = NewType("EntityId", str)


def new_id() -> EntityId:
    return EntityId(str(uuid4()))
