# Plotting Template Adaptation

Use this reference when adapting a user-provided plotting script, a private template collection, or a repository CSV template. Treat the source as a structural or stylistic starting point; the figure contract and the user's data determine the final implementation.

## Choose the reuse level

Assign every candidate to one of four levels before editing it:

| Level | Use when | Allowed changes |
|---|---|---|
| Exact reuse | The Python template matches the scientific meaning, data shape, and transformations | Input path, labels, and output prefix only |
| Structural adaptation | Scientific meaning and dimensionality match, but field names or group labels differ | Explicit field mapping plus documented transform guards |
| Style-only inheritance | The plot family is useful but the data structure or statistic differs | Palette, typography, spacing, marker, legend, and annotation conventions only |
| Build anew | The candidate answers a different question or would require replacing its statistical logic | Do not force the template; implement the confirmed figure contract directly |

A script that renders its original demo values is still a starting point, not a production figure.

## Inspect before mapping

1. Read the supplied script or template and any accompanying figure the user provides.
2. State what the candidate actually displays: dimensionality, mark type, grouping, statistic, uncertainty, transforms, and annotations.
3. State what the requested panel must answer.
4. Reject structural reuse when those meanings differ. A 2D joint-density plot is not a reusable implementation of several 1D marginal densities, and a benchmark bar chart is not automatically a valid small-sample biological comparison.

## Map the data contract

Write an explicit mapping before changing code:

```text
template field -> user field -> role -> units -> allowed values
group field    -> user field -> category order
replicate unit -> source rows/images -> biological or technical
uncertainty    -> source field or calculation -> definition
```

Confirm ambiguous mappings with the user. Never choose convenient columns silently. Keep identifiers separate from measurements and preserve the requested category order unless a scientifically justified ordering is declared.

## Guard transformations

Check every inherited transformation against the new data:

- Log axes and logarithms require strictly positive values unless a declared signed-log or pseudocount method is scientifically justified.
- Ratios and normalized values require finite denominators and a defined zero-denominator policy.
- Square-root transforms require non-negative inputs.
- Min-max scaling requires non-constant finite ranges.
- Binning and density estimation require enough distinct observations; record bin or bandwidth choices.
- Correlation, PCA, clustering, and statistical annotations require explicit missing-value handling and an appropriate replicate unit.

If a guard fails, change the transformation only when the scientific meaning remains valid and record the change. Otherwise use style-only inheritance or build anew.

## Preserve data integrity

- Use all supplied observations and requested variables by default.
- Do not downsample for aesthetics or rendering speed. Use rasterization, hexbin/density marks, transparent points, aggregation with a stated rule, or backend-native large-data rendering.
- If the analysis requires filtering, record the exact predicate and before/after row, column, replicate, or image counts.
- When the user explicitly requests sampling, record the method, sample size, seed, and whether sampling changes any inferential claim.
- Never leave simulated values in a production deliverable. Isolate demos behind an explicit demo flag or a separate example file.

## Adapt without erasing provenance

Copy the candidate into the task workspace before editing. Preserve license and attribution notices in the working copy, but keep private local paths and template identifiers out of generated figures, legends, manuscript text, and user-facing reports.

Record the reuse level and source category in internal QA notes.

## Validate and deliver

1. Run the adapted Python script with representative real input.
2. Run `uv run scripts/validate_figure.py path/to/script.py`.
3. Run `uv run scripts/audit_pdf_text.py path/to/figure.pdf --min-pt 5` and `uv run scripts/audit_figure_collisions.py path/to/figure.pdf --json-out path/to/figure.collision-audit.json` on the final export.
4. Treat static and geometry validation as preflight only; fix collision FAIL findings and review every WARN, but do not infer statistical correctness or complete visual quality from a pass.
5. Inspect SVG/PDF text editability, raster resolution, clipping, ambiguous overlays, color accessibility, and readability at final physical size.
6. Include the field mapping, exclusions, transform changes, collision report, and remaining caveats in the QA notes.
