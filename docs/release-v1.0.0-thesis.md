# BaliMask3D thesis research release v1.0.0-thesis

This version publishes the approved source and research artifacts for Birhasani Raka Abiansyah's undergraduate thesis, *Optimisasi Mesh pada Model Single-View 3D Reconstruction Berbasis Deep Learning untuk Objek Topeng Bali*.

## Included

- Curated research notebooks, configuration, source scripts and the preserved InstantMesh Gradio application overlay.
- Public TripoSR T1-T4 and InstantMesh I1-I4 model repositories. InstantMesh I4 TMD is the evaluated checkpoint; I4 Combined remains a separate alternative.
- The BaliMask3D rendered training dataset, with 27 objects, 36 views per object and the 21/3/3 object split.
- Selected baseline and fine-tuned reconstruction meshes, available post-optimization pairs, manifests and original evaluation tables.
- Single-image inference, Gradio launch and standalone mesh post-optimization Colab notebooks.

## Validation status

Static checks cover notebook JSON and code cells, selected Python syntax, configuration and manifest consistency, public link targets, checkpoint SHA256 metadata, and anonymous Hub metadata access. No large model or dataset payload was downloaded during final verification.

This release has not passed current end-to-end GPU validation. Full model tensor loading, GPU inference, current Colab dependency resolution, complete post-optimization runtime, and Wonder3D end-to-end mesh reconstruction remain unverified. The recorded values are archived research outputs, not claims that the experiments have been independently rerun.

## Important limitations

- Exact TripoSR checkpoint-to-final-table mapping is unresolved.
- Forty-eight calibrated InstantMesh I1-I4 evaluation inputs were not located; no other protocol artifacts were substituted.
- Calibrated, alignment-audit and training-template results have different scopes and metric details. Some evaluation and refinement use ground-truth alignment or references.
- All alignment-audit template-stage records used the missing-template copy fallback; a separate training-template experiment recorded successful guidance.
- Three material references point to unavailable source texture files. Mesh topology and UV/material data may change during optimization.
- Mask 11 retains the recorded camera radius 1.2 and its observed RGB versus depth/normal pose-target discrepancy.
- The historical I4 variation checkpoint was not found. Wonder3D's end-to-end mesh result path remains incompletely validated.

See the [research audit](research-audit.md), [evaluation protocols](evaluation_protocols.md), [checkpoint guide](checkpoints.md), and [redistribution terms](redistribution.md) before interpreting or extending the results.
