# BaliMask3D dataset acquisition

## Option A: reproduce preprocessing from original objects

Download the original [BaliMask3D Figshare release](https://doi.org/10.6084/m9.figshare.28730099) by I Nyoman Tri Anindia Putra, Anny Yuniarti and Hadziq Fabroyir under CC BY 4.0. Use the [preprocessing notebooks](../notebooks/01_dataset_preparation/) in order to normalize meshes, render RGB and masks, render depth and normals, and build metadata. Set BALIMASK3D_BLENDER when running the Blender/WSL workflow. The published objects and their original completion preprocessing differ from the rendered inputs produced by Birhasani Raka Abiansyah for this thesis.

The historical RGB script defaults globally to radius 3.0. Reproducing the set requires the recorded override of 1.2 for training mask 11. Use the [saved camera metadata](../configs/cameras/) and [render settings](../configs/rendering.json).

## Option B: use the exact archived thesis inputs

The [BaliMask3D Rendered dataset](https://huggingface.co/datasets/Withmebear/balimask3d-rendered) preserves Renders_bali36_v1 and Meshes_norm_v2, plus the split CSVs, camera and depth metadata, normalized OBJ and MTL files, and available referenced textures. Both fine-tuned model families refer to this archive. It contains 27 masks and 972 views. The [object split](../configs/object_split.json) assigns 21, 3, and 3 objects to training, validation and test.

Install huggingface_hub in a publishing or data-download environment with Python 3.11 or later and download anonymously from the public dataset. Set HF_TOKEN only if using a gated copy. Run these commands from the GitHub release checkout:

```bash
# Complete dataset for the thesis training notebooks
python scripts/download_rendered_dataset.py --dest workspace/Dataset/BaliMask3D
# Test subset only
python scripts/download_rendered_dataset.py --split test --dest workspace/test-only/Dataset/BaliMask3D
# One object only
python scripts/download_rendered_dataset.py --object 11 --dest workspace/mask11/Dataset/BaliMask3D
```

Set BALIMASK3D_WORKSPACE to the parent of Dataset, such as workspace. For a non-default layout set the equivalent path in the notebook. The downloader resolves one Hub commit, verifies the selected bytes against the published SHA256 manifest, then writes both notebook CSV variants with local absolute paths and the original fields. Use separate destinations for different subsets. A test-only subset omits the training templates, prediction manifests and calibrated render result tables. For template-based reproduction, get the complete dataset or also retrieve masks 20, 23 and 26. See the [template notes](../assets/templates/README.md) and [evaluation protocols](evaluation_protocols.md).

The source views are 1024 x 1024 with 36 azimuths spaced 10 degrees apart at elevation 0 degrees. Both saved camera sets use radius 1.2 for mask 11, but their position and target differ by about 0.03746 normalized scene units in all 36 views. The release preserves both camera sets. Depth PNG and the floating EXR capture relative shader depth in place of metric depth. Read the per-view statistics and dataset card for the full conventions and validation notes.

Three saved material references for masks 1, 11 and 20 point to two texture filenames absent from the archived inventory. The material files and existing RGB captures are preserved. Fresh mesh texturing may require recovering those source textures.

The integrity audit found seven groups of byte-identical camera JSONs across objects or camera modalities. Those files retain their original lookup paths. The checked RGB, masks, depth and normal images contained no byte-identical files.
