# InstantMesh demo and Spaces feasibility

## Local execution

The [original launcher](../demo/instantmesh/app.py) and Gradio UI use the existing InstantMesh service. The release includes the snapshot's bootstrap, dependency pins and historical registry. The published overlay excludes files carrying restrictive NVIDIA notices and the local Zero123++ pipeline directory. Supply those files from a checkout you are authorized to use. For the closest reproduction, use the original demo checkout. The exact required paths are in [local_dependencies.json](../demo/instantmesh/local_dependencies.json).

In a separate Python 3.12 Linux CUDA environment with compatible PyTorch and torchvision, run this from the release checkout:

```bash
python scripts/prepare_instantmesh_demo.py /path/to/authorized-demo-checkout ./instantmesh-runtime
cd instantmesh-runtime
bash scripts/bootstrap_colab.sh
cd ..
# Optional, once per desired scenario. Use an account with private Hub access.
python scripts/download_checkpoint.py I1 --output-dir ./checkpoints
cd instantmesh-runtime
python app.py --host 127.0.0.1 --config configs/release_registry.yaml --checkpoint-dir ../checkpoints --output-dir ../outputs
```

Open http://127.0.0.1:7860 in a local browser or forward the port over authenticated SSH. The [notebook launcher](../notebooks/06_demo/launch_gradio.ipynb) uses the same command. Official dependencies are loaded when needed. Download each fine-tuned variant before selecting it in the Gradio interface. Use separate runtime checkouts or explicit paths when running workflows in one notebook environment.

The release registry fixes the swapped pretrained and I1 labels and references the verified TMD and Combined files under separate entries. The historical registry still shows the old labels and the unlocated I4 variation. See the [checkpoint mapping](checkpoints.md). The application code and UI were copied from the snapshot. The [single-image workflow](../notebooks/06_demo/instantmesh_inference.ipynb) uses seed 42, 75 diffusion steps and six novel views, skips orbit video and exports textured OBJ, GLB and ZIP.

## Hosting assessment

- The existing app is pinned to Gradio 3.41.2 with the corresponding FastAPI, Starlette and Pydantic dependencies. Verify host compatibility before selecting a Spaces SDK and version.
- Dedicated CUDA hosting needs compatible PyTorch, CUDA toolkit, Ninja/build toolchain and nvdiffrast. Native extension and GPU-dependent preprocessing checks need a GPU validation run. Existing code lazily loads official model assets and then applies a selected reconstruction overlay. Keep Hub model identity and cache paths explicit.
- ZeroGPU uses the Gradio SDK and dynamic allocation. The app needs a compatibility review for GPU lifetime, model placement and extension builds before using an `@spaces.GPU` entry point. Dedicated GPU memory, first-request warm-up and per-request latency are unmeasured. [ZeroGPU documentation](https://huggingface.co/docs/hub/spaces-zerogpu)
- Dedicated GPU pricing is hourly and depends on the selected accelerator. Static HTML Spaces can present an approved comparison gallery without GPU execution. [Spaces overview](https://huggingface.co/docs/hub/spaces-overview) · [Hardware pricing](https://huggingface.co/pricing)

A static showcase can pair one permitted input per test object with pre/post renders, optional orbit video or a lightweight GLB, and a caption identifying the exact model and evaluation condition. A [paired research preview](../assets/showcase/README.md) is available. Deployment and GPU execution remain unverified.


The [Colab GPU smoke notebook](../notebooks/06_demo/instantmesh_colab_gpu_smoke.ipynb) runs pretrained and I1 once each through the existing service. It accepts optional load-only checks for I2–I4, uses an authorized demo checkout and checkpoints, and records runtime and output verification.
