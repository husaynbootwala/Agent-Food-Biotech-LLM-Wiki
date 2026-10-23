---
source: kim-2026-genai-synbio
raw_file: "GenAI for synbio.pdf"
extracted: 2026-10-22
pages_total: 19
pages_processed: 19
figures_mentioned: 4
figures_extracted: 4
tables_mentioned: 0
tables_extracted: 0
equations_mentioned: 0
equations_extracted: 0
references_listed: 279
references_extracted: 279
headings_total: 13
headings_in_fulltext: 13
text_poor_pages: []
open_gaps: 7
---

# Completeness audit — Kim et al., *Generative AI for synthetic biology* (Cell Systems, 2026)

## Tools, by element type

| Element | Tool | Why |
|---|---|---|
| Body text, headings, captions, references | PyMuPDF 1.28.2 (`get_text("blocks")`), blocks ordered left column then right column by y, full-width blocks first | Keeps the three em dashes, the en dashes and the ∼ signs that Docling drops, and keeps the superscript citation numbers in place |
| Cross-check of every word | Docling 2.140.0 (OCR off) | Independent reading order and de-hyphenation, used only to verify that nothing was lost |
| Figures | PyMuPDF image extraction (`Pixmap` from the embedded xref), saved losslessly | Each figure is a single embedded raster at about 300 dpi for its printed size; re-rendering the page would have been coarser |
| Figure reading | Visual reading of the extracted rasters at native resolution | Figures are schematics whose labels exist only in the image |
| Spot checks | PyMuPDF page rendering at 400 dpi, clipped | Verifying individual words against the printed page |

Neither Marker nor MinerU was needed: Docling and the text layer agreed once hyphenation and the
removed running heads are accounted for (see the cross-check below). pdfplumber and camelot were not
needed — the article has no tables.

## Per-page table

`read_via: text-layer` for every page; `visual` additionally for pages 2, 3, 4 and 8, where the figures
are. "Drawings" are the vector rules of the journal furniture (the running head bar and the footer),
not content.

| page | chars | images | drawings | read_via | rendered |
|---|---|---|---|---|---|
| 1 | 5472 | 1 | 37 | text-layer | 120 dpi (check only; the one image is the 67 × 67 px Cell Press logo in the footer, not content) |
| 2 | 4874 | 1 | 17 | text-layer, visual | Fig. 1 raster, 1993 × 826 px, native |
| 3 | 4914 | 1 | 17 | text-layer, visual | Fig. 2 raster, 1993 × 856 px, native |
| 4 | 3268 | 1 | 17 | text-layer, visual | Fig. 3 raster, 1993 × 1363 px, native |
| 5 | 6941 | 0 | 17 | text-layer | 400 dpi crop (the word "eponential", see gaps) |
| 6 | 7015 | 0 | 17 | text-layer | — |
| 7 | 6943 | 0 | 17 | text-layer | — |
| 8 | 4479 | 1 | 17 | text-layer, visual | Fig. 4 raster, 1993 × 904 px, native |
| 9 | 7142 | 0 | 17 | text-layer | — |
| 10 | 6871 | 0 | 17 | text-layer | — |
| 11 | 7197 | 0 | 17 | text-layer | — |
| 12 | 8617 | 0 | 17 | text-layer | — |
| 13 | 8623 | 0 | 17 | text-layer | 400 dpi crop ("Antigen-" line break) |
| 14 | 8604 | 0 | 17 | text-layer | — |
| 15 | 8294 | 0 | 17 | text-layer | — |
| 16 | 8281 | 0 | 17 | text-layer | — |
| 17 | 8403 | 0 | 17 | text-layer | — |
| 18 | 8473 | 0 | 17 | text-layer | — |
| 19 | 2912 | 0 | 17 | text-layer | — |

No page is text-poor: the minimum is 2912 characters (p. 19, the last reference page), far above the
~200-character threshold, so no OCR was needed anywhere.

## Caption census

