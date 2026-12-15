# Visual Style and Publication Target

Record the visual style separately from the publication target in the figure
contract. The same editable figure can use a Nature-inspired composition and
be exported for another journal or conference.

## Visual Style

- **Academic default**: prioritize the scientific claim, readable typography,
  accessible color, aligned panels, and legible labels at the intended size.
  Choose dimensions from the document or user brief. In the absence of either,
  choose and record a provisional size and an editable export format.
- **Nature-inspired**: use [published figure examples](nature-2026-observations.md)
  for palette, hierarchy, and composition. Use the `NMI pastel` palette in
  [api.md](api.md) when related series benefit from muted color families.
- **Publisher, venue, or user reference**: adopt the visual conventions the
  user identifies, such as a caption format, typeface, or panel label style.
  For a named venue, use the conventions in its official author instructions.

## Submission Requirements

If the user specifies only a publisher, load the matching local reference below
and use its working widths, typography, artwork categories, and export settings
directly. Record the publisher and any layout assumption in the figure contract.
If the user has not picked a column width, choose the reference width that fits
the figure and keep the master editable. A local reference is sufficient for
publisher-level preparation.

For a submission package, identify the exact journal or conference, article
type, and stage (initial review, revision, or production). Apply its author
guide, template, or instructions specific to the manuscript. The narrower
instructions take precedence. Record any unverified rule in the QA notes.

Bundled references for common targets:

| Target | Reference |
|---|---|
| *Nature* | [Figure requirements](nature-article-requirements.md) |
| *Nature Machine Intelligence* | [Journal requirements](shared/journal-formats/nature-machine-intelligence.md) |
| *Nature Communications* | [Journal requirements](shared/journal-formats/nat-comms.md) |

Local publisher references:

| Publisher | Reference |
|---|---|
| IEEE | [IEEE graphics](publishers/ieee.md) |
| Elsevier | [Elsevier artwork](publishers/elsevier.md) |
| Springer | [Springer journal artwork](publishers/springer.md) |

For other venues, use the official author guide, template, or instructions
provided for the submission. Record the source, stage, final width and height,
typography, panel labels, caption requirements, accepted file types, raster
resolution by artwork type, and any source-data or image-integrity requirements
that apply. For AI-assisted work, check the exact venue's policy before making
any submission claim.

Render the editable master at the intended physical size. Set the raster DPI
by artwork type and pass it to the Python export helper when creating the
delivery file. Use the intended glyph minimum in the PDF/SVG audits. After any
change in venue or dimensions, rerun visual QA and measure the actual export.
