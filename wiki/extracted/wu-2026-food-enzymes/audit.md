---
source: wu-2026-food-enzymes
raw_file: "From evolution to rational design.pdf"
extracted: 2026-10-16
pages_total: 19
pages_processed: 19
figures_mentioned: 8
figures_extracted: 8
tables_mentioned: 3
tables_extracted: 3
equations_mentioned: 0
equations_extracted: 0
references_listed: 201
references_extracted: 201
headings_total: 33
headings_in_fulltext: 33
text_poor_pages: []
open_gaps: 4
---

# Extraction audit — wu-2026-food-enzymes

## Tools

| Element | Tool | Notes |
|---|---|---|
| Page count, page profile, rendering | PyMuPDF 1.28.2 | 19 pages; no page has < 200 extractable characters |
| Reading order, headings, captions, element regions | Docling 2.140.0 (docling-ibm-models 4.0.3, torch 2.14.1), OCR off | used as the structural reference |
| Body text (`fulltext.md`) | PDF text layer via PyMuPDF | see "Why the text layer is the base text" |
| Tables | Docling table structure, corrected against 200 dpi renders; cell text from the text layer | pdfplumber not needed: the tables are unruled, and the render check was decisive |
| References | PyMuPDF hanging-indent parse, cross-checked against Docling | two independent parses, 201 entries each, identical order |
| Figures | embedded rasters extracted losslessly with PyMuPDF; read visually | native 1417–2129 px wide = effective 300 dpi at printed size |

Docling's first run failed with `ModuleNotFoundError: AutoModelForObjectDetection`. The cause was a helper
script named `profile.py` in the working directory, which shadowed the standard-library module `profile` that
`transformers` imports. The script was renamed and Docling then ran normally. This was a scratchpad problem
only; it did not affect the output.

## Why the text layer is the base text

Docling's markdown was compared with the text layer page by page. Docling normalises typography in ways that
would corrupt quoted values:
- en dashes become hyphens ("55–80 °C" → "55-80 °C", "181–202" → "181-202"), affecting ranges throughout;
- the heading "3.3.2. Structure generation models exploring the vast structural landscape" is dropped;
- Table 1 and Table 3 rows are mis-segmented (see below).

The text layer preserves the printed characters. It was therefore used as the base, with Docling supplying
reading order, heading levels and element regions. Soft hyphens and line-break hyphenation were joined, the
glyph "◦" was written as "°", and spacing accents were composed into their letters ("No´e" → "Noé").

## Per-page coverage

| Page | Chars | Images | Drawings | read_via | Rendered |
|---|---|---|---|---|---|
| 1 | 5175 | 3 | 28 | text-layer | 150 dpi (front matter, journal logos) |
| 2 | 7958 | 0 | 9 | text-layer | 200 dpi (Table 1 region) |
| 3 | 4511 | 1 | 0 | text-layer + visual | Fig. 1 at native 300 dpi |
| 4 | 4291 | 1 | 0 | text-layer + visual | Fig. 2 at native 300 dpi; 300 dpi crop for the T₅₀ expression |
| 5 | 4218 | 1 | 7 | text-layer + visual | Fig. 3 at native 300 dpi; 200 dpi (Table 2 region) |
| 6 | 8924 | 0 | 0 | text-layer | — |
| 7 | 5327 | 1 | 7 | text-layer + visual | Fig. 4 at native 300 dpi + 216 dpi inset; 200 dpi (Table 3 region) |
| 8 | 4814 | 1 | 0 | text-layer + visual | Fig. 5 at native 300 dpi |
| 9 | 8600 | 0 | 0 | text-layer | — |
| 10 | 4101 | 1 | 0 | text-layer + visual | Fig. 6 at native 300 dpi |
| 11 | 5868 | 1 | 0 | text-layer + visual | Fig. 7 at native 300 dpi + 216 dpi crop |
| 12 | 8938 | 0 | 0 | text-layer | — |
| 13 | 5123 | 1 | 0 | text-layer + visual | Fig. 8 at native 300 dpi |
| 14 | 9084 | 0 | 0 | text-layer | — |
| 15–19 | 10063, 12689, 12734, 13095, 8735 | 0 | 0 | text-layer | — (reference list) |

No page is text-poor (minimum 4101 characters), so no page needed OCR. The three images on page 1 are the
Elsevier logo, the journal cover thumbnail and the "Check for updates" badge; they carry no content and are not
extracted as figures.

