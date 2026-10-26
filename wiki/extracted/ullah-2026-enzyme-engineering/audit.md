---
source: "ullah-2026-enzyme-engineering"
raw_file: "10 AI driven biocatalyst design.pdf"
extracted: 2026-10-25
pages_total: 20
pages_processed: 20
figures_mentioned: 6
figures_extracted: 6
tables_mentioned: 2
tables_extracted: 2
equations_mentioned: 0
equations_extracted: 0
references_listed: 264
references_extracted: 264
headings_total: 27
headings_in_fulltext: 27
text_poor_pages: []
open_gaps: 12
---

# Extraction audit — ullah-2026-enzyme-engineering

## Tools

| Element | Tool | Notes |
|---|---|---|
| Page count, page profile, rendering, body text | PyMuPDF 1.28.2 via `tools/extract.py` | text layer, two-column reading order; then corrected by hand against renders (below) |
| Tables 1 and 2 | PyMuPDF 1.28.2 text layer, rotated lines (`dir=(0,−1)`) grouped into cells by position (scratchpad helper) | both tables are printed rotated 90° and fill pages 4 and 11; Docling 2.140.0 found no table structure on either page. Every cell was checked against the 200 dpi renders |
| Cross-check of body text | Docling 2.140.0 (OCR off), per-page word comparison | see below |
| Figures | embedded rasters exported losslessly by PyMuPDF; read visually at native resolution | each figure is one raster at about 300 dpi for its printed size |
| OCR | not used | every page has a text layer; the two table pages carry rotated text |

## Per-page coverage

| Page | Chars | Images | Drawings | Fonts | Rotated chars | read_via | Rendered |
|---|---|---|---|---|---|---|---|
| 1 | 4879 | 1 | 86 | 11 | 132 | text-layer | 200, 300 dpi; read visually (front matter, paragraph breaks) |
| 2 | 4446 | 1 | 4 | 7 | 132 | text-layer + visual | 200, 300 dpi; Fig. 1 raster read at native resolution |
| 3 | 4814 | 1 | 4 | 7 | 132 | text-layer + visual | 200, 300 dpi, plus 150 dpi; Fig. 2 raster read |
| 4 | 4909 | 0 | 13 | 7 | 4757 | text-layer + visual | 200, 300 dpi; Table 1 (rotated) checked cell by cell |
| 5 | 7197 | 0 | 3 | 6 | 132 | text-layer | 200, 300 dpi; read visually (run-in headings 2.4, 2.5, 3) |
| 6 | 5836 | 1 | 4 | 7 | 132 | text-layer + visual | 200, 300 dpi; Fig. 3 raster read |
| 7 | 7207 | 0 | 3 | 7 | 132 | text-layer | 150 dpi; read visually (heading 3.5, kcat/KM/Tm/T50) |
| 8 | 4634 | 1 | 4 | 7 | 132 | text-layer + visual | 200, 300 dpi; Fig. 4 raster read |
| 9 | 5620 | 1 | 4 | 8 | 132 | text-layer + visual | 200, 300 dpi; Fig. 5 raster read |
| 10 | 5083 | 1 | 4 | 7 | 132 | text-layer + visual | 200, 300 dpi; Fig. 6 raster read |
| 11 | 5189 | 0 | 8 | 9 | 5037 | text-layer + visual | 200, 300 dpi; Table 2 (rotated) checked cell by cell |
| 12 | 6947 | 0 | 8 | 8 | 132 | text-layer | 200, 300 dpi; read visually (heading 5, back matter) |
| 13 | 7376 | 0 | 8 | 10 | 132 | text-layer | 150 dpi (left column: back-matter headings); 300 dpi crop of reference 21 |
| 14–20 | 7923–8361 (p. 20: 3971) | 0 | 3 | 8–10 | 132 | text-layer | 110 dpi (reference pages, layout check) |

The 132 rotated characters on every page are the vertical "Downloaded from …" margin stamp, removed. The
single image on page 1 is the journal-cover thumbnail (298 × 397 px), which carries no content and is not a
figure.

## Removed running text

`Review`, `pubs.acs.org/JAFC`, `https://doi.org/10.1021/acs.jafc.6c04272`,
`J. Agric. Food Chem. 2026, 74, 24761−24780` and `Journal of Agricultural and Food Chemistry` on every page;
the printed page numbers 24761–24780; the vertical download stamp. The journal logo on page 1 is an image of
text and carries no content.

## Front matter and footnotes

The page-1 "Received / Revised / Accepted / Published" box and the "© 2026 American Chemical Society"
footer were spliced into running paragraphs by the text layer; they were moved out of the paragraphs into
`[^fn-1]` and `[^fn-2]` at the end of the page-1 block. The author line was a false heading and is plain
text now.

