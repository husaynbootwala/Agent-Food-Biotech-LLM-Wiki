---
source: guo-2026-milk-proteins
raw_file: "rational design milk proteins.pdf"
extracted: 2026-10-22
pages_total: 24
pages_processed: 24
figures_mentioned: 5
figures_extracted: 5
tables_mentioned: 2
tables_extracted: 2
equations_mentioned: 0
equations_extracted: 0
references_listed: 140
references_extracted: 140
headings_total: 30
headings_in_fulltext: 30
text_poor_pages: []
open_gaps: 14
---

# Completeness audit — Guo et al., *Toward Rational Design of Precision-Fermented Milk Proteins* (CRFSFS, 2026)

## Tools, by element type

| Element | Tool | Why |
|---|---|---|
| Body text, headings, captions, references | PyMuPDF 1.28.2 (`get_text("blocks")`), two-column reading order | Keeps the article's own section numbering and its author-year citations in place |
| Cross-check of every word | Docling 2.140.0 (OCR off) | Independent reading order and de-hyphenation; used only to verify that nothing was lost |
| Tables 1 and 2 (printed rotated) | Text-layer words with rotated coordinates, laid out against 230 dpi renders of the upright table, then verified by script | A rotated table defeats block-based extraction; Docling parsed both tables but transposed them and merged cells across rows |
| Figures | PyMuPDF image extraction by xref, saved losslessly | Each figure is one embedded raster at about 300 dpi for its printed size |
| Figure reading | Visual reading of the extracted rasters at native resolution | All five are schematics or comparison panels whose labels exist only in the image |

Marker, MinerU, pdfplumber, camelot and OCR were not needed: the text layer is complete, no page is
scanned, and the only tables are the two rotated ones handled above.

## Per-page table

| page | chars | images | read_via | rendered |
|---|---|---|---|---|
| 1 | 4081 | 0 | text-layer | — |
| 2 | 7093 | 0 | text-layer | — |
| 3 | 422 | 1 | text-layer, visual | Fig. 1 raster, 1796 × 2550 px, native (full-page figure; the page carries only the caption) |
| 4 | 6988 | 0 | text-layer | — |
| 5 | 7016 | 0 | text-layer | — |
| 6 | 4505 | 1 | text-layer, visual | Fig. 2 raster, 2050 × 1150 px, native |
| 7 | 3084 | 1 | text-layer, visual | Fig. 3 raster, 1500 × 1528 px, native |
| 8 | 7524 | 0 | text-layer | — |
| 9 | 7096 | 0 | text-layer | — |
| 10 | 7030 | 0 | text-layer | — |
| 11 | 2761 | 0 | text-layer, visual | Table 1 (rotated), two halves at 230 dpi |
| 12 | 4576 | 0 | text-layer, visual | Table 1 continued (rotated), two halves at 230 dpi |
| 13 | 7241 | 0 | text-layer | — |
| 14 | 4259 | 1 | text-layer, visual | Fig. 4 raster, 2050 × 1092 px, native |
| 15 | 7278 | 0 | text-layer | — |
| 16 | 4287 | 1 | text-layer, visual | Fig. 5 raster, 2050 × 1059 px, native |
| 17 | 3021 | 0 | text-layer, visual | Table 2 (rotated), two halves plus a middle slice at 230–260 dpi |
| 18 | 4292 | 0 | text-layer, visual | Table 2 continued (rotated), two halves at 230 dpi |
| 19 | 6981 | 0 | text-layer | — |
| 20 | 6800 | 0 | text-layer | — |
| 21 | 7645 | 0 | text-layer | — |
| 22 | 7506 | 0 | text-layer | — |
| 23 | 7669 | 0 | text-layer | — |
| 24 | 1844 | 0 | text-layer | — |

No page is text-poor: the minimum is 422 characters (p. 3, the full-page Figure 1, which carries only its
caption), well above the ~200-character threshold, so no OCR was needed anywhere.

## Caption census

