from __future__ import annotations

import argparse
import json

from mue.compute.runtime import ComputeRuntime
from mue.core.universe import Universe
from mue.hardware import detect_hardware


def main() -> None:
    parser = argparse.ArgumentParser(prog="mue", description="Mathematical Universe Engine")
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("hardware", help="Print detected hardware capabilities")
    subparsers.add_parser("demo", help="Run a small CPU-backed Universe demonstration")
    args = parser.parse_args()

    if args.command == "hardware":
        print(json.dumps(detect_hardware().model_dump(), indent=2))
    elif args.command == "demo":
        universe = Universe(name="First Universe")
        runtime = ComputeRuntime.create("cpu")
        values = runtime.backend.array([1, 2, 3, 4])
        squared = runtime.backend.multiply(values, values)
        print(f"Universe: {universe.name} ({universe.id})")
        print(f"Input: {values}")
        print(f"Squared: {squared}")


if __name__ == "__main__":
    main()
