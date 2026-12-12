# Mesh post-optimization and saved results

The two research pipelines and one texture-bake experiment were already in GitHub. The saved results use distinct input manifests, stage sequences and evaluators.

| Workflow | Canonical implementation | Inputs and saved evidence |
| --- | --- | --- |
| Alignment audit | [Alignment and ICP notebook](../notebooks/05_post_optimization/alignment_audit_post_optimization.ipynb) | Manual orientation, cleanup, test-GT bbox and ICP alignment, template attempt, symmetry, detail preservation and final Laplacian smoothing. Covers 11 experiments on six views of mask 1. All 462 stage rows record the missing-template fallback. The template stage copies its input and can repeat cleanup. This workflow has no separate thickness-correction stage. |
| Training templates | [Template-guided notebook](../notebooks/05_post_optimization/template_guided_optimization.ipynb) | Manual orientation with recorded GT bbox alignment setting, component cleanup, thickness correction, soft symmetry, template guidance, detail displacement and final Taubin smoothing. The archived 56-sample run recorded successful template guidance. The 21 training-mask ratios are preserved in [the thickness-prior table](../configs/postopt_training_prior.csv). |
| Texture bake | [Experimental multiview bake](../notebooks/05_post_optimization/experimental_multiview_texture_bake.ipynb) | Camera JSON, RGB, masks, stage meshes and Blender. Projects multiple views and bakes vertex colors in a separate experiment. This does not establish texture recovery for geometry-only optimization. |

The notebooks already contain the implementation, parameter cells, dependency setup and export and visualization functions. The [calibrated evaluator](../notebooks/04_evaluation/calibrated_render_and_geometry.ipynb) and [published CSVs](../results/README.md) remain the reference for comparisons. Use the [evaluation protocols](evaluation_protocols.md) for scope, formulas and alignment caveats.

The saved alignment audit uses 12,000 ICP samples with at most 40 iterations, X-axis symmetry strength 0.35, and three final Laplacian iterations with lambda 0.15. The training-template defaults clip thickness scaling to 0.70–1.05, use symmetry alpha 0.045 for 12 iterations, template alpha 0.08 for five iterations, and four Taubin iterations with lambda 0.25 and nu −0.28. The demo keeps those notebook defaults unless the user explicitly overrides them.

## One-mesh demonstration

Use the [CPU notebook](../notebooks/06_demo/mesh_post_optimization.ipynb) and an authorized checkout of this release. For private Colab access, download the code archive from GitHub, upload and extract it in the runtime, then set RELEASE_ROOT to the extracted checkout. The adapter loads the actual stage function definitions and literal defaults from the training-template notebook without running its batch cells. The demo uses Trimesh 4.4.9, NumPy, pandas, SciPy and Plotly. The historical research environment was not locked in full.

- **Mode A** accepts OBJ, PLY or GLB surface geometry and applies the source orientation and cleanup, soft symmetry, detail preservation and Taubin smoothing routines. Thickness correction is available with an explicit thickness-to-width prior. There is no GT alignment or template guidance. A supplied GT can be used for metrics in its existing coordinate basis after optimization.
- **Mode B** calls the original per-sample research function. It requires GT in the correct basis and uses the provided orientation and bbox setting. With a template, it matches the template to the prediction with bbox alignment and rigid ICP before guidance. With no template, guidance keeps its input and thickness correction uses the saved training median, if enabled. The original per-stage geometry evaluator runs against GT in this mode. To reproduce a saved sample, supply its original prediction, transform fields and recorded training template. The alignment audit instead uses ICP against test GT and has its own original notebook.
- Both modes export OBJ geometry. Component cleanup can alter vertex and face counts. Existing UVs, textures and materials may be lost. For appearance comparisons use the archived outputs and linked textures when available.

## Download saved results

The [private reconstruction-results dataset](https://huggingface.co/datasets/Withmebear/balimask3d-reconstruction-results) includes the saved predictions and before/after pairs keyed by protocol, scenario, object, and view. Read its results manifest before selecting an artifact. The calibrated cohort has 80 exact archived input meshes and 48 documented missing paths for InstantMesh I1–I4. No similarly named prediction was substituted. The alignment audit provides 66 pairs across all scenarios, and the separate training-template run provides 56 pairs. Each archive preserves the original mesh precision.

Authenticate to the private Hub using a read credential, then fetch the index first:

```bash
hf auth login
hf download Withmebear/balimask3d-reconstruction-results results_manifest.csv SHA256SUMS --repo-type dataset --revision 8fa68b511c4b36e2a815f93a6950cc0772e117ec --local-dir workspace/results-download
```

Use the exact relative path from the desired manifest row in a second download command at the same revision. Fetch its listed materials and textures to the same directory when needed, preserving paths. The manifest SHA256 can be checked against the selected file without downloading the entire archive.

Use the [rendered dataset](https://huggingface.co/datasets/Withmebear/balimask3d-rendered) for the normalized GT and training templates 20, 23 and 26. The aligned audit reference comes from a separate original-geometry basis. Checkpoint candidates and their evidence are recorded per protocol. Results tagged pretrained and most post-optimization rows do not have independently verified weight identities. TripoSR final checkpoint-to-result mapping remains unresolved.

## Web demo

The existing Gradio UI runs image-to-mesh reconstruction, preview and export. Its service and registry have no mesh post-optimization workflow. The CPU notebook is the primary demonstration. A future opt-in interface should use a separate mesh input and job, keep reference inputs explicit, and test import/export, cancellation and resource limits before integration.
