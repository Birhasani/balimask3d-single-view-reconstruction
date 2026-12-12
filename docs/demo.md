# InstantMesh demo and Spaces feasibility

## Local execution

The existing Gradio source is preserved in a private review snapshot with its license, launcher, source, registry, tests and bootstrap. Supply that application checkout to the [single-image notebook](../notebooks/06_demo/instantmesh_single_image.ipynb) using `BALIMASK3D_DEMO_ROOT` and set `BALIMASK3D_INPUT_IMAGE`. Pass a verified local fine-tuned file through `BALIMASK3D_CHECKPOINT` when available. The service uses seed 42, 75 diffusion steps and six novel views. The notebook skips orbit video and exports textured OBJ/GLB and a ZIP archive.

For the original UI, run its `scripts/bootstrap_colab.sh` in the target Python 3.12 CUDA Colab environment, then use `python app.py --host 127.0.0.1 --checkpoint-dir <directory> --output-dir <directory>`. Review the local registry before use. Its pretrained and I1 labels are swapped in the inspected working copy, and its I4 key expects `best_meshval_combined_I4_variation.pt`. Both Drive launchers request the variation filename. The demo checkpoint folder contains the topology-aware combined filename, and I4 test manifests identify the TMD checkpoint. See the [I4 mapping](checkpoints.md). The snapshot preserves those differences for review.

## Hosting assessment

- The existing app is pinned to Gradio 3.41.2 with the corresponding FastAPI, Starlette and Pydantic dependencies. Verify host compatibility before selecting a Spaces SDK and version.
- Dedicated CUDA hosting needs compatible PyTorch, CUDA toolkit, Ninja/build toolchain and nvdiffrast. Native extension and GPU-dependent preprocessing checks need a GPU validation run. Existing code lazily loads official model assets and then applies a selected reconstruction overlay. Keep Hub model identity and cache paths explicit.
- ZeroGPU uses the Gradio SDK and dynamic allocation. The app needs a compatibility review for GPU lifetime, model placement and extension builds before using an `@spaces.GPU` entry point. Dedicated GPU memory, first-request warm-up and per-request latency are unmeasured. [ZeroGPU documentation](https://huggingface.co/docs/hub/spaces-zerogpu)
- Dedicated GPU pricing is hourly and depends on the selected accelerator. Static HTML Spaces can present an approved comparison gallery without GPU execution. [Spaces overview](https://huggingface.co/docs/hub/spaces-overview) · [Hardware pricing](https://huggingface.co/pricing)

A static showcase can pair one permitted input per test object with pre/post renders, optional orbit video or a lightweight GLB, and a caption identifying the exact model and evaluation condition. Asset approval is pending. Deployment and GPU execution were unverified.


The [Colab GPU smoke notebook](../notebooks/06_demo/instantmesh_colab_gpu_smoke.ipynb) runs pretrained and I1 once each through the existing service. It accepts optional load-only checks for I2–I4, uses an authorized demo checkout and checkpoints, and records runtime and output verification.