## Caption census

| Element | Mentioned on pages | Caption on page | Extracted file |
|---|---|---|---|
| Fig. 1 | 2, 3 | 3 | `figures/fig-1.md` + `fig-1.png` |
| Fig. 2 | 3, 4 | 4 | `figures/fig-2.md` + `fig-2.png` |
| Fig. 3 | 5, 6 | 5 | `figures/fig-3.md` + `fig-3.png` |
| Fig. 4 | 7, 8 | 7 | `figures/fig-4.md` + `fig-4.png` |
| Fig. 5 | 8, 9 | 8 | `figures/fig-5.md` + `fig-5.png` |
| Fig. 6 | 9, 10, 11 | 10 | `figures/fig-6.md` + `fig-6.png` |
| Fig. 7 | 11 | 11 | `figures/fig-7.md` + `fig-7.png` |
| Fig. 8 | 13, 14 | 13 | `figures/fig-8.md` + `fig-8.png` |
| Table 1 | 2 | 2 | `tables/table-1.md` + `.csv` |
| Table 2 | 4, 5 | 5 | `tables/table-2.md` + `.csv` |
| Table 3 | 6, 7 | 7 | `tables/table-3.md` + `.csv` |

Every captioned element is mentioned in the text, and every mentioned element has a caption and an extracted
file. No equations are mentioned or present.

## Heading census

All 33 headings in the PDF outline are present in `fulltext.md`, at matching levels: 1 Introduction; 2 with
2.1, 2.2, 2.3 and 2.3.1–2.3.3; 3 with 3.1 (3.1.1–3.1.2), 3.2 (3.2.1–3.2.3), 3.3 (3.3.1–3.3.4); 4 with 4.1;
5 with 5.1–5.4; 6; Declaration of competing interest; Acknowledgments; Data availability; References.
`fulltext.md` adds two headings of its own for page 1 front matter ("Article info", "Abstract"), which are not
printed headings in the source.

## References

201 entries. Counted twice and independently: a hanging-indent parse of the PDF text layer (pages 15–19:
30 + 46 + 46 + 46 + 33) and Docling's own list. The two agree on all 201 entries in order, and digit sequences
match except for six entries where Docling converted en dashes in page ranges to hyphens or appended the
publisher's `refhub` link. The text-layer version is kept.

## Running headers and footers

Removed from `fulltext.md`: "X. Wu et al." and "Biotechnology Advances 90 (2026) 108901" on pages 2–19, and the
printed page number at the foot of each page. The page-1 journal header, DOI, dates and copyright line are kept
as labelled fields. The corresponding-author and e-mail footnote on page 1 is kept as `[^fn-1]`.

## Discrepancies found and how they were resolved

1. **Table 1, pectin lyase row (p. 2).** Docling placed the words "Increased orange juice" at the end of the
   mycotoxin-degrading enzyme row instead of starting the pectin lyase row's last cell. Resolved from the
   200 dpi render: the words belong to the pectin lyase row. The CSV follows the render.
2. **Table 3 (p. 7).** Docling split the Protease/MD row across two rows and attached URL fragments
   ("https://folding.", "http://loschmidt.") to the wrong rows. Resolved from the render. The Method column is
   printed once per group in the source (merged cells) and is repeated on every row in the CSV, as noted in
   `tables/table-3.md`.
3. **T₅₀ expression (p. 4).** The text layer yields "T10 50" for a symbol with a superscript and a subscript.
   Read visually at 300 dpi as $T_{50}^{10}$ and marked `read_via: visual` in `fulltext.md`; recorded in
   `equations.md`.
4. **Figure vs. text, tool names.** Several figures name tools the body text does not mention (Fig. 2:
   Kingfisher, MAFFT, MUSCLE, ClustalO, WebLogo, GRASP, Ancescon, PAML, MEGA 11; Fig. 4: PROSS, VMD; Fig. 5:
   MOE, SYBYL-X, Vina, LIGSITE, PAR-3D, molsoft, fpocket). Not a contradiction: the figures are broader than
   the text. Noted in each figure's file as an ingest observation.
5. **Fig. 4 vs. text, tool name.** The figure prints "DISULFID"; the text names "DISULFIND" (§3.1.2, p. 8).
   A typographic inconsistency within the source, recorded as an ingest observation on `figures/fig-4.md`; too
   minor for the contradictions register.
