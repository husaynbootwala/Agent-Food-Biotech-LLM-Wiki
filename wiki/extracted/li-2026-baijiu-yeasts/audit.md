---
source: "li-2026-baijiu-yeasts"
raw_file: "07 Fengxiang Taibai Baijiu Fermentation.pdf"
extracted: 2026-10-25
pages_total: 18
pages_processed: 18
figures_mentioned: 7
figures_extracted: 7
tables_mentioned: 0
tables_extracted: 0
equations_mentioned: 0
equations_extracted: 0
references_listed: 44
references_extracted: 44
headings_total: 31
headings_in_fulltext: 31
text_poor_pages: []
open_gaps: 22
---

# Extraction audit — li-2026-baijiu-yeasts

Built with `tools/extract.py` (draft), then finished by hand: every draft marker resolved, every figure
read visually, text-layer artefacts corrected against 300 dpi renders.

## Extraction checker (`tools/extraction_check.py`)

- Errors: none after the fixes below.
- Hyphen warnings: the 21 hyphens the PDF cannot settle are exactly the hand decisions listed under
  "Line-break hyphens"; each was inspected and the extraction's choice confirmed.
- Paragraph warnings: 6 reported. One was a real break (p. 2 → p. 3, "three sterile glass beads (5 mm
  diameter)") and was joined with an inline page marker. The other five are front matter printed without
  final punctuation (author list, affiliations, received/accepted dates, keyword line) and the final
  Supporting Information line, which ends in a file name as printed.

## Tools

| Element | Tool | Notes |
|---|---|---|
| Page count, page profile, rendering | PyMuPDF 1.28.2 | 18 pages; every page rendered at 200 and 300 dpi (scratchpad only) |
| Body text, headings, captions, references | PyMuPDF text layer via `tools/extract.py` (two-column reading order, running text removed, hyphens decided against the document) | corrected by hand as listed below |
| Cross-check of words per page | Docling 2.140.0 (OCR off) | see "Docling cross-check" |
| Figures | embedded rasters exported losslessly by PyMuPDF; saved as PNG | each figure is one raster of about 2000 px width; read at native resolution, small labels from 2–3× enlarged crops (Pillow) |
| Tables | none in the article | Tables S1–S9 are supplementary (`gaps.md` 1) |
| OCR | not used | every page has a text layer; no page is text-poor (page 11, 443 characters, carries only the Fig. 5 placeholder legend and running text) |

## Per-page coverage

| Page | Chars | Images | read_via | Rendered | Content |
|---|---|---|---|---|---|
| 1 | 3285 | 2 | text-layer | 200, 300 dpi | front matter, abstract, start of §1; the two images are the "Check for updates" badge (no content) |
| 2 | 7270 | 0 | text-layer | 200, 300 dpi | §1, §2.1–2.2 |
| 3 | 6614 | 0 | text-layer | 200, 300 dpi | §2.2–2.6 |
| 4 | 7067 | 0 | text-layer | 200, 300 dpi | §2.6–2.9 |
| 5 | 6571 | 0 | text-layer | 200, 300 dpi | §2.9–3.2 |
| 6 | 2092 | 1 | text-layer + visual | 200, 300 dpi | Fig. 1, §3.3–3.4 |
| 7 | 3534 | 1 | text-layer + visual | 200, 300 dpi | Fig. 2, §3.4 |
| 8 | 7254 | 0 | text-layer | 200, 300 dpi | §3.4–3.5 |
| 9 | 2303 | 1 | text-layer + visual | 200, 300 dpi | Fig. 3, §3.5 |
| 10 | 2178 | 1 | text-layer + visual | 200, 300 dpi | Fig. 4, §3.5 |
| 11 | 443 | 1 | text-layer + visual | 200, 300 dpi | Fig. 5 ("Legend on next page") |
| 12 | 7684 | 0 | text-layer | 200, 300 dpi | §3.6 |
| 13 | 7042 | 0 | text-layer | 200, 300 dpi | Fig. 5 legend, §3.6–3.7 |
| 14 | 6918 | 0 | text-layer | 200, 300 dpi | §3.7–3.9 |
| 15 | 3160 | 1 | text-layer + visual | 200, 300 dpi | Fig. 6, §3.10 |
| 16 | 2913 | 1 | text-layer + visual | 200, 300 dpi | Fig. 7, §4, Author Contributions |
| 17 | 7884 | 0 | text-layer | 200, 300 dpi | Funding, conflicts, data availability, references |
| 18 | 5008 | 0 | text-layer | 200, 300 dpi | references, Supporting Information |

The 376 rotated characters on pages 2–18 are the vertical Wiley download stamp in the margin, removed as
running text; no table or figure text is printed sideways.

## Removed running text

- 17× `Journal of Food Science, 2026` (running header)
- 17× `17503841, 2026, 5, Downloaded from https://ift.onlinelibrary.wiley.com/doi/10.11…` (vertical margin
  stamp with download and licence notice)
- 18× `<n> of 18` (page numbers)

The page-1 journal line, DOI, copyright line and equal-contribution note are kept: the first two as front
matter, the last three as footnotes `[^fn-1]`–`[^fn-3]` at the end of the page-1 block (the text layer had
placed them in the middle of the first Introduction paragraph).

## Caption census

Mention pages are the pages on which the citing paragraph begins (joined paragraphs keep their first page).

