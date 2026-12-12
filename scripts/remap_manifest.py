"""Remap path prefixes in a working copy of a research CSV manifest."""

import argparse
import csv
from pathlib import Path


def remap(source, destination, mappings):
    if not mappings or any(not prefix.strip("/\\") for prefix, _ in mappings):
        raise ValueError("Each mapping needs a nonempty source prefix.")
    ordered = sorted(
        ((prefix.replace("\\", "/").rstrip("/"), target.resolve(strict=True))
         for prefix, target in mappings),
        key=lambda mapping: len(mapping[0]),
        reverse=True,
    )
    changed = 0
    with source.open(encoding="utf-8-sig", newline="") as incoming:
        reader = csv.DictReader(incoming)
        if not reader.fieldnames or len(set(reader.fieldnames)) != len(reader.fieldnames):
            raise ValueError("Expected a CSV with distinct field names.")
        fields = [name for name in reader.fieldnames if "path" in name.lower()
                  or name in {"camera_json", "camera_dn_json", "cameras_json"}]
        rows = list(reader)
        if any(None in row or None in row.values() for row in rows):
            raise ValueError("CSV row length differs from header length.")
        for row in rows:
            for field in fields:
                value = row[field].replace("\\", "/")
                for prefix, target in ordered:
                    if value == prefix or value.startswith(prefix + "/"):
                        rest = value[len(prefix):].lstrip("/")
                        mapped = (target / rest).resolve()
                        if not mapped.is_relative_to(target):
                            raise ValueError(f"Mapped path escapes its destination in {field}.")
                        row[field] = str(mapped)
                        changed += 1
                        break
        if not changed:
            raise ValueError("No path fields matched the supplied prefixes.")
        with destination.open("x", encoding="utf-8", newline="") as outgoing:
            writer = csv.DictWriter(outgoing, fieldnames=reader.fieldnames)
            writer.writeheader()
            writer.writerows(rows)
    return changed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--map", action="append", nargs=2, required=True,
                        metavar=("OLD_PREFIX", "LOCAL_DIRECTORY"))
    args = parser.parse_args()
    try:
        count = remap(args.input, args.output, [(old, Path(local)) for old, local in args.map])
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{exc}\n")
    print(f"Remapped {count} path values.")


if __name__ == "__main__":
    main()
