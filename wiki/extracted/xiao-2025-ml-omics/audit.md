---
source: xiao-2025-ml-omics
raw_file: "ML with omics in Food.pdf"
extracted: 2026-10-22
pages_total: 28
pages_processed: 28
figures_mentioned: 3
figures_extracted: 3
tables_mentioned: 4
tables_extracted: 4
equations_mentioned: 0
equations_extracted: 0
references_listed: 257
references_extracted: 257
headings_total: 30
headings_in_fulltext: 30
text_poor_pages: []
open_gaps: 9
---

# Extraction audit — xiao-2025-ml-omics

## Tools

| Element | Tool | Notes |
|---|---|---|
| Page count, page profile, rendering | PyMuPDF 1.28.2 | 28 pages; no page falls below 200 extractable characters (minimum 1452, p. 28) |
| Body text (`fulltext.md`) | PyMuPDF 1.28.2 text layer (`dict` mode), assembled by a scratchpad script | the text layer of this ACS PDF has correct word spacing and reading order per column; see "Why the text layer is the base" |
| Cross-check of body text and headings | Docling 2.140.0 (docling-ibm-models 4.0.3), OCR off | word-level comparison against the text-layer build |
| Tables 1–3 | text-layer cell text, structure read visually from 200 dpi renders | printed rotated 90°; Docling scrambled all three, so its output was not used |
| Table 4 | Docling table structure + text-layer characters, checked against a 200 dpi render | upright; Docling parsed it correctly apart from flattening one minus sign |
| References | text-layer parse, cross-checked by a second independent parse | 257 entries, numbered 1–257 without gaps in both parses |
| Figures | Fig. 1 embedded raster extracted losslessly; Figs. 2 and 3 rendered at 300 dpi | read visually |

pdfplumber and camelot were not needed: every table cell was found verbatim in the text layer by script, and
the renders settled the cell layout. No OCR was used: every page has a text layer.

## Why the text layer is the base

Docling is first in the tool order, but on this source it is the weaker tool:
- it does not handle the three rotated tables (pp. 6, 9, 11) and returns scrambled rows and columns;
- it misses all twelve run-in subsection headings (2.1–7.3), which are set inline at the start of a
  paragraph;
- it joins line-break hyphens in genuine compounds and hyphenated names ("highthroughput" 5 times,
  "higherquality", "crossscale", "LotanPompan", "Modelagnostic" and others), so it cannot be used to decide
  hyphenation;
- like the text layer, it loses the em dash (see below).

The PyMuPDF text layer has correct inter-word spacing and the true characters for minus signs (U+2212, 176
occurrences, used in ranges such as "33−35" and in "GC−MS", "LC−MS"), curly quotation marks, accented
author names, "§", "■", "ω" and "β". It was therefore used as the base, with Docling as the cross-check.

**Em dashes.** The text layer encodes every em dash as an unmapped glyph in the font STIXNonUnicode-Regular
(`\x01` in raw mode, U+FFFD in dict mode), so both tools drop it ("quality enhancementas", "tissuesoffering").
All 45 occurrences were enumerated from the glyph data and rendered as a contact sheet at 400 dpi; all 45 are
em dashes. 44 are in body text and were restored as "—"; the 45th is inside rotated Table 2
("metabolomics—transcriptomics") and is restored in the table files. The source sets em dashes closed up; a
space that followed one at a line end was removed.

**Hyphenation.** 190 line-break hyphens inside paragraphs were decided by evidence, in this order:
- 141 by the text layer itself: the same word occurs mid-line elsewhere in the article, hyphenated or not;
- 15 kept because the next fragment starts with a capital (hyphenated names and title words in references:
  Lotan-Pompan, Gonzalez-Becerra, Vis-NIR, Solid-Phase…);
- 34 by judgment, where no evidence exists: 22 ordinary words were joined (e.g. "overlooking",
  "unculturable", "homeostasis") and 12 compounds keep the printed hyphen (higher-quality, single-component,
  cross-scale, appearance-related, first-reported, anti-inflammatory, microbiota-metabolism, pseudo-count,
  instrument-specific, high-sugar, Model-agnostic, human-understandable). "Pseudo-count" is genuinely
  ambiguous ("pseudocount" is also common usage); the printed form was kept.