| Element | Mentioned on pages | Caption on page | Extracted file |
|---|---|---|---|
| Fig. 1 | 5 | 6 | `figures/fig-1.md` + `fig-1.png` |
| Fig. 2 | 7, 8, 12 | 7 | `figures/fig-2.md` + `fig-2.png` |
| Fig. 3 | 8, 12, 13 | 9 | `figures/fig-3.md` + `fig-3.png` |
| Fig. 4 | 8, 12, 13 | 10 | `figures/fig-4.md` + `fig-4.png` |
| Fig. 5 | 7, 8, 9, 12, 13, 14 | 11 (placeholder "Legend on next page"), 13 (legend) | `figures/fig-5.md` + `fig-5.png` |
| Fig. 6 | 14 | 15 | `figures/fig-6.md` + `fig-6.png` |
| Fig. 7 | 14 | 16 | `figures/fig-7.md` + `fig-7.png` |

Every mentioned figure has a caption and a file, and every caption is mentioned. The article has no
tables and no equations. Figures S1–S2 and Tables S1–S9 are supplementary and not counted (`gaps.md` 1).

The draft builder took the body sentence "…represented through a Venn diagram in Figure 5E, which
highlighted…" (p. 14) for a caption, because "Figure 5." began a line in the text layer. It was restored
to running text.

## Headings

All 31 headings in the PDF outline are present in `fulltext.md` at their levels: the title; 1 Introduction;
2 Materials and Methods with 2.1–2.10; 3 Results and Discussions with 3.1–3.10; 4 Conclusion; Author
Contributions; Funding; Conflicts of Interest; Data Availability Statement; References; Supporting
Information.

## References

44 entries (author-year list, alphabetical), pp. 17–18. Split at "Surname, X." lines by the draft builder;
checked by counting entries with a year-and-title pattern (44) and by reading every entry: none run
together and none is split in two. DOI strings broken at a line end keep the printed space (wiki
convention for reference lists).

## Corrections to the text layer (each checked against a 300 dpi render)

1. **Degree sign.** The text layer maps ° to U+25E6 "◦" in all 22 temperatures; restored to "°" and set solid
   as printed ("28°C", "−80°C"; render of pp. 2–3).
2. **Superscripts and subscripts** lost by the text layer, restored as Unicode: "10− 1 … 10− 6" →
   "10⁻¹ … 10⁻⁶" (5×, p. 3); "× 106" → "× 10⁶" (3×, p. 14); "R2"/"Q2" → "R²"/"Q²" (20×), "R2 X"/"R2 Y" →
   "R²X"/"R²Y" (4× each, pp. 8, 12, 13); "H2 SO4" → "H₂SO₄" (p. 3). OD600 is kept as printed in the text
   layer.
3. **Figure-panel references** "Figure 5A - 1" etc. → "Figure 5A-1" (11×), as printed.
4. **En dashes broken at a line end** ("14%– 16%", "565163.03– 574872.11", "Figure S2F– K", "5425– 5432")
   closed up (5×).
5. **Paragraphs** joined across column breaks on pp. 2, 6, 8, 12 and across the Fig. 2 caption between
   pp. 6 and 7 (`<!-- page 7 continues this paragraph -->`); the caption follows the joined paragraph.

## Line-break hyphens

The draft builder decided 100 line-end hyphens from the document's own unbroken occurrences. The 25 it
could not settle were decided by hand:

- Kept as genuine hyphens: `GMM-Random` (Forest, a model name), `HP-INNOWAX` (column name),
  `Machine-Learning` (two reference titles, printed so), `moderate-to-high` (2×, p. 8; the same phrase is
  printed unbroken on p. 7), `solid-phase` (HS-SPME, standard compound), `aroma-enhancing` (compound
  adjective), `ElasticNet-were` (the sentence uses a hyphen as a dash after "algorithms-XGBoost"; render
  of p. 4 shows "ElasticNet-" at the line end).
- Closed up (split words): Saccharomycopsis (2×), interpretable, computational, preliminary, Umetrics,
  contributors, abundance, reduction, roundness, differentiated, objectives, conceptualization,
  Transformation, Enterococcus, Clostridium, Nongxiangxing, Metagenomics; `Seq-Man` → "SeqMan" (the DNASTAR
  product is published as SeqMan Pro).

## Docling cross-check (words per page)

Text layer vs. Docling word counts agree within a few words on 14 pages. The four large differences are
pairs that cancel: pp. 3/4 (99 words only in Docling on p. 3, 92 only in the text layer on p. 4) and
pp. 12/13 (315 only in Docling on p. 12, 317 only in the text layer on p. 13). In both pairs Docling assigns
the paragraph that runs across the page break to the earlier page; no text is missing from either tool.
The remaining per-page differences (at most 43 words, p. 5) are word-splitting and page-assignment
differences at column and page joins; no sentence of the text layer was found missing.

## Discrepancies found

All within-source discrepancies are listed in `gaps.md` (22 items): text vs. figure (items 4, 9, 10, 11, 12),
text vs. text (5, 6, 7, 8, 13, 15, 16, 17, 18, 19), undefined terms (14), captions (20) and image quality
(21, 22), plus the missing supplement and data (1–3).

## Image protocol

- True page count 18 (PyMuPDF). All pages rendered at 200 and 300 dpi in the scratchpad.
- 9 embedded rasters: 7 figures (each the complete figure) and 2 copies of the "Check for updates" badge
  on p. 1.
- All seven figures read panel by panel at native resolution; labels of Figs. 3–5 read from enlarged crops.
- Image-coverage line: true page count 18; pages rendered: all 18 at 200 and 300 dpi (figure pages 6, 7, 9,
  10, 11, 15, 16 read from their embedded rasters at native resolution, about 2000 px wide); unreadable:
  single blurred glyphs in Fig. 3/4 labels, all identifiable from position.
