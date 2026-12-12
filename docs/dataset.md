# BaliMask3D dataset

The source split metadata has 972 rows and 27 distinct object IDs. Every object has 36 unique view IDs and a single split assignment. Test objects are 1, 4 and 21. Validation objects are 2, 3 and 5. The [complete split](../configs/object_split.json) contains opaque IDs and partition membership.

Use a working copy of the dataset supplied through an authorized access channel. The notebooks expect normalized meshes plus RGB, masks, depth and normals, camera JSON and per-view metadata. Several historical notebooks expect the layout `Dataset/BaliMask3D` below the workspace. Build that layout in a writable workspace and rewrite input manifests to refer to the corresponding local assets. The object split JSON provides membership for validating reconstructed metadata.

Use the authors' [official Figshare dataset](https://doi.org/10.6084/m9.figshare.28730099) under CC BY 4.0 for the source data. The [data descriptor](https://doi.org/10.1038/s41597-025-05505-8) describes the publisher's preprocessing. The thesis-specific render bundle has no separate Hub mirror. Regenerate it using the [preprocessing notebooks](../notebooks/01_dataset_preparation/). The split check verifies metadata assignments. Asset equality and near-duplicate geometry across IDs require a separate audit.

The [camera settings](../configs/rendering.json) record notebook defaults and the selected object-level camera metadata checked against those settings. Set `BALIMASK3D_BLENDER` to the appropriate Blender executable when running the original Blender/WSL workflow.

For object 11, both saved RGB and depth/normal camera metadata report radius 1.2. The RGB notebook passes a global radius of 3.0, so rerunning its defaults would fail to reproduce this object's saved cameras. Match the saved camera metadata when reproducing that render. Object 1 uses radius 3.0 in both files.

All 972 split rows were checked. The 36 rows for training mask 11 record radius 1.2 and the 936 rows for the other 26 masks record 3.0. Mask 11's RGB and depth/normal camera JSONs each confirm all 36 views at 1.2. The rendering configuration was preserved.

The [saved camera JSONs](../configs/cameras/) contain the RGB and depth/normal camera records for each object. The three [selected training templates](../assets/templates/README.md) come from the normalized meshes used by the template-guided run.
