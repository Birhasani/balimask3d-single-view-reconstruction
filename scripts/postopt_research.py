"""One-mesh adapter for the canonical training-template research notebook."""

import ast
import json
import math
from pathlib import Path
import time
import traceback


NOTEBOOK = (Path(__file__).resolve().parents[1] / "notebooks/05_post_optimization"
            / "template_guided_optimization.ipynb")


def research_functions(overrides=None):
    """Load definitions and literal defaults without running notebook batch cells."""
    import numpy as np
    import pandas as pd
    import trimesh
    from scipy import sparse
    from scipy.spatial import cKDTree

    cells = json.loads(NOTEBOOK.read_text(encoding="utf-8-sig"))["cells"]
    settings = {}
    functions = []
    for cell in cells:
        source = "".join(cell["source"])
        if "3) Configuration" in source:
            for node in ast.parse(source).body:
                if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
                    settings[node.targets[0].id] = ast.literal_eval(node.value)
        elif any(marker in source for marker in (
            "def apply_final_manifest_transform(", "def apply_template_guidance(", "def post_optimize_one("
        )):
            functions.extend(node for node in ast.parse(source).body if isinstance(node, ast.FunctionDef))
    names = [node.name for node in functions]
    if len(functions) != 25 or len(set(names)) != len(names) or "post_optimize_one" not in names:
        raise RuntimeError("The structure of the canonical optimization notebook changed.")
    overrides = overrides or {}
    unknown = set(overrides) - settings.keys()
    if unknown:
        raise ValueError(f"Unknown optimization settings: {sorted(unknown)}")
    settings.update(overrides)
    namespace = dict(settings, Path=Path, math=math, time=time, traceback=traceback,
                     np=np, pd=pd, trimesh=trimesh, sparse=sparse, cKDTree=cKDTree)
    module = ast.Module(body=functions, type_ignores=[])
    exec(compile(module, str(NOTEBOOK), "exec"), namespace)
    return namespace


def standalone_stages(mesh, transform, research, thickness_prior=None):
    """Apply only the canonical stages that can run without a reference mesh."""
    cfg = research
    oriented = cfg["apply_final_manifest_transform"](mesh, transform, gt_mesh=None)
    cleaned, _ = cfg["keep_main_components"](
        cfg["mesh_basic_cleanup"](oriented),
        cfg["KEEP_COMPONENT_MIN_FACE_RATIO"], cfg["KEEP_COMPONENT_MIN_FACES"],
    )
    stages = {"00_oriented_raw": oriented, "01_cleanup": cleaned}
    current = cleaned
    if thickness_prior is not None and cfg["ENABLE_THIN_MASK_CORRECTION"]:
        current, _ = cfg["apply_thin_mask_correction"](
            current, thickness_prior, axis=cfg["THICKNESS_AXIS"],
            width_axis=cfg["WIDTH_AXIS"], clip=cfg["THIN_SCALE_CLIP"],
        )
        stages["02_thin"] = current
    if cfg["ENABLE_SYMMETRY"]:
        current = cfg["apply_soft_symmetry"](
            current, axis=cfg["SYMMETRY_AXIS"], alpha=cfg["SYMMETRY_ALPHA"],
            iterations=cfg["SYMMETRY_ITERATIONS"],
        )
        stages["03_symmetry"] = current
    if cfg["ENABLE_DETAIL_TRANSFER"]:
        current, _ = cfg["add_detail_displacement"](cleaned, current, beta=cfg["DETAIL_BETA"])
        stages["05_detail_preserved"] = current
    if cfg["ENABLE_TAUBIN_SMOOTHING"]:
        current = cfg["taubin_smooth_mesh"](
            current, iterations=cfg["SMOOTH_ITERATIONS"], lamb=cfg["SMOOTH_LAMB"],
            nu=cfg["SMOOTH_NU"], weights=cfg["curvature_weights"](current),
        )
    stages["06_final_smooth"] = cfg["mesh_basic_cleanup"](current)
    return stages
