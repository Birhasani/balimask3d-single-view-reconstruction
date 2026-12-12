# Redistribution review

| Artifact | Evidence and disposition |
| --- | --- |
| TripoSR upstream | The publisher expressly grants MIT terms for source and pretrained weights. Preserve the copyright and license notice when conveying either. [Publisher release](https://stability.ai/news-updates/triposr-3d-generation) · [Official weight card](https://huggingface.co/stabilityai/TripoSR) |
| InstantMesh upstream | The code license and official weight card both state Apache-2.0. Preserve license and applicable notices and identify modifications if conveying the fork. Fork publication clearance remains a separate item. [Code license](https://github.com/TencentARC/InstantMesh/blob/main/LICENSE) · [Official weight card](https://huggingface.co/TencentARC/InstantMesh) |
| Wonder3D | The upstream project and official v1.0 card state AGPL-3.0. Covered redistribution and modified network use carry corresponding-source obligations. The experiment also references a third-party checkpoint mirror. Its equivalence and applicable notices remain unresolved. Keep the Wonder3D notebook out of the initial source allowlist until its bundled patches are reviewed. [Upstream project](https://github.com/xxlong0/Wonder3D) · [Official weight card](https://huggingface.co/flamehaze1115/wonder3d-v1.0) |
| Zero123++ | The source and standalone custom pipeline state Apache-2.0. The v1.2 checkpoint card has no explicit license badge in the reviewed record. Weight redistribution remains unresolved. Use the upstream download in the experiment environment. [Source license](https://github.com/SUDO-AI-3D/zero123plus/blob/main/LICENSE) · [Pipeline card](https://huggingface.co/sudo-ai/zero123plus-pipeline) · [v1.2 checkpoint card](https://huggingface.co/sudo-ai/zero123plus-v1.2) |
| DINO | The research source and the `facebook/dino-vitb16` weights used by InstantMesh state Apache-2.0. Preserve applicable notices if conveying either. [DINO source license](https://github.com/facebookresearch/dino/blob/main/LICENSE) · [ViT-B/16 weight card](https://huggingface.co/facebook/dino-vitb16) |
| BaliMask3D and derivatives | Dataset, masks, textures, camera assets bundled with dataset files, model checkpoints, templates, sample renders, videos and visualizations remain excluded while permission is unresolved. Published upstream model licenses do not clear those artifacts. |
| Research source and aggregate tables | The technical allowlist covers source-only files and aggregate numeric results. Obtain confirmation that the thesis author may share those materials in a private repository and confirm acknowledgments. The demo fork stays in the private local snapshot. No repository-wide license has been assigned. |

## Questions for the supervisors or dataset owners

1. May the author share the thesis notebooks, scripts and aggregate result tables with named private GitHub collaborators? Which acknowledgments or institutional notices are required?
2. Who controls distribution of the scans, textures and derivative renders? Which specific assets may be shared privately or publicly, and under what terms?
3. May T1–T4 and I1–I4 checkpoints trained on BaliMask3D be shared through a private Hub repository? Does the same permission cover the separate I4 combined checkpoint?
4. Who supplied the template meshes, how were they constructed, and may any template or template-derived visual be distributed?
5. Can the original calibrated-render producer, the exact Wonder3D mirror revision and terms, and the intended Gradio I4 file or mapping be supplied?