| Element | Mentioned on pages | Captioned on page | Extracted file |
|---|---|---|---|
| Figure 1 | 2, 3 (caption), 4 | 3 | `figures/fig-1.md` + `fig-1.png` |
| Figure 2 | 5, 6 (caption) | 6 | `figures/fig-2.md` + `fig-2.png` |
| Figure 3 | 5, 7 (caption) | 7 | `figures/fig-3.md` + `fig-3.png` |
| Figure 4 | 13, 14 (caption) | 14 | `figures/fig-4.md` + `fig-4.png` |
| Figure 5 | 15, 16 (caption) | 16 | `figures/fig-5.md` + `fig-5.png` |
| Table 1 | 10, 11 (caption), 12 (continued) | 11 | `tables/table-1.md` + `table-1.csv` (16 rows × 7 columns) |
| Table 2 | 16, 17 (caption), 18 (continued) | 17 | `tables/table-2.md` + `table-2.csv` (10 rows × 5 columns) |
| Equations | none | none | none — the article has no display equations |

## Heading list

All 30 headings in the PDF outline are present in `fulltext.md` with the article's own numbering: 1
Introduction; 2 and 2.1–2.4 (Casein, Whey Protein, β-Lactoglobulin, Lactoferrin); 3, 3.1, 3.1.1, 3.2–3.4;
4, 4.1, 4.2; 5, 5.1–5.3; 6, 6.1–6.4; 7 Conclusions and Prospects; Author Contributions; Funding; Conflicts
of Interest; Data Availability Statement; References. The outline and the printed headings agree
throughout, except that the outline writes "2.3 | b-Lactoglobulin" where the page prints
"2.3 | β-Lactoglobulin"; the printed form was used.

## Running heads and footers

Removed on every page: the running head "COMPREHENSIVE REVIEW", the footer line "Comprehensive Reviews in
Food Science and Food Safety, 2026; 25:e70618" with its DOI, the "N of 24" page number, the page-1
copyright and text-and-data-mining line, and the "(Continues)" / "(Continued)" markers of the two tables.
Nothing else was dropped.

## Reference list

140 entries, author-year style (the article does not number its references), running from "Acosta-Pavas,
J. C., …" to "Zhu, Y., P. Sun, C. Li, et al. 2024." Entries broken across a column or page break were
rejoined.

## Text fidelity (§8.1.4)

- **Line-break hyphens: 185 joins.** 19 were settled as hyphenated and 126 as a split word by the
  article's own unbroken occurrences elsewhere. The remaining 40 occur only at the break; each was
  inspected in context. Thirteen were genuine compounds and keep the hyphen — `Anion-exchange`,
  `Gram-negative`, `IgE-reactive`, `bottom-up`, `decision-making`, `high-copy`, `high-mass`,
  `impurity-rich`, `inclusion-body`, `no-questions` (in "no-questions GRAS responses"), `of-experiments`
  (in "design-of-experiments"), `single-point` and `species-specific`. The other 27 are ordinary word
  splits (`Characterisa-tion`, `Ency-clopedia`, `biosyn-thesis`, `unphosphory-lated` …) and were closed
  up. Three forms that look like compounds are **correct as one word** here, confirmed against the
  article's own usage: `antihypertensive`, `Biofactory` (in a reference title) and `fourfold`.
- **Paragraphs:** four sentences ran from the foot of one page to the top of the next with a figure
  caption between them in reading order (pp. 5→6, 6→7, 13→14, 15→16). Each is now one paragraph with the
  page break marked inline. One further break, `indus- trial`, was left by a hyphen across a block
  boundary and is closed up.
- **Glyph artefacts:** the en dash in "2.8– 3.5 g/L" had been separated from its second number by a line
  break and is restored to "2.8–3.5 g/L". Table 1 prints the temperature in the *T. reesei* row with the
  LaTeX ring glyph ("36◦C"), which the text layer carries literally; the CSV records it as "36 °C", the
  printed form. No unmapped-glyph loss of the kind seen in the *ML with omics* source occurs here.

## Cross-checks and how discrepancies were resolved

1. **Word-level, PyMuPDF vs. Docling.** After removing DOI URLs and Docling's own table rows,
   `fulltext.md` holds 12,498 word tokens against Docling's 12,410. The 144 tokens unique to Docling are
   artefacts: apostrophe encoding (`cow's`, `goat's`, `lactoferrin's`), HTML escapes (`amp`), figure
   placeholders, the removed copyright line, and — importantly — Docling's **wrong** hyphen joins
   (`precisionfermented`, `aminoacid`, `recombinantprotein`, `er-golgi`, `structural-functional`,
   `design-build-test-learn`), where this extraction has the printed hyphenated forms. No sentence,
   phrase or name is missing.
2. **Numbers.** Every numeric string in the Docling conversion also occurs in `fulltext.md` except three:
   "2026" from the removed footer, "1008910096" (Docling's mangling of the page range 10089–10096 in a
   reference) and "2.83" (its mangling of "2.8–3.5"). No digit was lost or corrupted here.
