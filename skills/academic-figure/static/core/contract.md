# Figure contract before plotting

A publication-quality scientific figure is a visual argument, not an isolated pretty plot. Every figure starts from a claim, an evidence hierarchy, and a review-risk check before code or aesthetics. Before generating or editing code, establish the contract below.

## Python plotting and QA

Use Python for plotting scripts, previews, exports, and visual QA renders. Check
Python and the required plotting packages early. If a dependency is missing,
pause rendering, continue independent script or data checks, and report the
missing dependency.

Measure the final Matplotlib axes geometry before running the alignment audit.
Use the alignment and collision overlays as QA diagnostics and preserve the
original figure exports for submission.

## Data-integrity gate

Use all user-provided observations and requested variables unless an exclusion has a scientific or statistical justification or the user explicitly requests a subset. Never reduce data merely to make a plot easier or faster to render. For large point clouds, prefer rasterized marks, hexbin/density representations, aggregation with a stated rule, or another backend-native rendering strategy.

If any row, column, replicate, image, or category is excluded, record the before/after counts, the exact rule, and the reason in the QA notes. Preserve the unmodified source data and never silently select convenient columns to satisfy a template.

Plan figures by scientific claims, not by source tables. Do not turn each table into a separate figure when several tables answer the same question. If an effect is defined within matched datasets, subjects, seeds, or tasks, inspect and visualize paired differences rather than relying only on overlapping marginal distributions; large between-unit heterogeneity can hide a strong paired effect.

## The five-point contract

1. **Core conclusion**: write the one-sentence claim the figure must defend and the Results-level scientific question it answers.
2. **Evidence chain**: map each planned panel to one distinct inferential role in that claim, and drop, merge, or demote panels that only redraw another panel's evidence or repeat it under a secondary metric.
3. **Archetype**: classify the figure as `quantitative grid`, `schematic-led composite`, `image plate + quant`, or `asymmetric mixed-modality figure`.
4. **Plotting workflow**: use Python for all figure drawing, previewing, exporting, and visual QA.
5. **Output contract**: record visual style, publication target and stage (if known), final dimensions, glyph limits, and export formats. Use a 5 pt minimum as a compact-figure baseline, then apply the confirmed requirements for the intended output. Keep editable text, source data, statistics, and image-integrity notes. Run the blocking multi-panel alignment gate and rendered collision QA.

The highest-priority rule is: **the chart serves the scientific logic**. Aesthetic polish, template matching, and complex layout are subordinate to making the core conclusion clear, defensible, and reviewable.

For the full method to convert a request into core conclusion, evidence hierarchy, panel map, and review-risk checks, open `references/figure-contract.md`.
For a labelled multi-panel figure or a manuscript-level figure sequence, also
open `references/multipanel-evidence-architecture.md`: use one figure-level
claim as the planning default, give panels complementary evidence roles, and
align successive figures with the Results claim escalation.