6. **Fig. 8 vs. text, order of the tiered assessment.** The figure's pyramid runs from risk characterization at
   the apex down to hazard identification; §5.4 (p. 14) describes the same four steps in the reverse order.
   Presentation, not a factual conflict; recorded as an ingest observation.
7. **Spelling in figures.** Fig. 1 "Ancestral Squence Reconstruction"; Fig. 5 axis "Residuse"; Fig. 7 "Function
   Protein"; Fig. 4 "Molecular Operating Environmen" (truncated). Recorded verbatim with [sic] in the figure
   files.

No discrepancy was found between the numbers in the tables and the numbers in the body text. Only one case
appears in both: the thermophilic xylanase TmxN3. Table 1 gives "optimal temperature of 100 °C; half-life at
100 °C was extended from 55 min to 330 min"; §2.2 (p. 4) gives the same 100 °C and 330 min, and adds figures
the table omits (2.7-fold Vmax, 1.7-fold catalytic efficiency, 87.3% activity retained after 120 min at 100 °C,
and rheological improvements of 55.2%, 40.1% and 53.5%). The two are consistent. Every other quantity in
Tables 1–3 appears only in the table, and every quantity in the body text appears only in the text.

One typographic slip was noted in passing: §2.2 (p. 4) prints "incubation at 100 ◦C. for 120 min" with a stray
full stop after the unit. Transcribed as printed.

## Reading order of captions, and quote verification

Figure and table captions are placed at the **end of the page block they appear on**, not at the point in the
column where they interrupt the body text. The body text of each page therefore reads continuously. The
original position is recoverable from the page marker plus the caption's own page field.

A sentence that runs across a page boundary is still interrupted in `fulltext.md` by the next page marker and
that page's captions; this is inherent to keeping page structure, which the citation style requires
(`p.` = PDF page index). Two quotes used on wiki pages span such a break: the DeepGH sentence (pp. 5–6) and
the CpHMD sentence on glutamic acid decarboxylase (pp. 7–8). Both were checked word for word against the PDF
text layer across the break.

All 80 long quotations on the wiki's pages were checked automatically against this extraction (normalising
dashes, case and whitespace, and allowing for page breaks). 79 matched; the one exception is the title of
`contradictions.md`, which is a page title and not a quotation. Seven quotes were corrected during this check:
six had dropped an inline citation without marking the omission with `…`, and one had altered "learning" to
"learns" inside the quotation marks.

## Open gaps

2 — see `gaps.md`.

## Correction, 2026-10-22 (re-audit after the kim-2026 ingest)

The kim-2026 ingest exposed two extraction defects that were then looked for in every earlier extraction.
This file had no hyphen defect of the kind found there — all 34 line-break hyphens were decided correctly
when checked against the article's own unbroken occurrences — but two smaller problems were found and
fixed. Nothing was added or removed beyond what is listed; the token count fell by exactly 9, which is
the nine hyphen pairs that became single words.

1. **Thirteen body paragraphs were left split at a page break** (pp. 1→2, 2→3, 3→4, 4→5, 5→6, 7→8, 8→9,
   9→10, 10→11, 11→12, 12→13, 13→14, 14→15), so a sentence ended in mid-air and resumed after the next
   page marker. No text was missing. Each is now a single paragraph with the page break marked inline as
   `<!-- page N continues this paragraph | read_via: text-layer -->`, which is the convention the
   steuer-2026, xiao-2025 and kim-2026 extractions state. Locators are unaffected: the inline marker still
   says where each page begins.

2. **Nine line-break hyphens in reference titles kept a spurious space** — "starch- debranching",
   "next- generation" (×2), "ligand- binding", "large- scale", "chain- length", "active- site",
   "egg- yolk-contaminated" and "semi- rational" — leaving e.g. "an egg- yolk-contaminated liquid egg
   white" in the Xu et al. 2023 entry. All nine are now closed up to the printed compound. The body text
   had no such artefact.

Re-checked and confirmed sound: all 34 line-break hyphens (19 settled by the PDF's own unbroken
occurrences, 15 undecidable from the PDF and each inspected: "real-world", "multi-domain",
"fine-grained", "per-residue", "pre-screen", "pre-calculated", "domain-specific", "data-scarce",
"diffusion-based", "near-experimental" and the four already covered above); the three words that occur
in no body paragraph ("multi-point", "Toxin-contaminated", "egg-yolk-contaminated") are table cells and
a reference title and are present in `tables/table-1.csv` and in the reference list, as they should be.
