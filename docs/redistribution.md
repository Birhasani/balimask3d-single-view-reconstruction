# Redistribution scope and third-party terms

The author has authorized public release of the approved thesis research artifacts. That permission covers the author's source, derived checkpoints, rendered derivative, selected research outputs and documentation in the five linked repositories. It does not replace upstream terms for third-party code, weights or source data. No single license is asserted for this mixed repository or its combined assets.

| Component | Reviewed terms and release handling |
| --- | --- |
| TripoSR code and official model | Upstream states MIT for code and pretrained weights. The fine-tuned T1–T4 artifacts are author-approved for public release. Preserve upstream notices and obtain official pretrained assets from their publisher. The model card identifies checkpoint and result-lineage limitations. |
| InstantMesh code and official model | Upstream source and official weight card state Apache-2.0. The preserved app overlay includes upstream license/notices and identifies the research changes. Author-approved I1–I4 derived checkpoints are public; official base weights are fetched from upstream and are not bundled. |
| Wonder3D | The inspected upstream source is MIT; the official v1.0 model card declares AGPL-3.0. No Wonder3D weights or upstream source snapshot are bundled. The notebook directs users to upstream components under their own terms. Research outputs are included only within the author's approved research-artifact scope; users remain responsible for applicable upstream terms when reproducing inference. |
| Zero123++ | Source and standalone pipeline state Apache-2.0; the reviewed v1.2 checkpoint card did not provide an explicit license badge. Its weights and local pipeline are not included. Fetch from the publisher and review current terms before use. |
| DINO | The source and `facebook/dino-vitb16` model card state Apache-2.0. Neither weights nor an upstream source copy is bundled. |
| BaliMask3D original objects | CC BY 4.0, credited to I Nyoman Tri Anindia Putra, Anny Yuniarti and Hadziq Fabroyir, with the [official Figshare DOI](https://doi.org/10.6084/m9.figshare.28730099). Derived render cards retain attribution and distinguish the thesis contribution. |
| Derived dataset, templates and results | Public distribution of the selected author's derivatives is authorized. The original-data attribution is retained. Missing material references and evaluation limitations are described in the respective cards and manifests. No additional blanket license is assigned to thesis-derived assets. |
| Blender, PyTorch and other dependencies | Not bundled as a single environment. Install from the respective upstream channels and comply with their licenses/notices. Requirements are split by workflow. |

No official pretrained checkpoints, Zero123++ weights, Wonder3D weights, model caches or raw third-party source archives are included in the Hugging Face releases. Retain all file-level upstream notices when copying the repository or its InstantMesh overlay. Consult [third-party notices](../THIRD_PARTY_NOTICES.md) and upstream terms before redistribution of a modified bundle.
