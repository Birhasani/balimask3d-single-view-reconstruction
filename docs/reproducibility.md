# Reproducibility

Use Jupyter with a dedicated environment for each model family. Consult setup cells for versioned installs and upstream checkouts. Model code, configuration and package revisions without explicit pins remain unresolved. Historical setup cells may install or modify packages, clone upstream projects and write generated scripts. Review them before execution and use a disposable environment.

- InstantMesh research notebooks record the [verified partial pins](../requirements/instantmesh-notebook-pins.txt). The Gradio snapshot has a [separate requirements file](../requirements/instantmesh-demo.txt) and a Python 3.12 Colab bootstrap.
- TripoSR and Wonder3D dependencies remain in their respective baseline and fine-tuning notebooks. Use separate GPU environments. Wonder3D uses distinct diffusion and mesh reconstruction stages.
- Rendering requires Blender in the environment described by the notebook. Evaluation has a separate [Python dependency list](../requirements/evaluation.txt).

Set `BALIMASK3D_WORKSPACE` before starting the notebook kernel. For your own Colab Drive, set `BALIMASK3D_MOUNT_DRIVE=1` and point the workspace at a writable directory in your mount. Upload notebooks into Colab directly until a verified public repository URL exists. Historical remapping code and placeholders such as `/legacy-research` may require directed edits to import existing CSVs. Use portable copies of the inputs. Setup clone commands assume a clean workspace or require manual selection of an existing upstream checkout.

The evaluation notebook expects an oriented calibrated-render manifest and precomputed render metrics. Reconstruction of those render metrics from scratch remains pending. Static validation covers notebook structure, source syntax where parseable as Python, and compatibility checks without a model run.

For TripoSR, follow the [baseline notebook](../notebooks/02_baseline/triposr_pretrained.ipynb) up to its smoke inference cells. Prepare the upstream checkout and dependencies, set the input path and use the repository's mesh export. For Wonder3D, the original baseline notebook, held locally pending a provenance and redistribution review, sets up the multiview diffusion stage, followed by the NSR texture/geometry reconstruction workflow. The [recorded setup pins](../requirements/wonder3d-notebook-pins.txt) cover part of its isolated Python environment.

Use [the CSV remapper](../scripts/remap_manifest.py) for manifests with historical absolute path prefixes. Supply one or more `--map OLD_PREFIX LOCAL_DIRECTORY` pairs and a new output CSV path. Use the case and path prefix from your authorized input file. The script preserves non-path field values and refuses to overwrite a file.
