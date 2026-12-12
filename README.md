# BaliMask3D single-view reconstruction

**Optimisasi Mesh pada Model Single-View 3D Reconstruction Berbasis Deep Learning untuk Objek Topeng Bali**
*Mesh Optimization for Deep Learning–Based Single-View 3D Reconstruction of Balinese Masks*
Undergraduate thesis by Birhasani Raka Abiansyah.

This study evaluates how single-image 3D reconstruction handles the shape and thickness of Balinese masks. It compares pretrained TripoSR, InstantMesh and Wonder3D, evaluates eight fine-tuning scenarios, and investigates staged mesh post-optimization with training-set templates.

## Workflow

```mermaid
flowchart LR
    A[Normalize meshes] --> B[Render 36 views per object]
    B --> C[Object-level train, validation and test splits]
    C --> D[Pretrained baselines and fine-tuning]
    D --> E[Calibrated geometry and render evaluation]
    D --> F[Template-guided mesh post-optimization]
    F --> G[Stage-wise evaluation]
```

| Step | Implementation | Inputs and outputs |
| --- | --- | --- |
| 1 | [Dataset preparation](notebooks/01_dataset_preparation/) | Authorized meshes → normalized meshes, RGB, masks, depth, normals and metadata |
| 2 | [Pretrained baselines](notebooks/02_baseline/) | Test images and official base weights → predicted meshes |
| 3 | [Fine-tuning](notebooks/03_finetuning/) | T1–T4 and I1–I4 → validation checkpoints and predictions |
| 4 | [Calibrated evaluation](notebooks/04_evaluation/) | Oriented prediction manifest and calibrated render tables → geometry metrics and combined results |
| 5 | [Post-optimization](notebooks/05_post_optimization/) | Predictions, multi-view mask descriptors and training meshes → staged meshes and metric tables |
| 6 | [Single-image InstantMesh](notebooks/06_demo/instantmesh_single_image.ipynb) | User image and the research demo service → OBJ, GLB and ZIP |

## Data, environment and model weights

