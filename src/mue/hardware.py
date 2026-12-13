from __future__ import annotations

import importlib.util
import platform
import shutil
import subprocess
from pydantic import BaseModel, Field


class HardwareReport(BaseModel):
    operating_system: str
    os_release: str
    machine: str
    processor: str
    python_version: str
    logical_cpu_count: int | None = None
    ram_total_bytes: int | None = None
    gpu_devices: list[str] = Field(default_factory=list)
    cuda_python_package_available: bool = False
    nvidia_smi_available: bool = False
    nvidia_smi_output: str | None = None


def detect_hardware() -> HardwareReport:
    """Best-effort, read-only hardware detection. Does not initialize CUDA."""
    import os
    import sys

    ram_total: int | None = None
    try:
        if importlib.util.find_spec("psutil"):
            import psutil
            ram_total = int(psutil.virtual_memory().total)
    except Exception:
        pass

    smi = shutil.which("nvidia-smi")
    smi_output = None
    gpu_devices: list[str] = []
    if smi:
        try:
            completed = subprocess.run(
                [smi, "--query-gpu=name,memory.total,driver_version",
                 "--format=csv,noheader"],
                capture_output=True, text=True, timeout=5, check=False,
            )
            if completed.returncode == 0:
                smi_output = completed.stdout.strip()
                gpu_devices = [line.strip() for line in smi_output.splitlines() if line.strip()]
        except (OSError, subprocess.SubprocessError):
            pass

    return HardwareReport(
        operating_system=platform.system(),
        os_release=platform.release(),
        machine=platform.machine(),
        processor=platform.processor() or os.environ.get("PROCESSOR_IDENTIFIER", "Unknown"),
        python_version=sys.version.split()[0],
        logical_cpu_count=os.cpu_count(),
        ram_total_bytes=ram_total,
        gpu_devices=gpu_devices,
        cuda_python_package_available=importlib.util.find_spec("cupy") is not None,
        nvidia_smi_available=smi is not None,
        nvidia_smi_output=smi_output,
    )
