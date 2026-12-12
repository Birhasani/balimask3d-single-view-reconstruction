# Research integrity audit

| Metric | Calibrated evaluation implementation |
| --- | --- |
| Chamfer distance | Sum of the two directed means of Euclidean nearest-neighbor distance. Squared distances are exported separately as `cd_sq`. |
| UHD95 | Maximum of the two directed 95th percentiles. `hausdorff_max` separately takes the maximum of the directed maxima. |
| F-score | Harmonic mean of precision and recall using strict distance < 0.03 in the evaluation coordinate space. |
| Thickness ratio error | Absolute difference in min-axis/max-axis bounding-box extent ratios. The post-optimization notebook instead uses fixed Y extent / X extent. |
| Silhouette IoU | Imported calibrated field, with a fallback to `silhouette_iou_local`. Exact producer implementation is unresolved. |
| Depth MAE | Imports `depth_mae_intersection_si` first, then intersection and generic fallbacks. The producer's depth alignment and normalization are unresolved. |
| Normal cosine similarity | Prefers `normal_cosine_intersection` with mean and generic fallbacks. The exact normal-space and valid-pixel implementation remains unresolved. |

The calibrated geometry notebook requests 4,096 points per mesh. It tries trimesh surface sampling without passing a seed. Fallback vertex sampling uses Python's process-dependent `hash(sample_id)` and an offset of 17 for the ground truth. Its predictions undergo manifest-specified rotations, flips, scale and optional ground-truth bounding-box alignment. The post-optimization notebook also requests 4,096 points and uses trimesh surface sampling with its own fallback and seeding behavior. Compare stages computed together by the same protocol. The source definitions of CD and UHD95 agree across these two notebooks, while thickness and sampling differ.

The post-optimization notebook constructs a median thickness prior from training meshes. It ranks training templates using area, bounding-box aspect ratio, normalized width and normalized height from four mask views (000, 009, 018 and 027). Target descriptors come from test mask metadata, and optimization can align the prediction to ground-truth test bounds before subsequent stages. The evaluation-only read of test ground truth is distinct from these uses during optimization. Ground-truth texture-transfer experiments require independent reporting.

The object-level metadata has no repeated object across partitions. T1/T2 autosweep manifests use test outputs, so configuration selection and reported performance may share test data. Resolve which settings fed the calibrated table before treating it as an untouched holdout. I4 also has a checkpoint provenance mismatch between the scenario test manifest and the demo. Numeric results were retained verbatim. Final thesis table reconciliation, final post-optimization variant selection and renderer producer verification remain pending.


The thesis presentation labels UHD as unidirectional. The calibrated code computes the maximum of two directed 95th-percentile distances. The presentation corroborates the calibrated table's rounded I1 Depth MAE (0.2266) and normal cosine similarity (0.7288).

## Defense-slide post-optimization comparison

The [alignment-audit workflow](../notebooks/05_post_optimization/alignment_audit_post_optimization.ipynb) exports a [final-stage table](../results/alignment_audit_final_stage.csv) and a [pre/post comparison](../results/alignment_audit_prepost_wide.csv). Its Wonder3D row corroborates the four geometry values shown in the defense slides when rounded to four decimals. The underlying stage CSV contains 462 records covering 11 experiments, seven stages and six views of test mask 1. All 462 records mark the optional template as missing and retain the existing mesh at that stage. The notebook references a template OBJ whose provenance and redistribution are unresolved.

The audit applies manual orientation, test-ground-truth bounding-box center/scale and ICP against sampled test-ground-truth surfaces. Its final reporting pass requests 20,000 geometry samples, divides nearest-neighbor distances by the corresponding ground-truth diagonal, uses prediction-to-ground-truth P95 UHD, applies F-score threshold 0.02 and computes absolute Z/X thickness-ratio error. In this workflow the reported render quantities come from 256 px front projection of sampled surface points. Silhouette IoU uses mask intersection over union. Depth MAE uses finite overlapping pixels and divides by the ground-truth depth extent. The normal similarity is the mean clipped absolute dot product in the overlap. The same notebook supplies the pre and post tables under this alignment-audit protocol. Its numbers are not directly comparable to the calibrated baseline table, which uses a different sample count, normalization, UHD definition, F-score threshold, thickness definition and render inputs.

## Executed template behavior

The alignment-audit function checks for the configured `Assets/templates/balimask_template.obj`. The exact file is absent from the saved inventory. When unavailable, the function returns a copy of its aligned input and the status `template_missing_copy`. All 462 stage rows carry the same per-sample status, covering 66 samples. Each of the seven stage labels has 66 records and all ICP costs are present and finite. The run emitted the oriented raw mesh, cleanup, GT bbox/ICP alignment, the template-stage copy, symmetry, detail preservation and final smoothing. The template-stage label records a branch in the pipeline and no template blend took place. Why the file was unavailable to the original runtime remains unresolved.

The separate training-template run logged `template_template_guidance_ok=True` for all 56 samples at the template stage, and obtains training candidates from metadata and target descriptors. The two workflows have distinct inputs and output tables. The [protocol crosswalk](evaluation_protocols.md) records the sample scope and metric definitions.
