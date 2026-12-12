# Third-party notices

- TripoSR is by Tripo AI and Stability AI. The upstream repository states MIT for its code and pretrained models. [Official repository](https://github.com/VAST-AI-Research/TripoSR)
- InstantMesh is by TencentARC and collaborators. The locally inspected application fork preserves its Apache-2.0 license file. Review inherited notices before redistributing forked code or checkpoint material. [Official repository](https://github.com/TencentARC/InstantMesh)
- Wonder3D is by Xiaoxiao Long and collaborators. Review upstream terms for each code and weight component used by the notebook. [Official repository](https://github.com/xxlong0/Wonder3D)
- InstantMesh calls Zero123++ and uses NVIDIA nvdiffrast for rendering. Confirm the terms for the selected model revision and native package before bundling either. [Zero123++ v1.2](https://huggingface.co/sudo-ai/zero123plus-v1.2) · [nvdiffrast](https://github.com/NVlabs/nvdiffrast)
- Blender is used for camera-controlled dataset and evaluation rendering. [Blender license information](https://www.blender.org/about/license/)

The author has authorized public release of the approved research code, derived checkpoints, rendered dataset and selected reconstruction results. The original BaliMask3D source objects remain under CC BY 4.0 with attribution as noted above. No blanket license is asserted for the mixed repository or for thesis-derived assets.

The [redistribution review](docs/redistribution.md) records separate upstream code, weight and research-asset terms and the scope of the author's public release authorization.

The [InstantMesh demo overlay](demo/instantmesh/) is the research application layered on TencentARC's InstantMesh. The research fork adds the Gradio workflow, checkpoint registry, compatibility loader and export service. The directory retains the [upstream license](demo/instantmesh/LICENSE) and file-level notices. See the [demo guide](docs/demo.md) for locally supplied components.

The restored Wonder3D research notebook contains local setup and compatibility instructions for the upstream checkout. Consult the [current source license](https://github.com/xxlong0/Wonder3D/blob/main/LICENSE) and [v1.0 model card](https://huggingface.co/flamehaze1115/wonder3d-v1.0) separately.

The selected normalized training meshes and rendered previews are derived from BaliMask3D by I Nyoman Tri Anindia Putra, Anny Yuniarti and Hadziq Fabroyir. The [official dataset](https://doi.org/10.6084/m9.figshare.28730099) is available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
