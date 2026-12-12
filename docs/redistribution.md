# Redistribution review

| Artifact | Evidence and disposition |
| --- | --- |
| TripoSR upstream | The publisher expressly grants MIT terms for source and pretrained weights. Preserve the copyright and license notice when conveying either. [Publisher release](https://stability.ai/news-updates/triposr-3d-generation) · [Official weight card](https://huggingface.co/stabilityai/TripoSR) |
| InstantMesh upstream | The code license and official weight card both state Apache-2.0. Preserve license and applicable notices and identify modifications if conveying the fork. Fork publication clearance remains a separate item. [Code license](https://github.com/TencentARC/InstantMesh/blob/main/LICENSE) · [Official weight card](https://huggingface.co/TencentARC/InstantMesh) |
| Wonder3D | Current upstream source declares MIT. The official v1.0 weight card declares AGPL-3.0. The historical research notebook retains its experiment instructions and local patches. Upstream source, model weights and the unverified historical mirror are not bundled. [Upstream license](https://github.com/xxlong0/Wonder3D/blob/main/LICENSE) |
| Zero123++ | The source and standalone custom pipeline state Apache-2.0. The v1.2 checkpoint card has no explicit license badge in the reviewed record. Weight redistribution remains unresolved. Use the upstream download in the experiment environment. [Source license](https://github.com/SUDO-AI-3D/zero123plus/blob/main/LICENSE) · [Pipeline card](https://huggingface.co/sudo-ai/zero123plus-pipeline) · [v1.2 checkpoint card](https://huggingface.co/sudo-ai/zero123plus-v1.2) |
| DINO | The research source and the `facebook/dino-vitb16` weights used by InstantMesh state Apache-2.0. Preserve applicable notices if conveying either. [DINO source license](https://github.com/facebookresearch/dino/blob/main/LICENSE) · [ViT-B/16 weight card](https://huggingface.co/facebook/dino-vitb16) |
| BaliMask3D and derivatives | The author explicitly confirmed private Hugging Face redistribution authorization on 2026-12-12 for the selected TripoSR T1-T4 and InstantMesh I1-I4 checkpoints, including the separate I4 combined alternative. This is private-scope permission, not a public license grant. No official pretrained weights are included. The dataset remains on official Figshare. The release includes the selected normalized training templates and a paired research preview with dataset attribution. Raw archives and textures are excluded. |
| Research source and aggregate tables | The author confirmed publication permission and requested private repositories. The InstantMesh demo overlay retains the Apache-2.0 license and existing file notices. Files with restrictive NVIDIA notices and the local Zero123++ pipeline are supplied by an authorized local checkout. |

## Questions for the supervisors or dataset owners

1. May the author share the thesis notebooks, scripts and aggregate result tables with named private GitHub collaborators? Which acknowledgments or institutional notices are required?
2. Who controls distribution of the scans, textures and derivative renders? Which specific assets may be shared privately or publicly, and under what terms?
3. Private Hub redistribution for T1-T4, I1-I4 and the separate I4 combined checkpoint was confirmed by the author on 2026-12-12. Before any public release, confirm whether permission extends to public sharing and identify any required attribution or license terms.
4. Who supplied the template meshes, how were they constructed, and may any template or template-derived visual be distributed?
5. Can the original calibrated-render producer, the exact Wonder3D mirror revision and terms, and the intended Gradio I4 file or mapping be supplied?
