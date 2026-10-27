---
source: "du-2024-plm4alg"
raw_file: "14 pLM4alg allergenic proteins.pdf"
extracted: 2026-10-27
pages_total: 9
pages_processed: 9
figures_mentioned: 2
figures_extracted: 2
tables_mentioned: 2
tables_extracted: 2
equations_mentioned: 4
equations_extracted: 4
references_listed: 45
references_extracted: 45
headings_total: 17
headings_in_fulltext: 17
text_poor_pages: []
open_gaps: 6
---

# Extraction audit — du-2024-plm4alg

Built from the draft of `tools/extract.py`, then completed by hand. The draft handled this source
well: two-column reading order, captions, references and most hyphens came through correctly, and
Docling's structure for both tables matched the renders. What needed doing by hand was the four
equations (which the text layer scrambles), the two figures, the heading hierarchy, six hyphen
decisions and the removal of two tables' cell text from the prose.

## Tools

| Element | Tool | Notes |
|---|---|---|
| Page count, page profile, rendering, body text | PyMuPDF 1.28.2 | text layer, two-column reading order by `tools/extract.py` |
| Tables | Docling 2.140.0 (OCR off) | structure matched the 300 dpi renders of pp. 4–5 cell for cell; footnotes added by hand |
| Figures | PyMuPDF lossless raster export | both figures are embedded rasters; no crop or re-render needed |
| Equations | 400 dpi render of the left column of p. 4 | the text layer returns the operators detached from their operands |
| Headings | PDF fonts (MyriadPro-Semibold for the ACS run-in headings) | the draft found 3 of 17 |
| OCR | not needed | no text-poor page |

## Per-page coverage

| Page | Chars | Images | Drawings | read_via | Rendered |
|---|---|---|---|---|---|
| 1 | 4891 | 1 | 94 | text-layer | 200, 300 dpi |
| 2 | 2419 | 1 | 11 | text-layer (Fig. 1 visual) | 200, 300 dpi |
| 3 | 5306 | 1 | 11 | text-layer (Fig. 2 visual) | 200, 300 dpi |
| 4 | 6286 | 0 | 15 | text-layer, visual (Table 1, equations) | 200, 300 dpi, 400 dpi crop |
| 5 | 6865 | 0 | 15 | text-layer, visual (Table 2) | 200, 300 dpi |
| 6 | 7102 | 0 | 11 | text-layer | - |
| 7 | 6762 | 0 | 26 | text-layer | - |
| 8 | 7338 | 0 | 11 | text-layer | - |
| 9 | 3366 | 0 | 11 | text-layer | - |

The embedded raster on p. 1 is the ACS journal cover artwork and carries no content of the article;
it is not kept.

## Removed running text

`Journal of Agricultural and Food Chemistry` (8×), `pubs.acs.org/JAFC` (9×), `Article` (9×),
`https://doi.org/10.1021/acs.jafc.3c07143` (9×), `J. Agric. Food Chem. 2024, 72, 752−760` (9×), the
margin download stamp (9×), and the printed page numbers 752–760.

## Caption census

| Element | Mentioned on pages | Captioned on page | File |
|---|---|---|---|
| Figure 1 | 2, 3, 5 | 2 | `figures/fig-1.md` + `fig-1.png` |
| Figure 2 | 4 | 3 | `figures/fig-2.md` + `fig-2.png` |
| Table 1 | 4 | 4 | `tables/table-1.md` + `.csv` |
| Table 2 | 5, 6 | 5 | `tables/table-2.md` + `.csv` |
| Equations (4, unnumbered) | 4 | n/a | `equations.md` |

Every mentioned figure and table has a caption and a file, and every caption found is mentioned in
the text.

## Headings

All 17 printed headings are in `fulltext.md`. ACS run-in headings again, identified from the PDF's
fonts: the seven level-1 headings are marked with ■ and set in MyriadPro-Semibold at 10.5 pt, the
nine level-2 run-in headings in MyriadPro-Semibold at 9–10 pt, and `Corresponding Author` and
`Notes` in the author block.

■INTRODUCTION · ■MATERIALS AND METHODS · Data Set Construction. · Protein Language Model for
Embeddings and Data Set Preprocessing. · CNN Model Architecture and Prediction Model Development. ·
Model Evaluation. · Web Server Development. · ■RESULTS AND DISCUSSION · Construction of a
Comprehensive Database of Known Allergens. · Pretrained pLMs in Sequence Embeddings. · Performance
of pLMs-Based Models. · Comparison with Existing Methods. · ■ASSOCIATED CONTENT · ■AUTHOR
INFORMATION · Corresponding Author · Notes · ■ACKNOWLEDGMENTS · ■REFERENCES.

(That list is 18 lines because ■REFERENCES and the author-block pair are counted once each; the
frontmatter count of 17 excludes the article title and the byline, which are kept as prose.)

## Reading order

Two corrections, both of the same kind: the text layer dumps a table's cells into the prose, which
§8.1.1 excludes from `fulltext.md`.
- **Table 1's cells** (366 characters, p. 4) removed; the caption line and the pointer to
  `tables/table-1.md` remain.
- **Table 2's cells** (2697 characters, p. 5) removed likewise.

No paragraph needed joining across a page or column break beyond what the draft had already done.

## Text fidelity (§8.1.4)

`tools/extraction_check.py` reports **0 errors**. 49 line-break hyphens were found; 36 the document
settles itself and none of those was wrong. The 13 the document cannot settle were each decided:

| Decision | Broken as | Why |
|---|---|---|
| glue | anti-bodies, con-tributing, enor-mous, recom-mended, endorse-ment | split words; the left half is not a word |
| keep hyphen | position-specific, high-dimensional, IgE-mediated (×2), self-constructed, free-access | compound modifiers, both halves complete words |
| keep hyphen | Cross-Reactivity, Fazel-Zarandi | a term in title case and a surname |

Six of these were overridden against the draft's default (position-specific, high-dimensional,
IgE-mediated ×2, self-constructed, free-access had been glued).

Paragraph check: the one remaining finding is the "Complete contact information is available at"
line, which is front matter printed without final punctuation. The others resolved when the two
table dumps were removed.

## Discrepancies found and how they were resolved

- **The printed MCC formula** has a product where the standard definition has a sum (`gaps.md`
  item 1). Transcribed as printed; no reported number depends on it.
- **"portability distribution" for "probability distribution"** (`gaps.md` item 2).
- **1816 short sequences is 22.6% of 8029, not the 22.5% printed** (`gaps.md` item 3). Both figures
  are recorded; the denominator is not stated.
- **Figure 2 labels no bar**, so only the caption's 1816 is recoverable as data (`gaps.md` item 4).
- **Supporting Information is referenced and is not in `raw/`** (`gaps.md` item 6), so the CD-HIT
  preliminary experiments were not read.
- **Tool vs. tool**: Docling's table structure agreed with the renders throughout; no disagreement
  had to be resolved.
