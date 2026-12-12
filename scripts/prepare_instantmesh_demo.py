"""Assemble the released demo with files from an authorized local checkout."""

import argparse
import json
from pathlib import Path
import shutil


OVERLAY = Path(__file__).resolve().parents[1] / "demo/instantmesh"


def assemble(dependencies, destination):
    dependencies = Path(dependencies).resolve(strict=True)
    destination = Path(destination).resolve()
    if destination.exists():
        raise FileExistsError(f"Choose a new destination: {destination}")
    paths = json.loads((OVERLAY / "local_dependencies.json").read_text(encoding="utf-8"))
    missing = [name for name in paths if not (dependencies / name).is_file()]
    if missing:
        raise FileNotFoundError("Missing local dependencies: " + ", ".join(missing))
    shutil.copytree(OVERLAY, destination)
    for name in paths:
        target = destination / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(dependencies / name, target)
    return destination


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dependencies", help="Official InstantMesh checkout or authorized local demo checkout")
    parser.add_argument("destination", help="New writable directory for the assembled demo")
    args = parser.parse_args()
    print(assemble(args.dependencies, args.destination))


if __name__ == "__main__":
    main()
