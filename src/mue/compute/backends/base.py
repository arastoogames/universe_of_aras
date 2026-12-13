from __future__ import annotations
from abc import ABC, abstractmethod
from typing import Any


class ComputeBackend(ABC):
    name: str

    @abstractmethod
    def array(self, data: Any, dtype: Any = None) -> Any: ...

    @abstractmethod
    def add(self, a: Any, b: Any) -> Any: ...

    @abstractmethod
    def multiply(self, a: Any, b: Any) -> Any: ...

    @abstractmethod
    def matrix_multiply(self, a: Any, b: Any) -> Any: ...

    @abstractmethod
    def synchronize(self) -> None: ...

    @abstractmethod
    def memory_info(self) -> dict[str, int | None]: ...