Two further hyphens fall where a paragraph crosses a column or page break ("interven-tions",
"transpor-tation"); both were joined by the same rule. One hyphen at a line end follows a digit ("3-" / "fold",
p. 14), which the letter-based rule skipped; it was found by the quote-fidelity check during the ingest lint and
repaired by hand to "3-fold". Four DOIs broken across lines in the references were
rejoined.

**Other normalisations.** Superscript 2 in R² is written "²" (5 occurrences, pp. 6, 10, 13); the subscript
in CO2 (p. 18) is written plainly; superscript reference markers are written as plain digits attached to
the preceding word, as printed. Zero-width spaces (U+200B) occur only in the download stamp, which is
removed.

## Per-page coverage

Characters are non-space characters in the PDF text layer. "Removed furniture" is the running header, the
footer and the vertical download stamp. Table cells on rotated pages are excluded from `fulltext.md` by
design and live in `tables/`.

| Page | Chars | Body | Captions | Table cells | Removed furniture | Images | Drawings | read_via | Rendered |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4398 | 4169 | 0 | 0 | 229 | 1 | 86 | text-layer | 120 dpi (front-matter check) |
| 2 | 5492 | 4875 | 351 | 0 | 266 | 1 | 4 | text-layer, visual | Fig. 1 raster extracted losslessly (≈300 dpi) |
| 3 | 6775 | 6509 | 0 | 0 | 266 | 0 | 3 | text-layer | 400 dpi crops (em-dash contact sheet) |
| 4 | 6713 | 6447 | 0 | 0 | 266 | 0 | 3 | text-layer | 400 dpi crops (em-dash contact sheet) |
| 5 | 5059 | 4564 | 229 | 0 | 266 | 1 | 69 | text-layer, visual | Fig. 2 region at 300 dpi |
| 6 | 5358 | 3118 | 73 | 1901 | 266 | 0 | 9 | text-layer, visual | Table 1 region at 200 dpi |
| 7 | 6730 | 6464 | 0 | 0 | 266 | 0 | 3 | text-layer | 400 dpi crops (em-dash contact sheet) |
| 8 | 6727 | 6461 | 0 | 0 | 266 | 0 | 3 | text-layer | 400 dpi crops (em-dash contact sheet) |
| 9 | 2228 | 0 | 65 | 1897 | 266 | 0 | 8 | text-layer, visual | Table 2 page at 200 dpi |
| 10 | 6533 | 6267 | 0 | 0 | 266 | 0 | 3 | text-layer | — |
| 11 | 5477 | 3209 | 59 | 1943 | 266 | 0 | 8 | text-layer, visual | Table 3 region at 200 dpi |
| 12 | 6649 | 6383 | 0 | 0 | 266 | 0 | 3 | text-layer | 400 dpi crops (em-dash contact sheet) |
| 13 | 6508 | 6242 | 0 | 0 | 266 | 0 | 3 | text-layer | 400 dpi crops (em-dash contact sheet) |
| 14 | 3584 | 3064 | 254 | 0 | 266 | 903 | 673 | text-layer, visual | Fig. 3 region at 300 dpi |
| 15 | 6697 | 6431 | 0 | 0 | 266 | 0 | 3 | text-layer | — |
| 16 | 6644 | 6378 | 0 | 0 | 266 | 0 | 3 | text-layer | 400 dpi crops (em-dash contact sheet) |
| 17 | 6279 | 5348 | 90 | 575 | 266 | 0 | 8 | text-layer, visual | Table 4 region at 200 dpi |
| 18 | 6689 | 6423 | 0 | 0 | 266 | 0 | 3 | text-layer | 400 dpi crops (em-dash contact sheet) |
| 19 | 6541 | 6275 | 0 | 0 | 266 | 0 | 3 | text-layer | 400 dpi crops (em-dash contact sheet) |
| 20 | 6281 | 6015 | 0 | 0 | 266 | 0 | 13 | text-layer | 400 dpi crops (em-dash contact sheet) |
| 21 | 7094 | 6828 | 0 | 0 | 266 | 0 | 3 | text-layer | — |
| 22 | 7153 | 6887 | 0 | 0 | 266 | 0 | 3 | text-layer | — |
| 23 | 6818 | 6552 | 0 | 0 | 266 | 0 | 3 | text-layer | 400 dpi crops (em-dash contact sheet) |
| 24 | 6848 | 6582 | 0 | 0 | 266 | 0 | 3 | text-layer | 400 dpi crops (em-dash contact sheet) |
| 25 | 7234 | 6968 | 0 | 0 | 266 | 0 | 3 | text-layer | 400 dpi crops (em-dash contact sheet) |
| 26 | 6825 | 6559 | 0 | 0 | 266 | 0 | 3 | text-layer | — |
| 27 | 7254 | 6988 | 0 | 0 | 266 | 0 | 3 | text-layer | 400 dpi crops (em-dash contact sheet) |
| 28 | 1452 | 1186 | 0 | 0 | 266 | 0 | 3 | text-layer | — |

