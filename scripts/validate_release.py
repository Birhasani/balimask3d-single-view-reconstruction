"""Run static checks on the release candidate without importing ML packages."""

import ast
import csv
import io
import json
import re
import subprocess
import tokenize
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SECRET = re.compile(r"hf_[A-Za-z0-9]{20,}|gh[pousr]_[A-Za-z0-9]{20,}|AIza[A-Za-z0-9_-]{30,}|BEGIN [A-Z ]*PRIVATE KEY")
PRIVATE = re.compile(r"Othercomputers|My Laptop|[A-Za-z]:[\\/]+Users[\\/]|/content/drive/MyDrive/[^'\"]*Tugas_Akhir")
ALLOWED = {"", ".md", ".cff", ".json", ".csv", ".ipynb", ".py", ".txt", ".sh", ".yaml"}
SHOWCASE = {f"assets/showcase/instantmesh_i1_mask1_view000_{stage}.png" for stage in ("oriented", "final")}
TEMPLATES = {f"assets/templates/Meshes_norm_v2/{mask}/model.obj" for mask in (20, 23, 26)}
errors = []
counts = {"files": 0, "bytes": 0, "notebooks": 0, "code_cells": 0, "cell_magics": 0}

def compile_cell(source, file, number):
    lines = source.splitlines(keepends=True)
    if source.lstrip().startswith("%%"):
        counts["cell_magics"] += 1
        if source.lstrip().startswith("%%writefile") and lines[0].rstrip().endswith(".py"):
            ast.parse("".join(lines[1:]), filename=f"{file} cell {number} generated Python")
        return
    try:
        tokens = list(tokenize.generate_tokens(io.StringIO(source).readline))
    except (tokenize.TokenError, IndentationError):
        tokens = []
    string_lines = {line for t in tokens if t.type == tokenize.STRING for line in range(t.start[0] + 1, t.end[0] + 1)}
    transformed = []
    for index, line in enumerate(lines, 1):
        stripped = line.lstrip()
        if index not in string_lines and stripped.startswith(("%", "!", "?")):
            transformed.append(line[:len(line)-len(stripped)] + "pass\n")
        elif index not in string_lines and re.match(r"\s*\w+\s*=\s*!", line):
            transformed.append(re.sub(r"=\s*!.*", "= None", line))
        else:
            transformed.append(line)
    ast.parse("".join(transformed), filename=f"{file} cell {number}")

files = subprocess.check_output(["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"], cwd=ROOT).decode().split("\0")
for rel in sorted(set(filter(None, files))):
    path = ROOT / rel
    counts["files"] += 1
    counts["bytes"] += path.stat().st_size
    if rel in SHOWCASE and path.stat().st_size <= 1024**2:
        with path.open("rb") as stream:
            if stream.read(8) != b"\x89PNG\r\n\x1a\n":
                errors.append(f"Invalid PNG header in {rel}")
        continue
    if path.stat().st_size > 90 * 1024**2 or (path.suffix not in ALLOWED and rel not in TEMPLATES) or ".git" in path.parts:
        errors.append(f"Unexpected file {rel}")
        continue
    source = path.read_text(encoding="utf-8-sig")
    if path.name != Path(__file__).name and (SECRET.search(source) or PRIVATE.search(source)):
        errors.append(f"Sensitive pattern in {rel}")
    if rel.endswith(".py"):
        ast.parse(source, filename=rel)
    elif rel.endswith(".ipynb"):
        notebook = json.loads(source)
        assert notebook["nbformat"] == 4 and isinstance(notebook["cells"], list), rel
        counts["notebooks"] += 1
        for index, cell in enumerate(notebook["cells"]):
            if cell.get("outputs") or cell.get("attachments") or cell.get("execution_count") is not None:
                errors.append(f"Stored output or attachment in {rel} cell {index}")
            if cell["cell_type"] == "code":
                counts["code_cells"] += 1
                try:
                    compile_cell("".join(cell["source"]), rel, index)
                except SyntaxError as exc:
                    errors.append(f"Python syntax {rel} cell {index} line {exc.lineno}: {exc.msg}")
    elif rel.endswith(".md"):
        for target in re.findall(r"\]\(([^)]+)\)", source):
            if "://" not in target and target.split("#")[0] and not (path.parent / target.split("#")[0]).exists():
                errors.append(f"Broken link in {rel}: {target}")

splits = json.loads((ROOT / "configs/object_split.json").read_text())
assert {key:len(ids) for key,ids in splits.items()} == {"train":21,"val":3,"test":3}
assert len({item for ids in splits.values() for item in ids}) == 27
for mask in {item for ids in splits.values() for item in ids}:
    for view_set in ("cameras.json", "cameras_depth_normal.json"):
        cameras = json.loads((ROOT / "configs/cameras" / mask / view_set).read_text())
        assert {camera["view_index"] for camera in cameras} == set(range(36))
        assert len(cameras) == 36
        assert {camera["radius"] for camera in cameras} == {1.2 if mask == "11" else 3.0}
scenarios = json.loads((ROOT / "configs/training_scenarios.json").read_text())
assert set(scenarios) == {f"{family}{i}" for family in "TI" for i in range(1, 5)}
with (ROOT / "results/calibrated_render_geometry_ranking.csv").open(newline="") as stream:
    ranking = list(csv.DictReader(stream))
assert len(ranking) == 11 and len({row["experiment_name"] for row in ranking}) == 11
assert {int(row["combined_rank"]) for row in ranking} == set(range(1,12))
print(json.dumps({"counts": counts, "errors": errors}, indent=2))
raise SystemExit(bool(errors))
