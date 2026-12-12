# Training templates used in the template-guided run

The saved selection maps target masks 1, 4 and 21 to training masks 26, 20 and 23 respectively. The [selection table](selected_training_templates.csv) retains the saved scores and uses relative paths. Copy the contents of this `Meshes_norm_v2` directory into the corresponding directory in your authorized dataset working copy. These are the original normalized OBJ geometry files used by the notebook. The material references are preserved in the OBJ files. Appearance workflows require the original materials and textures from the dataset working copy.

The source data is BaliMask3D by I Nyoman Tri Anindia Putra, Anny Yuniarti and Hadziq Fabroyir. These meshes are normalized derivatives of the source data. See the [dataset paper](https://doi.org/10.1038/s41597-025-05505-8), the [dataset repository](https://doi.org/10.6084/m9.figshare.28730099) and its [CC BY 4.0 terms](https://creativecommons.org/licenses/by/4.0/).

The separate alignment audit recorded a missing-template fallback. This package supplies the training templates from the template-guided run. See the [evaluation protocols](../../docs/evaluation_protocols.md).