3. **Tables against the PDF.** A script checked that every rotated word on pages 11, 12, 17 and 18 occurs
   in the matching CSV. All of them do; the only words not in a CSV are the table captions (which live in
   `fulltext.md`) and short body words whose bounding boxes are taller than wide, which the rotation test
   necessarily also selects.
4. **Tables against the text.** The body text's summary numbers match Table 1 for α-lactalbumin
   (~0.6 g/L), the casein range (56.9 mg/L in *B. subtilis* to 1.45 g/L in *E. coli*), β-lactoglobulin
   (~1 g/L) and fungal lactoferrin (>1 g/L: 1.349 and 1.02 g/L). One number does not reconcile — the
   text's "2.8–3.5 g/L" for recombinant lactoferrin against the table's 2.8 and 3.1 g/L for the same two
   cited studies — and is recorded in `gaps.md`.
5. **Figures against the text.** Each figure was read at native resolution and, where labels were at the
   raster's limit, from enlarged crops; the readings are in the `figures/fig-<n>.md` files, with the
   parts of Figure 4's two lower insets that could not be resolved marked as such. Fourteen points where
   a figure says something the text does not, or says it differently, were found; the substantive ones
   are `gaps.md` items 9–11, and Figure 4's mislabelling of DsbC is in the register. The only printed
   numbers in any figure are Figure 1's residue position numbers; no value was read off an axis, because
   every chart in Figures 2 and 5 has unlabelled axes.

### Follow-up, 2026-10-22: one more glyph artefact

`tools/extraction_check.py` found a spaced prime that the first pass missed: the text layer renders
"2′-fucosyllactose" as "2 ′ -fucosyllactose". It is now written in the printed form. After this, the
checker reports no errors for this source; its two warning groups are the 40 undecidable hyphens listed
above and the paragraphs that end without punctuation, which here are the author line, the affiliation
block, the correspondence and received/revised/accepted lines of the front matter.

### Follow-up, 2026-10-22: one mis-joined paragraph on page 16

While reading section 6, a sentence was found joined to the wrong continuation. The sentence ending
"…prioritize variants likely to fold correctly and resist aggregation" (p. 15) had been attached to
"Table 2 summarizes representative AI applications…", skipping the paragraph that actually continues it:
"(Dauparas et al. 2022). Aggregation and low-titer map to active-learning design–build–test–learn tools…"
(p. 16, left column). The cause was in the joining script, which treated any line beginning with "(" as
non-prose so that it would not join the "(extracted file: …)" pointers — and this paragraph begins with a
parenthetical citation. No text was lost at any point: both paragraphs were present, in the right reading
order, and only the join was wrong. The sentence is now joined to the correct continuation and the
Table 2 paragraph stands on its own.

### Follow-up, 2026-10-22: text-layer spacing around punctuation

The quote re-check after the pages were written (§8.1 step 10) showed quotations that differ from this
extraction only in spacing — "*Corynebacterium glutamicum*, a food-grade…" on the page against
"Corynebacterium glutamicum , a food-grade…" here. The PDF's text layer inserts a space wherever an
italic run ends, and also inside parentheses, so the extraction carried "name , a", "( x" and "x )".
A 400 dpi rendering of p. 8 confirms the printed page has no such space.

All of them are now closed up: 75 spaces before a comma, period or semicolon, and 176 inside
parentheses, across `fulltext.md` and the figure descriptions. No word, number or punctuation mark was
added or removed — only the spurious spaces. The three earlier extractions in this wiki carry none of
these artefacts, so this brings the newest one into line with the house convention; the five instances
that the kim-2026 extraction still carried were cleaned at the same time (recorded in its own audit).

## Correction of 2026-10-23 (quality review)

Four line-break hyphens after a word ending in a digit had kept a spurious space: "αS1- casein" (p. 4),
"αs1- casein" (pp. 8 and 13) and "XPR2- presignal" (p. 18). The checker's `artifacts` pattern did not
match a word ending in a digit, so they were missed at ingest; the pattern now covers that case. All four
are compounds (the article prints "αs1-casein" unbroken twice, and a hyphen after "XPR2" cannot be a word
split), so they were closed up to the hyphenated form. No other character changed. Items 12–14 were
added to `gaps.md` in the same review (`open_gaps: 14`).

