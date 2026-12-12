# Evaluation results

The four CSV files preserve the numerical values from the original research exports.

- [Calibrated ranking](calibrated_render_geometry_ranking.csv) compares 11 experiments over 128 saved rows. Wonder3D has two evaluated objects and each other experiment has three.
- [Alignment-audit final](alignment_audit_final_stage.csv) and [alignment-audit pre/post](alignment_audit_prepost_wide.csv) cover six views of test mask 1. The Wonder3D defense-slide result belongs to this scope.
- [Training-template aggregate](template_guided_prepost_by_model.csv) is a separate 56-sample protocol over selected experiments. It has evidence of template guidance.

See [evaluation protocols](../docs/evaluation_protocols.md) for alignment, aggregation, metric definitions and ground-truth access, and the [research audit](../docs/research-audit.md) for limitations.
