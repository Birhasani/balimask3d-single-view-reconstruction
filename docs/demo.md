# InstantMesh demo and Spaces feasibility

## Colab launch

1. Open the [web launcher notebook](../notebooks/06_demo/launch_gradio_web.ipynb) in a fresh Linux GPU runtime with Python 3.12. The public source clones without credentials. Fine-tuned weights also download anonymously; set HF_TOKEN only if your Hub access policy requires it.
2. Run cells 2 through 6 to check CUDA, clone the release, assemble the original app with the pinned InstantMesh dependency files, run the original bootstrap, and cache the official DINO, Zero123++ and InstantMesh weights. Use the runtime disk or select a cache and output directory on your own mounted Drive.
3. In cell 7 choose the fine-tuned variants you want. An empty list exposes pretrained only. Cell 8 downloads just the selected files and verifies their SHA256. It builds a launch-specific registry with the existing model IDs.
4. Run cells 9 and 10. Open the URL printed by the running app. Share mode exposes the demo to anyone with the link. The link is temporary and depends on the server and Colab runtime. Run cell 11 to stop that process before changing variants or restarting.

The original source shipped an app launcher, a separate UI, service and job manager, a registry, a restricted checkpoint loader, and CUDA environment checks. Both archived Colab launchers recorded a public URL at startup. The release reuses that source, bootstrap, official model prefetch, and subprocess launch. A pinned upstream checkout supplies the 20 separately licensed dependency files. All 20 match the historical snapshot after normalizing line endings. They are fetched from upstream into the runtime. [Pinned InstantMesh revision](https://github.com/TencentARC/InstantMesh/tree/08822c52fdc399b93ea00e4fa9e596344ed52ccc)

## Local execution

From the cloned release checkout in a separate Python 3.12 Linux CUDA environment:

```bash
git clone https://github.com/TencentARC/InstantMesh.git ./instantmesh-upstream
git -C ./instantmesh-upstream checkout --detach 08822c52fdc399b93ea00e4fa9e596344ed52ccc
python scripts/prepare_instantmesh_demo.py ./instantmesh-upstream ./instantmesh-runtime
cd instantmesh-runtime
bash scripts/bootstrap_colab.sh
cd ..
# Public weights download anonymously. Set HF_TOKEN only for a gated copy.
python scripts/download_checkpoint.py I1 --output-dir ./checkpoints
cd instantmesh-runtime
python app.py --host 127.0.0.1 --config configs/release_registry.yaml --checkpoint-dir ../checkpoints --output-dir ../outputs
```

Open http://127.0.0.1:7860 or forward the port over authenticated SSH. The full local registry shows all variants. Download a variant before selecting it. The Colab launcher only exposes downloaded selections. Pretrained dependencies can also be fetched lazily by the service. The original UI retains file upload, background removal, seed and step controls, multiview display, 3D viewer, GLB and ZIP downloads, and orbit video. The historical I4 variation remains unlocated. The release registry resolves I4-TMD and I4-Combined separately. [Checkpoint guide](checkpoints.md)

## Versions and troubleshooting

- The successful historical Colab logs record Python 3.12.13, PyTorch 2.11.0+cu128 and torchvision 0.26.0+cu128. The bootstrap uses the runtime torch pair and locates nvcc for nvdiffrast. It installs nvdiffrast from the upstream Git source. Its resolved historical commit is unavailable.
- The existing bootstrap pins Gradio 3.41.2, transformers 4.38.2, diffusers 0.26.3, huggingface_hub 0.25.2, accelerate 0.27.2, tokenizers 0.15.2, NumPy 1.26.4, xatlas 0.0.11, FastAPI 0.103.0, Starlette 0.27.0 and Pydantic 1.10.23.
- Start with a dedicated NVIDIA CUDA runtime. A 16 GB class GPU is a reasonable starting point for validation. Peak VRAM is unmeasured. Disable orbit video for the first inference check. Review the bootstrap output for PyTorch/CUDA toolkit mismatches, missing nvcc or dependency conflicts before starting the server.
- For GitHub or Hub authorization failures, check both the credential's repository access and the notebook's secret permissions. If startup or tunnel creation fails, inspect the path printed for gradio.log. Stop any earlier launcher process with cell 11 and use a fresh port if needed.
- The original notebooks contain successful startup evidence. The release launcher passed static and synthetic checks. Live Colab startup, modern runtime dependency resolution, inference and exact checkpoint tensor compatibility still require a GPU run. The [approved research preview](../assets/showcase/README.md) shows research outputs. No UI screenshot is included.

## Hugging Face Spaces compatibility report

Colab and Gradio are the primary demo. A Space is optional and deferred. A dedicated GPU Docker Space could keep the current app and bootstrap with a compatible CUDA image, writable model cache and optional secret configuration. Persistent storage, start-up latency, cost and dedicated GPU memory need verification before deployment.

- The existing app is pinned to Gradio 3.41.2 with the corresponding FastAPI, Starlette and Pydantic dependencies. Verify host compatibility before selecting a Spaces SDK and version.
- Dedicated CUDA hosting needs compatible PyTorch, CUDA toolkit, Ninja/build toolchain and nvdiffrast. Native extension and GPU-dependent preprocessing checks need a GPU validation run. Existing code lazily loads official model assets and then applies a selected reconstruction overlay. Keep Hub model identity and cache paths explicit.
- ZeroGPU uses the Gradio SDK and dynamic allocation. The existing long-lived GPU model and background job worker would need to be validated against request-scoped GPU allocation. The Gradio 3.41.2 stack, native extension build and GPU lifecycle prevent treating ZeroGPU as a drop-in deployment. Dedicated GPU memory, first-request warm-up and per-request latency are unmeasured. [ZeroGPU documentation](https://huggingface.co/docs/hub/spaces-zerogpu)
- Dedicated GPU pricing is hourly and depends on the selected accelerator. Static HTML Spaces can present an approved comparison gallery without GPU execution. [Spaces overview](https://huggingface.co/docs/hub/spaces-overview) · [Hardware pricing](https://huggingface.co/pricing)

A static showcase can pair one permitted input per test object with pre/post renders, optional orbit video or a lightweight GLB, and a caption identifying the exact model and evaluation condition. A [paired research preview](../assets/showcase/README.md) is available. Deployment and GPU execution remain unverified.


The [Colab GPU smoke notebook](../notebooks/06_demo/instantmesh_colab_gpu_smoke.ipynb) runs pretrained and I1 once each through the existing service. It accepts optional load-only checks for I2–I4, uses an authorized demo checkout and checkpoints, and records runtime and output verification.