## Caption census

| Element | Mentioned on pages | Caption on page | Extracted file |
|---|---|---|---|
| Figure 1 | 2 | 2 | `figures/fig-1.md` + `fig-1.png` |
| Figure 2 | 3 | 3 | `figures/fig-2.md` + `fig-2.png` |
| Figure 3 | 6, 10 | 6 | `figures/fig-3.md` + `fig-3.png` |
| Figure 4 | 9 | 8 | `figures/fig-4.md` + `fig-4.png` |
| Figure 5 | 10 | 9 | `figures/fig-5.md` + `fig-5.png` |
| Figure 6 | 6, 10, 12 | 10 | `figures/fig-6.md` + `fig-6.png` |
| Table 1 | 3 | 4 (rotated) | `tables/table-1.md` + `.csv` |
| Table 2 | 12 | 11 (rotated) | `tables/table-2.md` + `.csv` |

The draft placed the two table captions on pages 5 and 12 (the first text page after each table page);
corrected to pages 4 and 11, where the rotated captions are printed. Every captioned element is mentioned,
and every mentioned element has a caption and a file. No equations (see `equations.md`). No supplementary
material is cited.

## Headings

No PDF outline. 27 printed headings, all in `fulltext.md`: the title; sections 1–5; subsections 2.1–2.5,
3.1–3.5, 4.1–4.3; back matter ■ AUTHOR INFORMATION (with Corresponding Author, Authors, Author
Contributions, Funding, Notes), ■ ACKNOWLEDGMENTS, ■ REFERENCES. The font-based draft found 15; the other 12
were run-in in the text layer (2.2, 2.4, 2.5, 3, 3.5, 5 and the back-matter headings) and were split out
after checking the renders (pp. 3, 5, 7, 12, 13). Heading levels were normalised: title `##`, sections and
back-matter blocks `###`, subsections `####`.

## References

264 entries, numbered (1)–(264) without gaps, one per line, pages 13–20. Long and short entries were
inspected for merges and splits; none found. DOI line-break spaces are left as printed (wiki convention).
Entries that are defective as printed are listed in `gaps.md` (3, 4).

## Paragraph joins