**Balance check.** Body plus captions in the text layer total 154,313 non-space characters; the content of
`fulltext.md` (markup, page markers and editorial notes stripped) totals 154,162. The difference of 151 is
accounted for by the line-break hyphens removed when words were rejoined.

**Images.** The one raster on page 1 (298 × 397 px, placed at 37 × 58 pt in the "Received" box) is the
journal's cover thumbnail; it carries no content and is not extracted. There is no graphical abstract. The
903 images on page 14 are the tiles that make up Fig. 3. The 86 drawings on page 1 and 69 on page 5 are
logos, rules and the Fig. 2 artwork, not hidden text (no text block lies inside those regions).

## Caption census

| Element | Mentioned on pages | Caption on page | Extracted file |
|---|---|---|---|
| Figure 1 | 2 | 2 | `figures/fig-1.md` + `fig-1.png` |
| Figure 2 | 5 | 5 | `figures/fig-2.md` + `fig-2.png` |
| Figure 3 | 14 | 14 | `figures/fig-3.md` + `fig-3.png` |
| Table 1 | 5 | 6 | `tables/table-1.md` + `.csv` |
| Table 2 | 10 | 9 | `tables/table-2.md` + `.csv` |
| Table 3 | 11 | 11 | `tables/table-3.md` + `.csv` |
| Table 4 | 17 | 17 | `tables/table-4.md` + `.csv` |

Every captioned element is mentioned in the text, and every mentioned element has a caption and an
extracted file. No supplementary figures or tables are cited. No equations appear, so `equations.md`
records `none`.

## Heading census

There is no PDF outline (the document has no bookmarks), so headings were counted from the printed page:
30 printed headings, all present in `fulltext.md`:
- [x] the article title;
- [x] 7 numbered sections: 1. INTRODUCTION; 2. APPLICATION OF OMICS TECHNOLOGIES IN FOOD SCIENCE AND
  NUTRITION RESEARCH; 3. MACHINE LEARNING-DRIVEN OMICS DATA ANALYSIS; 4. MACHINE LEARNING ALGORITHMS IN OMICS
  STUDIES; 5. MACHINE LEARNING APPLICATIONS IN FOODOMICS; 6. MACHINE LEARNING-POWERED NUTRIOMICS: DECODING
  DIET-MICROBIOTA-HEALTH INTERACTIONS; 7. CHALLENGES AND PERSPECTIVES OF MACHINE LEARNING IN FOODOMICS AND
  NUTRIOMICS APPLICATIONS;
- [x] 12 run-in subsections: 2.1, 2.2, 4.1, 4.2, 5.1, 5.2, 5.3, 6.1, 6.2, 7.1, 7.2, 7.3 (written as level-3
  headings; the trailing full stop of the run-in style is dropped);
- [x] 10 back-matter headings: ■ASSOCIATED CONTENT; Data Availability Statement; ■AUTHOR INFORMATION;
  Corresponding Author; Authors; Author Contributions (printed twice, both kept); Notes; ■ACKNOWLEDGMENTS;
  ■REFERENCES.

`fulltext.md` adds two headings of its own, marked "[not a printed heading]": "Article info" for the page-1
front matter and "Abstract" (the source labels the abstract "ABSTRACT:" inline).

## References