| Element | Mentioned on pages | Captioned on page | Extracted file |
|---|---|---|---|
| Figure 1 | 1, 2 (caption) | 2 | `figures/fig-1.md` + `fig-1.png` |
| Figure 2 | 1, 3 (caption) | 3 | `figures/fig-2.md` + `fig-2.png` |
| Figure 3 | 2 (3A), 5 (3B), 6 (3C), 4 (caption) | 4 | `figures/fig-3.md` + `fig-3.png` |
| Figure 4 | 7 (4A), 8 (caption) | 8 | `figures/fig-4.md` + `fig-4.png` |
| Tables | none | none | none — the article has no tables |
| Equations | none | none | none — the article has no display equations, numbered or unnumbered |

Every figure the text mentions is captioned and extracted, and every caption found is mentioned. The
figures are the only place panel labels appear, so each was read in full (every label is transcribed in
the `fig-<n>.md` files).

## Heading list

All 13 printed headings are in `fulltext.md` as `##` headings (the article title is the single `#`
heading and is not counted here):

1. SUMMARY ✓
2. INTRODUCTION ✓
3. AI-GUIDED DESIGN OF DE NOVO PROTEINS ✓
4. AI-GUIDED DESIGN OF DE NOVO RNA ELEMENTS ✓
5. AI-GUIDED DESIGN OF DE NOVO DNA ELEMENTS ✓
6. AI-GUIDED DESIGN OF SYNTHETIC BIOLOGICAL MODULES AND CIRCUITS ✓
7. AI-GUIDED DESIGN OF SYNTHETIC GENOMES ✓
8. NEXT FRONTIERS: DATA, MODELS, AND VALIDATION ✓
9. CONCLUDING REMARKS ✓
10. ACKNOWLEDGMENTS ✓
11. AUTHOR CONTRIBUTIONS ✓
12. DECLARATION OF INTERESTS ✓
13. REFERENCES ✓

The PDF outline (bookmarks) lists 12 section entries plus the title, and labels three of them
differently from the printed headings ("proteins", "RNA elements", "DNA elements" instead of the full
"AI-GUIDED DESIGN OF DE NOVO …" headings), and omits SUMMARY. The printed headings are authoritative
and were used; the discrepancy is recorded in `gaps.md`.

## Running heads and footers