Paragraph breaks were checked against the renders: a new paragraph is indented in this layout, so lines
starting flush left after a sentence end continue the paragraph. Joined: p. 1 ("processes.1,2 Because …",
"motifs.42−47 Despite …"), p. 3 ("residues.84−86 The importance …"), p. 5 ("biocatalysts.36,139,140
Knowledge …"), p. 7 ("biology.171 Early research …"), p. 12 ("substrates.58,186,249 Many current …").
Joins across page breaks are marked inline by the draft builder and were checked.

`tools/extraction_check.py` (run against this draft folder) still lists 19 "paragraphs end mid-sentence";
all were inspected: 12 are front matter, affiliations and addresses printed without punctuation, and 7 end
in a full stop followed by superscript citation numbers (e.g. "…bioeconomy.24−30"), which the checker reads
as mid-sentence. None is a real break.

## Line-break hyphens

The checker decided 51 of 84 line-break hyphens from the document itself. Two of the draft's choices were
wrong and were fixed: `highthroughput` → "high-throughput" (reference 42, p. 14) and `AIdriven` →
"AI-driven" (reference 142, p. 17).

The 33 the document cannot settle (it never prints the word unbroken), with the decision for each:
- **Joined (split words):** phytopharmaceuticals (p. 1), bioeconomy (p. 1), temperatures (p. 1),
  interdisciplinary (p. 2), biotechnologies (p. 2; "biotechnology" is printed unbroken elsewhere),
  spectroscopy (p. 3), overexpressed (p. 5), experimentation (p. 8), minimizing (p. 8), incorporates
  (p. 10), equations (p. 12), pharmaceuticals (p. 12), implementing (p. 12), conceptualization (p. 13),
  Conceptualization (p. 13), MOFzyme (p. 13, reference 18; the abbreviation is a single word, as in the
  title it abbreviates), Phytochemical (p. 13, reference 19), Decarboxylase (p. 16).
- **Hyphen kept (compounds standard in the field or in the cited title):** model-training (p. 6),
  cost-effective (p. 7), β-lactamases (p. 7), High-precision (p. 7), well-developed (p. 8), so-called
  (p. 10), design-build-test-learn (p. 12), ML-driven (p. 12), defence-related (p. 13, twice),
  enzyme-intensified (p. 14), α-dependent (p. 14), dual-functional (p. 14), activity-stability (p. 16),
  angiotensin-converting (p. 16), Biosensor-assisted (p. 17), high-quality (p. 17), co-optimization (p. 18).
- **Before an uppercase letter, hyphen kept:** Simulations-Guided (p. 14), El-Seedi (p. 16),
  Ultrasound-Induced (p. 16), Pérez-Manríquez (p. 19).

The suspended hyphen in "sequence- and structure-based" (p. 2) is genuine and kept.

## Text-layer clean-up

- Spaced dashes and slashes left by line ends closed up: "enzyme−substrate" (p. 2), "0.1−1%" (p. 5),
  "sequence−structure−function" (p. 7), "design−build−test−learn" (p. 7), "quantum mechanics/molecular
  mechanics" (p. 10), "protein−ligand" (reference list), "orcid.org/0009-0002-2502-4482" (p. 13).
- No degree-sign or other glyph artefacts: the one temperature ("4−50 °C", p. 12) is correct in the text
  layer. No unmapped glyphs (U+FFFD).
- Superscript citation numbers are written as plain digits attached to the preceding word, as printed
  (wiki convention). kcat, KM, Tm and T50 (p. 7) are printed without sub- or superscripts and are kept so.
- In the tables, exponents (10⁶−10⁹ etc.) were small separate glyphs in the text layer and are written as
  Unicode superscripts; the Table 2 caption's footnote marker is written "ᵃ".

## Docling cross-check (words per page)

| Page | Text layer | Docling | Only in text layer | Only in Docling |
|---|---|---|---|---|
| 1 | 591 | 586 | 12 | 7 |
| 2 | 558 | 612 | 10 | 64 |
| 3 | 595 | 530 | 68 | 3 |
| 4 | 0 | 79 | 0 | 79 |
| 5 | 934 | 992 | 62 | 120 |
| 6 | 719 | 574 | 147 | 2 |
| 7 | 936 | 1027 | 9 | 100 |
| 8 | 570 | 526 | 92 | 48 |
| 9 | 695 | 639 | 63 | 7 |
| 10 | 616 | 601 | 22 | 7 |
| 11 | 0 | 11 | 0 | 11 |
| 12 | 881 | 869 | 16 | 4 |
| 13 | 999 | 988 | 12 | 1 |
| 14 | 1073 | 1083 | 1 | 11 |
| 15 | 1024 | 1018 | 6 | 0 |
| 16 | 1057 | 1055 | 12 | 10 |
| 17 | 1066 | 1074 | 1 | 9 |
| 18 | 1058 | 1055 | 7 | 4 |
| 19 | 1053 | 1051 | 5 | 3 |
| 20 | 520 | 520 | 0 | 0 |

Pages 4 and 11 are the rotated tables: the comparison counts only horizontal text, so the text layer shows
0; the tables were extracted separately from the rotated lines. On the other pages with large differences
(2, 3, 5, 6, 7, 8, 9), the body text in `fulltext.md` was compared with the renders of pages 1, 2, 3, 5, 7
and 12 line by line, and the figure pages 6, 8 and 9 hold only rasters plus body text; no dropped or
reordered text was found. The differences come from how each tool splits hyphenated and run-together words
and attaches superscript citation numbers. The text layer is kept throughout.

## Discrepancies found and how they were resolved

1. **Table captions on the wrong page (draft).** Corrected to pp. 4 and 11 (caption census above).
2. **Run-in headings (draft).** Twelve headings split out (headings above).
3. **Front matter spliced into paragraphs (draft).** Moved to footnotes (front matter above).
4. **Two wrong hyphen choices (draft).** Fixed (line-break hyphens above).
5. **Within-source discrepancies the extraction cannot resolve:** 12 items in `gaps.md` — notably the
   "four" design categories of which three are named (p. 8), figure-versus-text differences for Figs. 1, 4
   and 5, a malformed citation, two defective reference entries, mismatched citations, the GAN/VAE
   category in Table 2, duplicated sentences, and two misattributions in §3.2 and §3.4.

## Image protocol

- Every page was rendered (200 and 300 dpi for pages 1–6 and 8–12 by the draft builder; 150 dpi for pages
  3, 7 and 13 and 110 dpi for pages 14–20 by hand; one 300 dpi crop of reference 21).
- All six figures are single embedded rasters at about 300 dpi for their printed size, exported losslessly
  and read panel by panel at native resolution.
- Both tables are rotated full pages with a text layer; every cell checked against the 200 dpi render.
- Image coverage line for the log: true page count 20; pages rendered: all 20 (1–6 and 8–12 at 200/300 dpi,
  3, 7 and 13 at 150 dpi, 14–20 at 110 dpi); figures 1–6 read from their embedded rasters at native
  resolution (about 300 dpi); Tables 1 and 2 (rotated, pp. 4 and 11) checked cell by cell against renders;
  unreadable: only decorative text inside figures (sequence-logo axes and screen text in Fig. 1,
  nucleotide text in Fig. 3, laptop screen in Fig. 6).
