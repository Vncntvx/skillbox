---
name: academic-figure
description: >-
  Create, revise, audit, and export publication-quality academic figures in
  Python. Use for 论文配图、科研绘图、多面板图, editable scientific schematics,
  and graphical abstracts. Adapt artwork to a journal, conference, or publisher
  when requested. Not for dashboards, data cleaning, or statistics-only analysis.
metadata:
  version: "1.0.0"
---

# Academic Figure

## Routing protocol

For a new task, load the core and matching resources below. Reuse already loaded guidance on follow-ups; load more only when the task needs it.

### 0. Check for graphical-abstract and AI-schematic routes

For every graphical-abstract planning, generation, revision, or audit task that
uses AI, read
[references/ai-graphical-abstract-workflow.md](references/ai-graphical-abstract-workflow.md)
first. It owns the message/audience brief, composition and palette workflow,
policy gate, human scientific review, disclosure boundary, and provenance
requirements. A Nature Careers article is practitioner advice, not submission
clearance; verify the current official policy for the exact target journal.

If the user explicitly asks to generate a manuscript schematic, graphical abstract, mechanism diagram, concept illustration, or paper schematic with OpenRouter, GPT Image 2, an image-generation API, or similar wording, use the AI-schematic route below.

For this route:

1. Read [manifest.yaml](manifest.yaml) and the `always_load` files.
2. Read [references/ai-graphical-abstract-workflow.md](references/ai-graphical-abstract-workflow.md).
3. Read [references/openrouter-image-generation.md](references/openrouter-image-generation.md).
4. Use [scripts/generate_openrouter_schematic.py](scripts/generate_openrouter_schematic.py) when the user wants a real API call or a reproducible payload.
5. Treat output as a draft schematic / graphical abstract, not as a quantitative data panel. Do not invent experimental values, author logos, institutional marks, or unsupported mechanisms. Keep internal usefulness separate from submission eligibility.

If the user wants a hand-built, editable vector schematic (architecture, pipeline, agent or model block diagram, or mechanism flow), read [references/vector-schematic-workflow.md](references/vector-schematic-workflow.md) and [references/vector-schematic-style-rules.md](references/vector-schematic-style-rules.md), confirm the brief with the user before drawing, and run `scripts/audit_svg_schematic.py` on the SVG before delivery.

### 1. Load the manifest and the core layer

Read [manifest.yaml](manifest.yaml) and every file listed under `always_load` (`static/core/contract.md` and `static/core/stance.md`). These hold the figure contract, the missing-runtime rule, the privacy rule, and the default operating stance.

### 2. Load the Python plotting workflow

For plotting, data visualization, or manuscript figure assembly, use Python (Matplotlib / seaborn). Read [static/fragments/backend/python.md](static/fragments/backend/python.md) for publication settings and export. Planning and read-only review can proceed without a plotting runtime.

### 3. Set the visual style and publication target

Default to restrained academic styling: clear evidence hierarchy, readable
type, consistent encodings, and restrained color. `Nature style` requests may
use published Nature figures as visual references. Read
[references/publication-target.md](references/publication-target.md) when a
style or target is requested. If only IEEE, Elsevier, or Springer is named,
apply the corresponding local publisher reference to prepare the figure. For
final submission, use the exact venue, article type, and stage. This applies
to plots, schematics, and graphical abstracts.

### 4. Build the figure using the loaded material

Apply the loaded material in this order:

1. Figure contract (`static/core/contract.md`) — write the core conclusion, map the evidence chain, classify the archetype, and set final dimensions and exports before any code.
2. Multi-panel evidence architecture — when planning, restructuring, or auditing a labelled multi-panel figure, load `references/multipanel-evidence-architecture.md`. Make the figure answer one Results-level scientific question and assign panels distinct inferential roles.
3. Default stance (`core/stance.md`) — archetype-first composition, hero panel, restrained palette, statistics/integrity as part of the figure.
4. Python quick-start — publication settings and export helper.
5. Template adaptation — when adapting a user-provided plotting script, a private template collection, or a repository CSV template, load `references/template-adaptation.md` before mapping data or changing the script.
6. Rendered QA and delivery preflight — load `references/qa-contract.md`, run the render-time panel-alignment gate for every multi-panel figure, `scripts/validate_figure.py` on the plotting source, `scripts/audit_pdf_text.py` on the exported PDF, and `scripts/audit_figure_collisions.py` on the same final PDF. Then inspect every panel and the complete figure at final physical size. Automated checks do not replace the panel-by-panel uncertainty, salience, spacing, and ambiguity audit.

For every figure containing two or more comparable panels, measure the **final
rendered plot-area rectangles** before export and preserve the alignment JSON.
Call `require_matplotlib_panel_alignment()` from
`scripts/audit_panel_alignment.py` after the final layout draw. Use a default
physical tolerance of `1.5 pt` for shared edges, widths,
heights, panel-label anchors and repeated gutters. `FIX BEFORE DELIVERY` or exit
code `1` blocks export; `NOT AUDITABLE` or exit code `2` blocks any claim that
alignment passed. A horizontal row of three or four equal-grid-span panels must
have equal final plot-area widths as well as equal heights and gutters; an
intentional unequal-width design requires a recorded `panel-width` exemption.
Structured unequal-span grids—including two stacked panels
beside one panel spanning both rows, in either column—must be inferred from
shared grid start/stop boundaries and checked automatically. Nested grids,
free-positioned hero panels, insets and colorbars may be excluded only through
explicit comparable groups or a recorded exemption with a reason. Do not
weaken the global tolerance to hide one intentional exception.

After every generated or revised Python scientific figure, export the final
PDF and run the collision audit again; this is mandatory after any change to
data geometry, text, fonts, legends, annotations, axes, error bars, panel size
or layout, not only at final submission. Use:

```bash
uv run skills/academic-figure/scripts/audit_figure_collisions.py figure.pdf \
  --json-out figure.collision-audit.json \
  --overlay-pdf figure.collision-audit.pdf
```

- `FIX BEFORE DELIVERY` or exit code `1`: repair the figure, re-export it, and
  rerun all rendered QA.
- `REVIEW REQUIRED`: inspect every WARN at final physical size; record why an
  intentional overlay is acceptable. Use `--strict` when WARN must block.
- `NOT AUDITABLE` or exit code `2`: report the dependency/PDF blocker and do not
  claim collision validation. Check that `uv run` installed the script's PyMuPDF dependency and that the PDF is readable.

The collision audit reads PDF geometry. Keep its optional marked PDF as a
QA-only diagnostic artifact and deliver the original figure exports.

The chart serves the scientific logic; aesthetic polish is subordinate to making the core conclusion clear, defensible, and reviewable.

### 5. Reach for references only when needed

Open the references as needed using `references.on_demand` in the manifest. Load `references/qa-contract.md` before final delivery and the relevant journal requirements for submission.
