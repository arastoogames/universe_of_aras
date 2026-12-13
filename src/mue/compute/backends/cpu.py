from __future__ import annotations
from typing import Any
import numpy as np
from mue.compute.backends.base import ComputeBackend


class CPUBackend(ComputeBackend):
    name = "cpu"

    def array(self, data: Any, dtype: Any = None) -> np.ndarray:
        return np.asarray(data, dtype=dtype)

    def add(self, a: Any, b: Any) -> np.ndarray:
        return np.add(a, b)

    def multiply(self, a: Any, b: Any) -> np.ndarray:
        return np.multiply(a, b)

    def matrix_multiply(self, a: Any, b: Any) -> np.ndarray:
        return np.matmul(a, b)

    def synchronize(self) -> None:
        return None

    def memory_info(self) -> dict[str, int | None]:
        return {"free_bytes": None, "total_bytes": None}
