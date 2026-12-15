# Springer Journal Artwork

Use this baseline for Springer journals based on the recurring *Artwork and
Illustrations Guidelines* in Springer journal author pages. Nature Portfolio
titles have their own references. For Springer books, proceedings, or a named
journal, use the corresponding template and author instructions.

## Publisher Guidance

| Item | Working specification |
|---|---|
| Width and height | The standard large-page guidance lists 84 mm for a column in a two-column layout or 174 mm for the full single-column text area. Maximum height is 234 mm. For small-page journals it lists 119 mm width and 195 mm maximum height. Use the actual journal column width when known. |
| Typography | Prefer Helvetica or Arial and keep lettering consistent at the final size, typically 8–12 pt. Do not include titles or captions in the artwork. |
| Vector and raster files | EPS is preferred for vector artwork; embed fonts. Use TIFF for halftones. The common guide also accepts MS Office files. Use PDF for submission only if the target journal accepts it as figure artwork. |
| Line art | For unshaded black-and-white line art, use lines at least 0.1 mm (about 0.3 pt) wide. Scanned or bitmap line art requires at least 1200 dpi at final size. |
| Halftones and photographs | At least 300 dpi at final size. Use a scale bar for magnified photographs. |
| Combination artwork | At least 600 dpi at final size for raster artwork combining halftones and line art, such as a photograph with extensive lettering. |
| Color and accessibility | Submit color artwork as RGB, 8 bits per channel. Use patterns or other visual cues alongside or instead of color, and keep lettering contrast at 4.5:1 or higher. Check grayscale legibility if printed in black and white. |

For example, the [*PhotoniX* Perspective instructions](https://link.springer.com/journal/43074/submission-guidelines/perspective)
explicitly accept PDF figures and recommend PDF for vector figures where possible.

For raster output, calculate the minimum pixels per axis as
`ceil(size_mm * dpi / 25.4)`. For example, 174 × 100 mm at 600 dpi needs at
least 4111 × 2363 px. Check embedded rasters at their final placed size too;
pure vector artwork has no raster DPI.

## Working Defaults For Engineering Figures

Pick a provisional layout width from the table if the journal is unspecified.
Retain an editable master so a later column or lettering change can be rendered
at the correct physical size.

At the intended publication size, start with 10 pt axis labels, 9 pt ticks
and legends, 11 pt bold lowercase panel letters, 0.8 pt axes, and
1.2–1.5 pt data curves. Use a white plot background by default. Anchor
bare panel letters (`a`, `b`, `c`) consistently at the upper left in reading
order; leave enough room for lettering without fixing a panel gap. These
are working defaults, not Springer requirements. A short in-figure content
label such as `Input` or `Ground truth` can help readers identify panels
without duplicating a title or caption. Share a legend only when its visual
encodings have the same meaning across panels; align axes and use comparable
scales where panels are meant for direct comparison.

## Captions And Submission Files

Number figures with Arabic numerals and cite them in consecutive order.
Identify panels with lowercase letters. Follow the journal or template for
the exact in-text citation style, panel typography, and caption placement.

Keep the caption in the manuscript text, not the artwork file. Begin with
bold `Fig.` and the bold number, with no punctuation after the number or
at the end of the caption. Describe the panels and explain relevant
symbols, abbreviations, and statistical markings using the actual study
details. For example:

> **Fig. 2** Model performance by training epoch. **a** Accuracy. **b** Loss

Use file names such as `Fig1.eps`. The common guidance places figures in
the manuscript body and allows large files to be submitted separately when
the manuscript size causes upload problems. Check the target journal for
whether to upload a multi-panel figure assembled or as individual panels.

Sources for the recurring template, checked 2026-12-15 (the artwork
section of each author guide):

- [Springer, *Applied Intelligence* submission guidelines](https://link.springer.com/journal/10489/submission-guidelines)
- [Springer, *Multimedia Tools and Applications* submission guidelines](https://link.springer.com/journal/11042/submission-guidelines)
- [Springer, *Journal of Real-Time Image Processing* submission guidelines](https://link.springer.com/journal/11554/submission-guidelines)
- [Springer, *Acta Biotheoretica* submission guidelines](https://link.springer.com/journal/10441/submission-guidelines)
- [Springer, *Mathematical Geosciences* submission guidelines](https://link.springer.com/journal/11004/submission-guidelines)
