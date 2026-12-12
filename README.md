# BaliMask3D: Single-View 3D Reconstruction and Mesh Optimization

[![Open InstantMesh Gradio on Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Birhasani/balimask3d-single-view-reconstruction/blob/main/notebooks/06_demo/launch_gradio_web.ipynb)

**Thesis:** *Optimisasi Mesh pada Model Single-View 3D Reconstruction Berbasis Deep Learning untuk Objek Topeng Bali*<br>
**English:** *Mesh Optimization for Deep Learning-Based Single-View 3D Reconstruction of Balinese Masks*<br>
**Author:** Birhasani Raka Abiansyah

This undergraduate thesis studies single-image 3D reconstruction for Balinese masks. It compares pretrained TripoSR, InstantMesh and Wonder3D, evaluates eight fine-tuning scenarios, and investigates reference-assisted and geometry-only mesh post-optimization. The release preserves the research implementations and reported values while documenting where saved artifacts do not establish a result's exact provenance.

## Research ecosystem

```mermaid
flowchart LR
    A[Original BaliMask3D objects<br/>Figshare] --> B[Normalize and render<br/>27 objects × 36 views]
    B --> C[Rendered training dataset<br/>21 / 3 / 3 objects]
    C --> D[Pretrained baselines<br/>TripoSR · InstantMesh · Wonder3D]
    C --> E[Fine-tuning<br/>TripoSR T1–T4 · InstantMesh I1–I4]
    D --> F[Single-view mesh predictions]
    E --> F
    F --> G[Calibrated evaluation]
    F --> H[Reference-assisted<br/>post-optimization]
    H --> I[Archived pre/post results]
```

## Start here

| Resource | What it contains |
| --- | --- |
| [GitHub source](https://github.com/Birhasani/balimask3d-single-view-reconstruction) | Notebooks, source, configurations, documentation and preserved result tables |
| [TripoSR fine-tuned checkpoints](https://huggingface.co/Withmebear/balimask3d-triposr-finetuned) | T1–T4 checkpoints and model card |
| [InstantMesh fine-tuned checkpoints](https://huggingface.co/Withmebear/balimask3d-instantmesh-finetuned) | I1–I4 TMD and the distinct I4 Combined alternative |
| [Original BaliMask3D (Figshare)](https://doi.org/10.6084/m9.figshare.28730099) | Original research objects by the dataset authors |
| [BaliMask3D Rendered dataset](https://huggingface.co/datasets/Withmebear/balimask3d-rendered) | Thesis RGB, mask, depth, normal, camera data, splits and normalized meshes |
| [Reconstruction results](https://huggingface.co/datasets/Withmebear/balimask3d-reconstruction-results) | Selected baseline and fine-tuned meshes, pre/post pairs, tables and manifests |
| [Gradio web launcher on Colab](https://colab.research.google.com/github/Birhasani/balimask3d-single-view-reconstruction/blob/main/notebooks/06_demo/launch_gradio_web.ipynb) | Existing InstantMesh app; temporary share link needs an active runtime |
| [v1.0.0-thesis release notes](docs/release-v1.0.0-thesis.md) | Release contents, validation status and unresolved research limitations |

## Research overview and contributions

The study evaluates single-view reconstruction for 27 Balinese mask objects, with 36 rendered views per object and object-level train/validation/test partitions of 21/3/3. Contributions include a multi-modal rendered research dataset, baseline and fine-tuning experiments, geometry and render evaluation, and staged mesh post-optimization experiments. The original BaliMask3D objects remain attributed to I Nyoman Tri Anindia Putra, Anny Yuniarti and Hadziq Fabroyir; the thesis author produced the derived render/preprocessing release.

## Methodology

1. Normalize source geometry and render RGB, segmentation, depth, normal and camera metadata.
2. Evaluate pretrained TripoSR, InstantMesh and Wonder3D, then fine-tune TripoSR (T1–T4) and InstantMesh (I1–I4).
3. Evaluate saved predictions with the implementations and protocol-specific alignment documented in [evaluation protocols](docs/evaluation_protocols.md).
4. Compare the separate alignment-audit and training-template post-optimization runs. Their inputs, reference use and metrics differ; see [post-optimization](docs/post_optimization.md) and [research audit](docs/research-audit.md).

### Repository structure

```text
configs/       Dataset splits, cameras, rendering and scenario registries
demo/          Existing InstantMesh Gradio application overlay
docs/          Dataset, environment, evaluation, licensing and workflow notes
notebooks/     Canonical preparation, baseline, training, evaluation and demo notebooks
results/       Preserved aggregate CSV exports and interpretation
scripts/       Download, validation and release helper utilities
assets/        Approved lightweight research previews and templates
requirements/  Workflow-specific dependency pins
```

## Quick start

Clone the public source and create a separate environment for the selected model family. The notebooks contain the research setup; full dependency sets are not combined because model stacks have incompatible requirements. Begin with the workflow-specific [reproducibility guide](docs/reproducibility.md).

For an individual fine-tuned checkpoint, install `huggingface_hub` and run:

```bash
python scripts/download_checkpoint.py I1 --output-dir checkpoints
```

Use `T1`, `T2`, `T3`, `T4`, `I1`, `I2`, `I3`, `I4-TMD` or `I4-Combined`. Public downloads work without a token. Set `HF_TOKEN` only if using a gated resource or an account-specific Hub policy. The downloader verifies size and SHA256. See [checkpoint details](docs/checkpoints.md).

## Dataset acquisition

Choose one of two paths in the [dataset guide](docs/dataset.md):

- **Option A:** obtain the original objects from [Figshare](https://doi.org/10.6084/m9.figshare.28730099) and reproduce normalization/rendering with the preparation notebooks. This requires Blender and takes additional rendering time.
- **Option B:** download the ready-to-use [rendered dataset](https://huggingface.co/datasets/Withmebear/balimask3d-rendered), with verified full, split or object selection. The pinned source contains 27 objects × 36 views (972 views), 1024×1024 render modalities and normalized geometry. The 21/3/3 object split is preserved. Mask 11 uses the recorded radius 1.2; other objects use 3.0.

```bash
python scripts/download_rendered_dataset.py --split test --dest workspace/test-only/Dataset/BaliMask3D
```

The script pins the published dataset revision in `configs/rendered_dataset.json`, verifies hashes and writes local-path CSV variants. Download the full archive only when the selected workflow needs all training data and templates.

## Pretrained and fine-tuned models

| Family | Inference notebook | Fine-tuned weights |
| --- | --- | --- |
| TripoSR pretrained and T1–T4 | [Notebook](notebooks/06_demo/triposr_single_image.ipynb) · [Open in Colab](https://colab.research.google.com/github/Birhasani/balimask3d-single-view-reconstruction/blob/main/notebooks/06_demo/triposr_single_image.ipynb) | [T1–T4 Hub repository](https://huggingface.co/Withmebear/balimask3d-triposr-finetuned) |
| InstantMesh pretrained and I1–I4 | [Notebook](notebooks/06_demo/instantmesh_inference.ipynb) · [Open in Colab](https://colab.research.google.com/github/Birhasani/balimask3d-single-view-reconstruction/blob/main/notebooks/06_demo/instantmesh_inference.ipynb) | [I1–I4 Hub repository](https://huggingface.co/Withmebear/balimask3d-instantmesh-finetuned) |
| Wonder3D pretrained | [Notebook](notebooks/06_demo/wonder3d_inference.ipynb) · [Open in Colab](https://colab.research.google.com/github/Birhasani/balimask3d-single-view-reconstruction/blob/main/notebooks/06_demo/wonder3d_inference.ipynb) | No BaliMask3D Wonder3D fine-tuned checkpoint is released |

InstantMesh I4 TMD is the evaluated checkpoint. I4 Combined is a separate validation-selected alternative, not a replacement for TMD. The historically configured I4 variation checkpoint was not located. Checkpoint compatibility and result-lineage qualifications are in the [checkpoint guide](docs/checkpoints.md).

## Training and evaluation

Use notebooks in `01_dataset_preparation`, `02_baseline`, `03_finetuning` and `04_evaluation` in order, with the appropriate isolated environment and data acquisition route. Scenario settings are recorded in [`configs/training_scenarios.json`](configs/training_scenarios.json); unresolved values are labeled rather than inferred. The calibrated ranking and original CSV exports are in [`results/`](results/README.md).

The calibrated table reports means for 128 rows across 11 experiments. Its saved geometry uses GT bounding-box center/scale alignment; it uses a bidirectional maximum of directed P95 distances under the `UHD95` name and F-score threshold 0.03. Render metrics are imported from saved fields whose exact producer remains unresolved. The alignment-audit and training-template tables use different samples, metric details and ground-truth/reference access. Do not compare their values as if they were one protocol. Full scope and formulas are in [evaluation protocols](docs/evaluation_protocols.md).

## Mesh post-optimization

Open the [standalone mesh post-optimization notebook](notebooks/06_demo/mesh_post_optimization.ipynb) in Colab. It accepts OBJ, PLY or GLB geometry and exports OBJ geometry. Standalone mode uses reference-free geometry stages; reference-assisted mode requires the documented ground truth and may use a training template. The alignment audit's requested template was missing in every saved sample and its stage copied the aligned input. A separate training-template run did record successful guidance for 56 samples. Component cleanup can change topology; UVs, materials and textures are not guaranteed to survive. No texture recovery is claimed.

Browse the [reconstruction-results archive](https://huggingface.co/datasets/Withmebear/balimask3d-reconstruction-results) for its indexed mesh artifacts and preserved CSV tables. The existing [InstantMesh I1 preview](assets/showcase/README.md) is a saved research output, not a new rendering.

## Interactive web demo

The existing Gradio application supports InstantMesh image upload, seed/step settings, six-view synthesis, mesh reconstruction, interactive viewing and GLB/OBJ ZIP export. Open the [Colab launcher](notebooks/06_demo/launch_gradio_web.ipynb) in a fresh Linux CUDA GPU runtime. Pretrained dependencies are loaded by the application; download only the selected fine-tuned checkpoint. Recommended starting hardware is a CUDA GPU with roughly 16 GB VRAM; peak use has not been measured. Gradio share links are temporary and work only while that Colab runtime and application remain active. See [launch instructions and troubleshooting](docs/demo.md). Spaces hosting is deferred; it is not required for the demonstration.

## Quantitative and qualitative results

The [calibrated table](results/calibrated_render_geometry_ranking.csv) retains the exported aggregate ranking: Wonder3D pretrained, TripoSR T1, then InstantMesh I1. The [evaluation protocols](docs/evaluation_protocols.md), [audit](docs/research-audit.md) and [results guide](results/README.md) explain that this table uses GT-based alignment and that TripoSR's exact final table-to-checkpoint mapping remains unresolved. The README does not reproduce a complete table from incomparable protocols. Saved qualitative examples are linked above and indexed by manifest in the results archive.

## Reproducibility status

Notebook JSON, selected Python syntax, configuration references, hashes, result manifests and lightweight synthetic checks have been validated. Archived files and remote metadata were checked during preparation. **No claim of end-to-end reproduction is made:** actual Colab GPU startup/inference, all checkpoint tensor loads, complete post-optimization runs and full thesis reruns have not been verified in a current runtime. Wonder3D's end-to-end mesh reconstruction is incomplete. See [reproducibility status](docs/reproducibility.md).

## Limitations

- T1–T4 are scenario-linked candidates, but exact checkpoint-to-final-table lineage is unresolved.
- The 48 calibrated InstantMesh I1–I4 input mesh paths are unavailable; saved results from other protocols are not substituted.
- Three MTL references in the rendered normalized meshes point to two missing source texture filenames.
- Mask 11 RGB and depth/normal camera centers and look-at targets differ by about 0.03746 normalized units, despite the recorded radius 1.2.
- Metric formulas and sample scopes differ across calibrated, alignment-audit and training-template results. The calibrated renderer producer is unresolved.
- Calibrated evaluation uses GT bounding-box alignment. Alignment audit uses test-GT bounding-box and ICP alignment; template-based refinement also uses reference information.
- The alignment-audit template was missing for all 66 samples (462 stage rows); its template stage used a copy fallback. Separate template-guided experiments did execute successfully for 56 samples.
- I4 TMD is the evaluated checkpoint; I4 Combined is a separate alternative. The configured historical I4 variation checkpoint is missing.
- Mesh cleanup may alter topology and discard UV/material data; texture transfer experiments do not prove texture recovery.
- GPU/Colab application validation and checkpoint tensor compatibility remain incomplete. Wonder3D end-to-end mesh validation is also incomplete.

## Citation and acknowledgements

Please cite the undergraduate thesis using [`CITATION.cff`](CITATION.cff). For the source objects, cite I Nyoman Tri Anindia Putra, Anny Yuniarti and Hadziq Fabroyir, *BaliMask3D dataset for 3D completion and reconstruction of traditional Balinese masks*, *Scientific Data* 12, 1233 (2025), [paper](https://doi.org/10.1038/s41597-025-05505-8), [dataset](https://doi.org/10.6084/m9.figshare.28730099). Credit the source dataset separately from the thesis-derived renders and preprocessing.

## Licensing

This repository combines thesis-author research material and third-party software with distinct terms. No blanket license is assigned to the entire repository. Preserve notices in [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) and review [`docs/redistribution.md`](docs/redistribution.md). Original BaliMask3D is CC BY 4.0; its attribution and source link are included in derived dataset cards. TripoSR and InstantMesh retain their respective upstream notices. Wonder3D weights, Zero123++ weights and other external dependencies are not redistributed here; obtain them under their own terms. Do not treat a code license as a blanket license for unrelated data or model assets.

### Mulai cepat (Bahasa Indonesia)

Pilih opsi data di [panduan dataset](docs/dataset.md), siapkan environment terpisah sesuai model, lalu jalankan notebook tahap demi tahap. Untuk uji satu gambar, buka notebook InstantMesh atau launcher web di Colab. Bobot publik dapat diunduh satu per satu; runtime GPU dan kompatibilitas checkpoint tetap perlu divalidasi.