257 entries, numbered (1)–(257), on pages 20–28. Parsed twice: once by splitting the joined back-matter
text before each "(n) " followed by a letter, with an assertion that the numbers run 1–257 without gaps or
duplicates, and once by an independent line-based parse of pages 20–28; both give 257 entries in the same
order. Reference 61 begins with a lower-case surname ("van Ommen"), which the first version of the parser
missed; the assertion caught it and the parser was corrected.

## Running headers and footers

Removed from `fulltext.md` on every page: the running header ("Journal of Agricultural and Food Chemistry",
"pubs.acs.org/JAFC", "Review"), the footer ("https://doi.org/10.1021/acs.jafc.5c08522", "J. Agric. Food Chem.
2025, 73, 29998−30025", the printed page number 29998–30025) and the vertical download stamp in the right
margin ("Downloaded from pubs.acs.org/jafcau/article-pdf/73/47/29998/42549026/jf5c08522.pdf by WASHINGTON
UNIV user on 22 October 2026"). The page-1 front matter ("Cite This", "Read Online", "ACCESS | Metrics & More
| Article Recommendations", the Received/Revised/Accepted/Published dates, "© 2025 American Chemical
Society") is kept under "Article info".

## Discrepancies found and how they were resolved

1. **Em dashes lost by both tools.** Resolved from glyph data and a visual check of all 45 (above).
2. **Docling hyphen joining and missing run-in headings.** Docling overruled by the text layer.
3. **Rotated tables.** Docling output discarded; cells from the text layer, layout from renders; every cell
   verified verbatim by script.
4. **Table 4 minus sign.** Docling "213-215" vs text layer "213−215"; the text layer is kept.
5. **Docling vs text-layer word comparison.** After the fixes above, words found only in the text-layer
   build are hyphenated compounds and attached reference markers; words found only in Docling are table
   cells and image placeholders, which `fulltext.md` excludes by design. The comparison was by word
   frequency (the 60 largest differences in each direction were inspected), not sentence by sentence; the
   character balance check above is the second line of evidence that no body text was dropped.
6. **Fig. 2 caption vs figure.** The caption lists "application goals" second among four stages; the figure
   draws "Result Analysis and Application" as the last stage. Recorded in `figures/fig-2.md` as a wording
   difference.
7. **Within-source inconsistencies that could not be resolved** — the Gastrodiae rhizoma model (GNN vs CNN
   vs DNN), the rice name, the two AUC 0.91 claims, reference 47, the misnumbered citations on p. 4, the
   Table 3 references, "Pedro et al." and the article-type label — are recorded in `gaps.md` items 1–9.
8. **Repeated text as printed.** The Fig. 1 caption repeats its first sentence, and §7.3 (p. 19) gives its
   closing sentence twice in different words ("In conclusion, ML offers transformative potential…" and "In
   conclusion, ML holds transformative potential…") and starts two consecutive sentences with "Finally".
   Kept as printed; not treated as gaps, since nothing is lost.

## Re-audit, 2026-10-22 (after the kim-2026 ingest)

Checked for the two defects found in the kim-2026 extraction. **Neither is present; nothing was changed.**

- All 167 line-break hyphens were decided correctly: 133 are settled by the article's own unbroken
  occurrences elsewhere, and the 34 the PDF cannot settle were each inspected — word splits were joined
  ("iso-lation", "assess-ments", "showcas-ing", "abstrac-tion", "microenviron-ments", "multidimension-
  ality", "represent-ing", "measure-ment", "eluci-dated", "com-promises", "chrys-anthemum",
  "over-looking", "over-weight", "high-perform-ance", "least-squares-discrim-inant",
  "firmicutes-to-bacter-oidetes") and genuine compounds were kept hyphenated ("higher-quality",
  "single-component", "cross-scale", "appearance-related", "first-reported", "anti-inflammatory",
  "microbiota-metabolism", "pseudo-count", "instrument-specific", "high-sugar", "model-agnostic",
  "human-understandable", "under-represented").
- No body paragraph is left split across a page break; the file honours its stated convention. The eleven
  paragraphs that end without sentence punctuation are all front matter — the author line, the "Cite This"
  line, the ACCESS line, the keyword list, the submission dates, the copyright line and the ORCID and
  affiliation entries — which are printed that way.
