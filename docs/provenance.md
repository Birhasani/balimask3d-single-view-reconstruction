# BaliMask3D source preparation evidence

The research repository carries aggregate result CSVs copied from the existing calibrated and staged post-optimization output folders. The source search included notebook execution outputs, scenario prediction manifests, split/camera metadata and the associated thesis slides. Curated notebooks retain computation cells and clear stored outputs. Two source syntax issues were repaired in the release copies (TripoSR path assignment and texture-bake message strings). Runtime directories were made configurable and destructive clone-reset shell commands were disabled.

The depth/normal research notebook preserved in this repository is the export with its full batch switch turned off. The executed source copy has the same implementation with that switch turned on. The RGB export and the executed dataset notebook have identical code-cell sequences.

The defense slide comparison was identified by matching all four rounded Wonder3D geometry values (CD, UHD, F-score and thickness error) to the alignment-audit final-stage aggregate. This does not identify the full thesis manuscript or prove that every slide value used the same output revision.
