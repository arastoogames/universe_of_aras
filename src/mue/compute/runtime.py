from __future__ import annotations
from dataclasses import dataclass
from mue.compute.backends.base import ComputeBackend
from mue.compute.backends.cpu import CPUBackend


@dataclass(slots=True)
class ComputeRuntime:
    backend: ComputeBackend

    @classmethod
    def create(cls, preferred: str = "auto") -> "ComputeRuntime":
        # Phase 1 deliberately defaults to CPU. CUDA selection will be enabled
        # only after explicit compatibility checks in the GPU phase.
        if preferred not in {"auto", "cpu"}:
            raise ValueError(
                f"Backend '{preferred}' is not enabled in Phase 1. Use 'cpu' for now."
            )
        return cls(backend=CPUBackend())