Removed on every page: the "ll" mark at the top of the outer margin, the word "Perspective" in the
opposite top corner, and the footer line "Cell Systems 17, February 18, 2026" with the page number. On
page 1 the copyright line ("© 2026 Elsevier Inc. All rights are reserved, including those for text and
data mining, AI training, and similar technologies.") was also removed as furniture. Nothing else was
dropped. The removal is confirmed by the number cross-check below: the only two numbers Docling has
that `fulltext.md` does not are the "18" and "19" of that footer line.

## Reference list

All 279 entries are present, numbered 1–279 with no gaps and no duplicates (checked by script against
the full integer range). Entries split across a column break were rejoined.

## Cross-checks and how discrepancies were resolved

1. **Word-level, PyMuPDF vs. Docling.** After stripping DOI URLs (Docling rewrites them) and comments,
   `fulltext.md` holds 12,002 word tokens and the Docling conversion 11,154. Tokens unique to Docling:
   76, and all are artefacts — 37 `image` placeholders, 4 `figure` placeholders, 3 `amp` (HTML
   escaping), 2 `perspective` (the running head Docling keeps), and single counts caused by apostrophe
   and quotation-mark encoding (`MIT's`, `Meta's`, `RNA's`, `biology's`, `grammar''`). No sentence,
   phrase or name is missing from the extraction.
2. **Numbers.** Every numeric string in the Docling conversion also occurs in `fulltext.md` except "18"
   and "19", which belong to the removed footer. No digit, minus sign or en dash was corrupted.
3. **Special characters.** The text layer carries 224 en dashes, 3 em dashes, 7 primes (5′/3′ UTR), 5
   "∼" signs (the approximate genome sizes) and the typographic quotation marks. Docling drops all three
   em dashes, which is why PyMuPDF is the base text. No unmapped-glyph problem of the kind seen in the
   earlier *ML with omics* source occurs here.
4. **Line-break hyphens before an uppercase letter (18 cases).** Each was inspected. Fifteen are
   CamelCase names or DOI path segments and were joined without a hyphen (UniProt, ProtTrans, DeepSTARR,
   RiNALMo, GenoCAD, DNABERT, arXiv, bioRxiv, and the uppercase DOI segments SCIENCE, BIOINFORMATICS,
   BIOINFORMATICS, COMPBIOLCHEM, COPBIO, ACSSYNBIO, ACSSYNBIO); the Docling conversion, which
   de-hyphenates independently, spells each of the names the same way. Three are genuine hyphenated
   compounds and keep the hyphen: "Antigen-Specific" (ref. 71, verified at 400 dpi), "Standards-Enabled"
   (ref. 213) and "Multi-objective-Guided" (ref. 121, which Docling also has with the hyphen from an
   unbroken line).
5. **Figures vs. text.** The schematics agree with the text everywhere they overlap. Two things appear
   only in figures and nowhere in the body text: the RNA-binding proteins ELAVL1 and SRSF1 (Fig. 3B) and
   lysozyme and RNA polymerase as enzyme examples (Fig. 3A). Recorded in `gaps.md`; neither contradicts
   the text. No figure in this article plots data, so there are no unlabelled values to estimate and
   none were.
6. **In-article typographic error.** The expansion of SELEX on p. 5 reads "eponential" where
   "exponential" is meant. Both extraction tools read "eponential", and a 400 dpi rendering of the line
   confirms the printed word is "eponential". It is the article's own error, not an extraction loss, and
   is reproduced verbatim in `fulltext.md`.

## Correction, 2026-10-22 (after the ingest quote check)

The renderer's de-hyphenation rule — close up a line-break hyphen when the next line starts with a
lowercase letter — was too broad: it also closed up **genuine** hyphens in compounds that happened to
break across a line, so that e.g. "cell-type-specific" became "celltype-specific" and "high-throughput"
became "highthroughput". The defect was caught by the ingest quote check, which compares every quotation
on every page citing this source against this extraction.

All 383 line-break joins in the document were re-examined by script. For each, the joined and the
hyphenated form were counted across the whole article; a join was treated as wrong where the hyphenated
form occurs elsewhere in the article, or where the joined form is not a word in its own right. Twenty-four
joins were corrected, all of them restorations of a printed hyphen:

`sequence-to-sequence`, `system-integrated`, `class-specific`, `large-scale` (×2), `full-length`,
`high-throughput` (×2), `multi-element`, `cell-type-specific`, `circuit-level`, `feed-forward`,
`composition-to-function` (×2), `AI-synthetic`, `long-range` (×3), `AI-enabled`, `genome-scale`,
`multi-objective`, `three-track`, `genome-wide`, `pre-trained` (the body-text occurrence on p. 9 only,
not the reference title "100-billion-parameter pretrained transformer"), and `co-design` (the p. 4
body-text occurrence only, not the reference title "Codesign protein sequence and structure").

The remaining 359 joins are ordinary hyphenation of a single word across a line ("reconstruc-tion",
"Ola-dunni") and are correct as joined. The Docling conversion makes the same mistake on the same words,
so it could not serve as the arbiter here; the article's own other occurrences did. No text was added or
removed by this correction — only hyphens restored.

### Follow-up, 2026-10-22: reference 120's title

The new `tools/extraction_check.py` flagged one remaining line-break hyphen that the earlier correction
had left alone: reference 120 was extracted as "Codesign protein sequence and structure in discrete space
via generative flow", because its title breaks after "Co-" at the end of a line and the article's own
other occurrences of "co-design" sit in different contexts. The published title (Briefings in
Bioinformatics, 2025, doi:10.1093/bioinformatics/btaf248) is "**Co-design** protein sequence and structure
in discrete space via generative flow", so the hyphen is genuine; `fulltext.md` now reads "Co-design".
This is the last of the 383 line-break hyphens in this source; all are now decided.

### Follow-up, 2026-10-22: text-layer spacing around punctuation

Five places in this extraction separated a comma from the word before it, where the PDF's text layer
breaks a run — all in reference-list author names whose accented characters the text layer renders as a
base letter plus a spacing accent ("Rodola` , E."). The spaces are now closed up ("Rodola`,  E." →
"Rodola`, E."). Nothing else changed; the accent rendering itself is left exactly as the text layer
gives it. Found while cleaning the same class of artefact out of the guo-2026 extraction, where it was
much more common.
