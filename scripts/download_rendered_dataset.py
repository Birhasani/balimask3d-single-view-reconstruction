"""Download and verify the complete rendered dataset or a split/object subset."""

import argparse
import csv
import hashlib
import json
import os
from pathlib import Path, PurePosixPath


CONFIG_PATH = Path(__file__).resolve().parents[1] / "configs" / "rendered_dataset.json"
DATASET = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
REPO_ID = DATASET["repo_id"]
DEFAULT_DESTINATION = Path("workspace") / DATASET["layout"]
DEFAULT_REVISION = DATASET.get("revision", "main")
VIEW_MANIFESTS = (
    "metadata/balimask3d_bali36_rgb_mask_depth_normal_exact_rgb_setup_split.csv",
    "metadata/balimask3d_bali36_rgb_mask_depth_normal_exact_rgb_setup_split_COLAB.csv",
)
PATH_COLUMNS = {
    "rgb_path", "mask_path", "depth_path", "depth_exr_path", "normal_path",
    "depth_stats_path", "camera_json", "camera_dn_json", "gt_mesh_path",
    "mesh_src_path", "camera_json_path", "depth_vis_path", "normal_png_path",
}


def checked_path(relative):
    path = PurePosixPath(relative)
    if path.is_absolute() or ".." in path.parts or "\\" in relative or ":" in relative:
        raise ValueError(f"Invalid dataset path: {relative}")
    return path


def verify(path, digest, size=None):
    if size is not None and path.stat().st_size != size:
        raise ValueError(f"Size mismatch: {path}")
    with path.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != digest:
            raise ValueError(f"SHA256 mismatch: {path}")


def materialize_view_csv(origin, target, root, objects):
    """Bind the original notebook columns to the selected local files."""
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = target.with_suffix(".csv.tmp")
    with origin.open(encoding="utf-8", newline="") as source, temporary.open(
        "w", encoding="utf-8", newline=""
    ) as dest:
        reader = csv.DictReader(source)
        writer = csv.DictWriter(dest, fieldnames=reader.fieldnames)
        writer.writeheader()
        for row in reader:
            if row["mask_id"] not in objects:
                continue
            for column in PATH_COLUMNS.intersection(row):
                local = (root / checked_path(row[column])).resolve()
                if not local.is_relative_to(root) or not local.is_file():
                    raise FileNotFoundError(f"Manifest references an unavailable file: {local}")
                row[column] = str(local)
            writer.writerow(row)
    temporary.replace(target)


def download(destination, split=None, masks=None, revision=DEFAULT_REVISION):
    from huggingface_hub import HfApi, hf_hub_download, snapshot_download

    root = Path(destination).resolve()
    # Public release is anonymous by default; HF_TOKEN is opt-in for gated copies.
    token = os.environ.get("HF_TOKEN") or False
    commit = HfApi().dataset_info(REPO_ID, revision=revision, token=token).sha
    if not commit:
        raise RuntimeError("Could not resolve the dataset revision.")

    def fetch(filename):
        return Path(hf_hub_download(
            repo_id=REPO_ID, repo_type="dataset", filename=filename,
            revision=commit, token=token,
        ))

    sums = {}
    for line in fetch("SHA256SUMS").read_text(encoding="utf-8").splitlines():
        digest, relative = line.split("  ", 1)
        sums[checked_path(relative).as_posix()] = digest
    manifest = fetch("dataset_manifest.csv")
    verify(manifest, sums["dataset_manifest.csv"])
    with manifest.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    objects = {r["mask_id"] for r in rows if r["mask_id"] and (split is None or r["split"] == split)}
    if masks:
        if set(masks) - objects:
            raise ValueError("An object ID is absent from the requested split or dataset.")
        objects.intersection_update(masks)
    selected = {
        checked_path(r["path"]).as_posix(): r for r in rows
        if (not r["mask_id"] or r["mask_id"] in objects) and r["path"] not in VIEW_MANIFESTS
    }
    snapshot_download(
        REPO_ID, repo_type="dataset", revision=commit, token=token, local_dir=root,
        allow_patterns=list(selected),
    )
    for relative, row in selected.items():
        if row["sha256"] != sums[relative]:
            raise ValueError(f"Manifest and SHA256SUMS differ: {relative}")
        verify(root / relative, row["sha256"], int(row["bytes"]))
    for relative in VIEW_MANIFESTS:
        portable = fetch(relative)
        verify(portable, sums[relative])
        materialize_view_csv(portable, root / relative, root, objects)
    print(f"Verified {len(selected)} data files for {len(objects)} objects at {commit}.")
    return root


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dest", type=Path, default=DEFAULT_DESTINATION)
    parser.add_argument("--split", choices=("train", "val", "test"))
    parser.add_argument("--object", dest="masks", action="append", help="Object ID. Repeat to select more.")
    parser.add_argument("--revision", default=DEFAULT_REVISION, help="Hub revision (defaults to the release configuration)")
    args = parser.parse_args()
    print(download(args.dest, args.split, args.masks, args.revision))


if __name__ == "__main__":
    main()
