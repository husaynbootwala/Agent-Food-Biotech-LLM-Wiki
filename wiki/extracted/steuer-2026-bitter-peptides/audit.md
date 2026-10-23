---
source: steuer-2026-bitter-peptides
raw_file: "de novo bitter peptides.pdf"
extracted: 2026-10-20
pages_total: 7
pages_processed: 7
figures_mentioned: 3
figures_extracted: 3
tables_mentioned: 2
tables_extracted: 2
equations_mentioned: 0
equations_extracted: 0
references_listed: 27
references_extracted: 27
headings_total: 16
headings_in_fulltext: 16
text_poor_pages: []
open_gaps: 11
---

# Extraction audit — steuer-2026-bitter-peptides

## Tools

| Element | Tool | Notes |
|---|---|---|
| Page count, page profile, rendering | PyMuPDF 1.28.2 | 7 pages; no page falls below 200 extractable characters |
| Reading order, headings, captions, table structure | Docling 2.140.0 (docling-ibm-models 4.0.3), OCR off | used as the base for body text, because the PDF text layer loses inter-word spaces |
| Body text (`fulltext.md`) | Docling markdown, with characters restored from the PyMuPDF text layer | see "Why both tools were needed" |
| Tables | Docling table structure and cell text, checked against 300 dpi renders of both table regions | pdfplumber and camelot not needed: both tables are unruled, and the renders were decisive |
| References | PyMuPDF text-layer parse, cross-checked against Docling's list | two parses, 27 entries each, same order |
| Figures | embedded rasters extracted losslessly with PyMuPDF (Figs. 1 and 2); Fig. 3 rendered from the page at 300 dpi, since it is vector art with no embedded raster | read visually |

No OCR was used: every page has a text layer, and the one image-only page (3) carries only figures whose
captions are in the text layer.

## Why both tools were needed

The PyMuPDF text layer reproduces the printed characters correctly, including en dashes in ranges
("5–10", "22–25 °C"), the minus sign in "−5 to 0" and "0.8e −04", the comparison operators in "n ≥ 7" and
"n ≤ 4", typographic quotation marks, "ß" in Mittermeier-Kleßinger and the degree sign — but in this
Springer PDF it drops inter-word spaces in many justified lines ("Thebittertasteisoneoftheﬁve…").

Docling restores the word spacing correctly, but normalises characters in ways that would corrupt quoted
material: en dashes become hyphens throughout (24 occurrences), the minus signs become hyphens
("approximately -5 to 0", "0.8e -04"), and "Évian" is split into "E ́ vian".

`fulltext.md` therefore uses Docling's text as the base and restores every non-ASCII character from the
text layer. All 40 non-ASCII occurrences outside the ligatures ﬁ/ﬂ were enumerated from the text layer
(24 en dashes, 9 apostrophes, 4 µ, 2 minus signs, 2 ≥, 2 ≤, 2 pairs of curly quotes, ß, °, the combining
acute in Évian, one opening single quote and ©) and checked one by one in the finished file. Ligatures were
expanded to "fi"/"fl"; hyphenation across line breaks was joined.

## Per-page coverage

| Page | Chars | Images | Drawings | read_via | Rendered |
|---|---|---|---|---|---|
| 1 | 4866 | 1 | 15 | text-layer | 150 dpi (front matter check) |
| 2 | 8419 | 0 | 33 | text-layer | 300 dpi (Table 1 region) |
| 3 | 1246 | 2 | 3 | text-layer + visual | Figs. 1 and 2 extracted as embedded rasters at native resolution (2000 × 859 px and 2000 × 1382 px, about 300 dpi at printed size); page also rendered at 150 dpi |
| 4 | 5556 | 0 | 219 | text-layer + visual | 300 dpi (Table 2 region) |
| 5 | 7309 | 0 | 83 | text-layer + visual | 300 dpi (Fig. 3 region, vector art) |
| 6 | 7481 | 1 | 2 | text-layer + visual | the one image is the "Published online: 25 June 2026" line, rendered and read visually |
| 7 | 2652 | 0 | 2 | text-layer | 150 dpi (back matter check) |

Page 3 holds only the two figures and their captions (1246 characters), which is above the 200-character
threshold, so it is not counted as text-poor; its content was nevertheless read visually, as the table
shows. The single image on page 1 is the "Check for updates" badge, which carries no content and is not
extracted as a figure. The image on page 6 is a one-line raster of the publication date, transcribed into
`fulltext.md` and tagged `read_via: visual`.

The high vector-drawing counts on pages 4 and 5 are the table rules and the confusion-matrix artwork, not
hidden text.

## Caption census

| Element | Mentioned on pages | Caption on page | Extracted file |
|---|---|---|---|
| Fig. 1 | 2 | 3 | `figures/fig-1.md` + `fig-1.png` |
| Fig. 2 | 2, 4 | 3 | `figures/fig-2.md` + `fig-2.png` |
| Fig. 3 | 5 | 5 | `figures/fig-3.md` + `fig-3.png` |
| Table 1 | 2, 6 | 2 | `tables/table-1.md` + `.csv` |
| Table 2 | 4, 5, 6 | 4 | `tables/table-2.md` + `.csv` |

Every captioned element is mentioned in the text and every mentioned element has a caption and an extracted
file. Figs. S1–S4 and Table S1 are mentioned but belong to the supplementary file, which is not in `raw/`
(`gaps.md` item 1); they are not counted as figures or tables of this source. No equations are mentioned or
present, so `equations.md` records `none`.