BaliMask3D contains 27 objects and 972 rendered views. The [split configuration](configs/object_split.json) records 21 training, 3 validation and 3 test objects. Use the two acquisition options in the [dataset guide](docs/dataset.md). The [official Figshare release](https://doi.org/10.6084/m9.figshare.28730099) contains the original objects. The [private Hugging Face dataset](https://huggingface.co/datasets/Withmebear/balimask3d-rendered) contains the thesis renders and normalized meshes, so you can start training without rerendering.

Set `BALIMASK3D_WORKSPACE` to a writable directory with working copies of the authorized inputs. Use separate environments for each baseline, training workflow and the demo. The [reproducibility guide](docs/reproducibility.md) describes setup and the remaining runtime dependencies. [Scenario configuration](configs/training_scenarios.json) distinguishes notebook defaults from values observed in history logs. The fine-tuned checkpoints are hosted in private Hugging Face repositories: [TripoSR T1-T4](https://huggingface.co/Withmebear/balimask3d-triposr-finetuned) and [InstantMesh I1-I4](https://huggingface.co/Withmebear/balimask3d-instantmesh-finetuned). Access requires permission to those private repositories. The [checkpoint guide](docs/checkpoints.md) lists download commands, SHA256 verification, and result-linkage caveats.

## One-image inference and Gradio

Open the notebooks in separate environments. In Colab, enable access to private GitHub repositories and authorize GitHub when prompted. Alternatively download the notebook from GitHub and upload it to Colab. The notebook runtime still needs any local checkouts or dependencies specified in the opening cell.

- TripoSR pretrained and T1-T4 ([notebook](notebooks/06_demo/triposr_single_image.ipynb) | [Open in Colab](https://colab.research.google.com/github/Birhasani/balimask3d-single-view-reconstruction/blob/main/notebooks/06_demo/triposr_single_image.ipynb))
- InstantMesh pretrained and I1-I4 ([notebook](notebooks/06_demo/instantmesh_inference.ipynb) | [Open in Colab](https://colab.research.google.com/github/Birhasani/balimask3d-single-view-reconstruction/blob/main/notebooks/06_demo/instantmesh_inference.ipynb))
- Wonder3D pretrained ([notebook](notebooks/06_demo/wonder3d_inference.ipynb) | [Open in Colab](https://colab.research.google.com/github/Birhasani/balimask3d-single-view-reconstruction/blob/main/notebooks/06_demo/wonder3d_inference.ipynb))
- Gradio web launcher [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Birhasani/balimask3d-single-view-reconstruction/blob/main/notebooks/06_demo/launch_gradio_web.ipynb)

Use the [checkpoint downloader](docs/checkpoints.md) to fetch one verified file at a time. For the web demo, use a fresh Python 3.12 Colab GPU runtime with a CUDA toolkit compatible with PyTorch. Start with pretrained InstantMesh and add I1, I2, I3, I4-TMD or I4-Combined as needed. The app displays six synthesized views and an interactive mesh, and exports GLB, textured OBJ in ZIP, and an orbit MP4 when enabled. Gradio share links are temporary and depend on the active runtime. See the [launch and troubleshooting guide](docs/demo.md).

## Results and interpretation

The [calibrated evaluation table](results/calibrated_render_geometry_ranking.csv) preserves the 11 aggregate rows exported by the evaluation notebook. Wonder3D Pretrained ranks first in its combined ranking, followed by TripoSR T1 and InstantMesh I1. The evaluation uses Chamfer distance, percentile Hausdorff distance, F-score, thickness ratio error, silhouette IoU, depth MAE and normal cosine similarity. See the [research audit](docs/research-audit.md) for formulas, metric differences and test-time access to ground-truth information.

The training-template run selects references using multi-view target-mask descriptors. The separate alignment audit uses test GT bounds and ICP, and its template stage falls back to a copy. A [paired InstantMesh I1 preview](assets/showcase/README.md) illustrates the oriented and final stages for one test view.

## Mesh post-optimization and saved reconstructions

Use the [one-mesh notebook](notebooks/06_demo/mesh_post_optimization.ipynb) or [Open in Colab](https://colab.research.google.com/github/Birhasani/balimask3d-single-view-reconstruction/blob/main/notebooks/06_demo/mesh_post_optimization.ipynb) for OBJ, PLY, or GLB inputs and OBJ geometry export. Standalone mode runs the supported geometry stages without GT. The reference-assisted mode uses the training-template pipeline with GT, an optional training template, and recorded orientation settings.

Get exact available evaluation meshes and pre/post pairs from the [private reconstruction-results dataset](https://huggingface.co/datasets/Withmebear/balimask3d-reconstruction-results). The [pipeline guide](docs/post_optimization.md) distinguishes both protocols, the missing-template fallback, GT alignment, checkpoint lineage and texture limitations. See the [exported result values](results/README.md) and the [existing I1 comparison preview](assets/showcase/README.md). The new one-mesh workflow has not been run end to end on research data.

| Archived pre/post example | Samples | Mean Chamfer distance, before → after |
| --- | ---: | ---: |
| Alignment audit, InstantMesh I1 | 6 views of mask 1 | 0.33118 → 0.13929 |
| Training-template run, InstantMesh I1 | 12 views across 3 masks | 0.45354 → 0.45713 |

Values are rounded here. The audit delta includes test-GT alignment. Each row uses its own metric protocol and sample selection. [Alignment-audit CSV](results/alignment_audit_prepost_wide.csv) · [Training-template CSV](results/template_guided_prepost_by_model.csv)

## Demo and citation

The [demo guide](docs/demo.md) documents the original Gradio application, a single-image inference notebook and the feasibility of a Hugging Face Space. GPU runtime validation is pending.

For citation use [CITATION.cff](CITATION.cff). See [third-party notices](THIRD_PARTY_NOTICES.md) for model and dependency attribution.

### Mulai cepat

Siapkan salinan data yang telah diizinkan, atur `BALIMASK3D_WORKSPACE`, lalu buka notebook sesuai tahap penelitian. Untuk satu gambar, gunakan notebook InstantMesh pada tahap 6 dan ikuti petunjuk lingkungan CUDA pada panduan demo.

The [alignment-audit final-stage table](results/alignment_audit_final_stage.csv) matches the defense slides for the four rounded Wonder3D geometry metrics. It uses six views of test mask 1 and ground-truth alignment. The [alignment-audit pre/post comparison](results/alignment_audit_prepost_wide.csv) and the [separate template-guided stage aggregate](results/template_guided_prepost_by_model.csv) preserve their respective source protocols.


For the exact result scopes and the verified checkpoint lineage, see [evaluation protocols](docs/evaluation_protocols.md), [checkpoint verification and download](docs/checkpoints.md) and [redistribution review](docs/redistribution.md). The [Colab GPU smoke test](notebooks/06_demo/instantmesh_colab_gpu_smoke.ipynb) checks pretrained and I1 on one input and records their exports.
