"""Runtime helpers for the Colab launcher of the existing Gradio app."""

from pathlib import Path
import re

from download_checkpoint import load_registry


UPSTREAM_URL = "https://github.com/TencentARC/InstantMesh.git"
UPSTREAM_REVISION = "08822c52fdc399b93ea00e4fa9e596344ed52ccc"
SHARE_URL = re.compile(r"Running on public URL:\s*(https://[a-z0-9-]+\.gradio\.live)\b", re.IGNORECASE)


def enabled_registry(source, destination, scenarios, checkpoint_dir):
    """Keep the release registry's IDs and expose only the requested local weights."""
    import yaml

    scenarios = set(scenarios)
    candidates = {k: v["path_in_repo"] for k, v in load_registry().items() if k.startswith("I")}
    unknown = scenarios - candidates.keys()
    if unknown:
        raise ValueError(f"Unknown InstantMesh scenarios: {sorted(unknown)}")
    selected = {candidates[key] for key in scenarios}
    registry = yaml.safe_load(Path(source).read_text(encoding="utf-8"))
    configured = {row["checkpoint"] for row in registry["models"].values() if row["type"] == "finetuned"}
    if configured != set(candidates.values()):
        raise ValueError("Release registry and checkpoint manifest disagree")
    for row in registry["models"].values():
        if row["type"] != "finetuned":
            continue
        path = row["checkpoint"]
        row["enabled"] = path in selected
        if row["enabled"] and not (Path(checkpoint_dir) / path).is_file():
            raise FileNotFoundError(f"Download the selected checkpoint first: {path}")
    destination = Path(destination)
    destination.write_text(yaml.safe_dump(registry, sort_keys=False), encoding="utf-8")
    return destination


def share_url_from_log(log):
    match = SHARE_URL.search(log)
    return match.group(1) if match else None