## Heading census

All 16 headings in the PDF outline are present in `fulltext.md` at matching levels: the article title; two
level-2 sections (Results and discussion; Methods); the six Methods subsections (Exhaustive generation of
tripeptides; De novo peptide generation; BitterPep-GCN predictions; Physiochemical and molecular
descriptors; Human sensory tests; Human taste recognition threshold); and the back-matter headings (Data
availability; References; Acknowledgements; Author contributions; Funding; Competing interests; Additional
information). `fulltext.md` adds three headings of its own that are not printed in the source — "Article
info", "Abstract" and "[Introduction — unnumbered, no printed heading]" — to mark page-1 front matter and
the untitled opening section; they are marked as such.

## References

27 entries, numbered 1–27, spanning pages 6–7. Counted twice and independently (PyMuPDF text-layer parse and
Docling's list); both give 27 entries in the same order, and digit sequences agree except that Docling
converts the en dashes in page ranges to hyphens. The text-layer characters are kept. Reference 17 is
incomplete as printed (`gaps.md` item 11).

## Running headers and footers

Removed from `fulltext.md`: the running header "https://doi.org/10.1038/s41538-026-00942-0 Article" on
pages 2–7, the running footer "npj Science of Food | (2026) 10:200" on pages 1–7, and the printed page
number. The page-1 journal line, DOI and partnership line are kept as labelled front matter. The
affiliations-and-e-mail block on page 1 is kept as `[^fn-1]`. The marginal artefact string "1234567890():,;",
which the text layer reports twice in the left margin of page 1, was removed as a printing artefact; the
150 dpi render confirms it is a vertical printer's mark, not content.

## Discrepancies found and how they were resolved

1. **Word spacing (all pages).** The text layer loses inter-word spaces in justified lines; Docling does
   not. Resolved by using Docling for text flow and the text layer for characters, as described above.
2. **En dashes, minus signs and comparison operators.** Docling flattens them; the text layer preserves
   them. Resolved in favour of the text layer, checked occurrence by occurrence (40 cases).
3. **Table 1 and Table 2 structure.** Docling's cell assignment was checked against 300 dpi renders of both
   table regions, cell by cell. The two agree; no correction was needed. The empty threshold cells
   (eight TP peptides, and VAEQ's mg/L cell) are genuinely blank on the render.
4. **Fig. 3 has no text layer.** The confusion matrix is vector art, so its four values (15, 5, 1, 10) were
   read from a 300 dpi render and then verified arithmetically against the accuracy, precision and F1
   values printed in the text (80 %, 93 %, 0.83); all three follow exactly from the matrix. Recorded in
   `figures/fig-3.md`.
5. **Page-6 raster.** The "Published online: 25 June 2026" line is an image, absent from the text layer.
   Rendered and transcribed visually.
6. **Text vs. Table 2, and text vs. its own classification criterion.** Two substantive internal
   inconsistencies were found and could not be resolved from the article: the selection lists and
   prediction labels on page 4 disagree with Table 2 (including the peptide WGG, which is absent from the
   table, and TAEQ, which is absent from the text), and the reported count of 11 non-bitter peptides does
   not follow from applying the stated n ≤ 4 criterion to Table 2, which yields 10 non-bitter and five
   inconclusive. Both are recorded in `gaps.md` (items 5 and 6) and on the source page, and are entered in
   the contradictions register.
7. **Unit consistency in Table 2.** The µmol/L and mg/L columns imply a molar mass per peptide; for ten of
   the 26 peptides with both values, the implied mass differs from the peptide's molecular mass by more than
   5 % (`gaps.md` item 7). No value was altered; both printed values are recorded as printed.
8. **"BPT-1000" vs "BPS-1000" (p. 1).** Kept exactly as printed in `fulltext.md`, with the difference noted
   in `gaps.md` item 9.

## Correction, 2026-10-22 (re-audit after the kim-2026 ingest)

Checked for the two defects found in the kim-2026 extraction. No hyphen defect: all 28 line-break hyphens
were decided correctly (17 settled by the article's own unbroken occurrences, 11 undecidable from the PDF
and each inspected — "sequen-tially", "gen-eralized", "fur-ther", "cen-tralized" correctly joined;
"real-world", "re-engineered", "open-science", "post-processing", "octanol-water", "sensory-directed"
correctly kept hyphenated).

One defect found and fixed: **a sentence was left split across a page break**, contrary to this file's own
stated convention that "a paragraph that runs across a page break is kept whole under the page on which it
begins". The sentence beginning "...the generated peptides are entirely within the known bitter chemical
space (Fig. 2A). We applied our BitterPep-GCN" (end of p. 2) resumed as "predictor to the newly generated
library, which classified the new sequences as 89 predicted bitter peptides and 72 predicted non-bitter
peptides (Fig. 2B)..." at the top of p. 4, because p. 3 carries only figures. It is now one paragraph with
the page break marked inline as `<!-- page 4 continues this paragraph | read_via: text-layer -->`. No token
was added or removed (token counts before and after are identical).

Also confirmed: the one PDF line whose text layer had lost its inter-word spaces
("Thesolubilityofallpredictedpeptidesinwaterwasestimatedusingtheweb-based", p. 5) was correctly restored
to "The solubility of all predicted peptides in water was estimated using the web-based tool PepCalc…" in
`fulltext.md`.
