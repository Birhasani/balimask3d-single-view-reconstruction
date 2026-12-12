# Checkpoint verification

I1–I3 test manifests each name one combined-score checkpoint across 108 predictions. I4 names the TMD checkpoint across 108 predictions. For all four scenarios, the 12 calibrated evaluation rows each match the test manifest's `mesh_obj` exactly after normalizing path separators and removing the host mount prefix. This establishes the saved evaluation lineage. Numerical reproduction and tensor loading still require an inference test.

| I4 role | Exact filename | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| Recorded evaluation | `Salinan best_meshval_tmd_I4_topology_aware_max.pt` | 1514855748 | `560249fd9b52d49551f96d67d71fd8323313cfa092fc6b52a6f6934cdcda26a6` |
| Separate combined-score training artifact | `Salinan best_meshval_combined_I4_topology_aware_max.pt` | 1514858373 | `1e49f4d710db9eb31b1b307e3ab2ccb9001c04e9fb2df4072fb60e3a2293a2ce` |
| Identical copy in demo checkpoint directory | `best_meshval_combined_I4_topology_aware_max.pt` | 1514858373 | `1e49f4d710db9eb31b1b307e3ab2ccb9001c04e9fb2df4072fb60e3a2293a2ce` |
| Configured by Gradio, smoke CLI and both launcher notebooks | `best_meshval_combined_I4_variation.pt` | Unavailable | Unavailable |

The first two files belong to the `I4_topology_aware_max` scenario. The save rules minimize `meshval_tmd` and composite `meshval_score`, respectively. Both minima occur at epoch 2 in the saved history. Archive hashes differ and tensor identity is unverified. The I4 evaluation notebook prioritizes TMD with combined as a fallback, and the saved test CSV identifies TMD. The configured Gradio variant was absent from the inventory, targeted Drive checkpoint folders and local demo checkpoint directory. The topology-aware copy provides no verified alias to the missing basename or proof of actual web loading.

T1–T4 notebook execution outputs identify the combined-validation checkpoints. Each 108-row test prediction manifest pairs with all 12 calibrated rows on experiment, object, view and the last three prediction path components. The enclosing run directories differ and the scenario CSVs omit checkpoint IDs. Exact mesh identity and the final weight-to-table link remain unresolved. T1/T2 use autosweep manifests and T3/T4 use fixed manifests.

## Public Hugging Face downloads

The author-approved fine-tuned checkpoints are available from these public model repositories:

- TripoSR T1-T4: https://huggingface.co/Withmebear/balimask3d-triposr-finetuned
- InstantMesh I1-I4 plus the separate I4 combined alternative: https://huggingface.co/Withmebear/balimask3d-instantmesh-finetuned

Install the Hugging Face CLI and download only the required file. Public repositories do not require login. For example:

```powershell
hf download Withmebear/balimask3d-instantmesh-finetuned SHA256SUMS --repo-type model --local-dir .\model-download
hf download Withmebear/balimask3d-instantmesh-finetuned "checkpoints/I1/Salinan best_meshval_combined_I1_depthnormal.pt" --repo-type model --local-dir .\model-download
```

Use the exact `path_in_repo` values from each repository's `checkpoint_manifest.json`. From `.\model-download`, verify downloaded artifacts against `SHA256SUMS` (`sha256sum -c SHA256SUMS`, or compare with `Get-FileHash <downloaded-file> -Algorithm SHA256` on Windows). These repositories do not bundle official pretrained weights, source code, datasets, or caches. Public files can be accessed anonymously. Load each checkpoint with its matching scenario configuration and compatible upstream dependencies. Tensor loading and inference were not tested during this publication.

For TripoSR, the notebooks name T1-T4 as first-choice files, but the test manifests omit checkpoint IDs, so final table-to-weight lineage is not proven. For InstantMesh, I1-I3 test manifests name the corresponding checkpoint, and I4 names TMD. The I4 combined checkpoint is a separate validation-selected artifact and is not the evaluated I4 checkpoint. `best_meshval_combined_I4_variation.pt` remains unlocated and is not claimed to exist.

Use the matching scenario config and a restricted loader. [Colab smoke test](../notebooks/06_demo/instantmesh_colab_gpu_smoke.ipynb) | [Redistribution status](redistribution.md)

### Download one checkpoint

Run from the release checkout. Public downloads do not need a Hub token:

```bash
python scripts/download_checkpoint.py I1 --output-dir ./checkpoints
```

Use T1, T2, T3, T4, I1, I2, I3, I4-TMD or I4-Combined. The downloader uses the exact Hub path and checks the local byte count and SHA256 before returning it. Installation requires Python 3.11 or later and huggingface_hub. Official pretrained weights are resolved by the original model code. No I4-variation entry exists in the release registry.
