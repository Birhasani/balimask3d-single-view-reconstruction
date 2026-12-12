"""Download one approved BaliMask3D checkpoint and verify its bytes."""

import argparse
import hashlib
import json
import os
from pathlib import Path


REGISTRY = Path(__file__).resolve().parents[1] / "configs/checkpoint_registry.json"


def load_registry():
    return json.loads(REGISTRY.read_text(encoding="utf-8"))


def download_checkpoint(scenario, output_dir="checkpoints", *, token=None):
    from huggingface_hub import hf_hub_download

    entry = load_registry()[scenario]
    # Do not silently use cached credentials for this public release.
    # An explicit HF_TOKEN remains available for gated resources.
    if token is None:
        token = os.environ.get("HF_TOKEN") or False
    path = Path(hf_hub_download(
        repo_id=entry["model_repo"], filename=entry["path_in_repo"],
        local_dir=output_dir, token=token,
    ))
    if path.stat().st_size != entry["size_bytes"]:
        raise ValueError(f"Unexpected checkpoint size: {path}")
    with path.open("rb") as weight:
        digest = hashlib.file_digest(weight, "sha256").hexdigest()
    if digest != entry["sha256"]:
        raise ValueError(f"Checkpoint SHA256 mismatch: {path}")
    return path.resolve()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenario", choices=load_registry())
    parser.add_argument("--output-dir", default="checkpoints")
    args = parser.parse_args()
    print(download_checkpoint(args.scenario, args.output_dir))


if __name__ == "__main__":
    main()
