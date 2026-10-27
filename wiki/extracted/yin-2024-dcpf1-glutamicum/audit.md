---
source: "yin-2024-dcpf1-glutamicum"
raw_file: "16 rewiring metabolic flux crispr.pdf"
extracted: 2026-10-27
pages_total: 11
pages_processed: 11
figures_mentioned: 4
figures_extracted: 4
tables_mentioned: 2
tables_extracted: 2
equations_mentioned: 1
equations_extracted: 1
references_listed: 52
references_extracted: 52
headings_total: 21
headings_in_fulltext: 21
text_poor_pages: []
open_gaps: 8
---

# Extraction audit — yin-2024-dcpf1-glutamicum

Yin, L., Xi, D., Shen, Y., Ding, N., Shao, Q., Qian, Y., and Fang, Y. (2024). *Rewiring Metabolic Flux
in Corynebacterium glutamicum Using a CRISPR/dCpf1-Based Bifunctional Regulation System.* J. Agric.
Food Chem. 72, 3077−3087. https://doi.org/10.1021/acs.jafc.3c08529. 11 PDF pages.

Built from the `tools/extract.py` draft, then corrected element by element. Everything the draft could
not do mechanically was resolved, and every draft marker it left behind is gone.

**This source gave the extractor far less trouble than the other four of the batch.** The text layer is
sound: no control characters, no unmapped glyphs, no mis-mapped mathematical fonts, no column
mis-ordering. The work was in four places — the headings, two false figure captions, the superscripts
in the tables, and five hyphens the draft closed up that belong open.

## Tools

| Element | Tool | Notes |
|---|---|---|
| Page count, page profile, rendering, body text | PyMuPDF 1.28.2 | text layer, two-column reading order by `tools/extract.py` |
| Tables | Docling 2.140.0 (OCR off) | structure and cell text; checked cell by cell against 200 dpi renders of pp. 2–3 |
| Figures | the figures' own embedded rasters, exported losslessly | 300 dpi at printed size for all four |
| Spot checks of printed form | PyMuPDF renders at 400–450 dpi | the aroG^S180^ superscript, the DCW formula, and the five hyphen decisions in reference titles |
| Cross-check | Docling 2.140.0 | per-page word comparison below |
| OCR | not needed | no page is text-poor; the thinnest, p. 11, still has 1006 characters |

## Per-page coverage

| Page | Chars | Images | Drawings | Fonts | read_via | Rendered |
|---|---|---|---|---|---|---|
| 1 | 5219 | 1 | 86 | 14 | text-layer | 200, 300 dpi |
| 2 | 5629 | 0 | 7 | 8 | text-layer + visual (Table 1) | 200, 300 dpi |
| 3 | 8134 | 0 | 8 | 9 | text-layer + visual (Table 2, DCW formula) | 200, 300, 450 dpi |
| 4 | 4305 | 1 | 4 | 8 | text-layer + visual (Fig. 1) | 200, 300 dpi |
| 5 | 4312 | 1 | 4 | 9 | text-layer + visual (Fig. 2) | 200, 300 dpi |
| 6 | 4370 | 1 | 4 | 8 | text-layer + visual (Fig. 3) | 200, 300, 400 dpi |
| 7 | 7531 | 0 | 3 | 7 | text-layer + visual (aroG^S180^) | 200, 300, 450 dpi |
| 8 | 4583 | 1 | 4 | 8 | text-layer + visual (Fig. 4) | 200, 300 dpi |
| 9 | 6270 | 0 | 13 | 11 | text-layer + visual (reference title hyphen) | 450 dpi crop |
| 10 | 8330 | 0 | 3 | 8 | text-layer + visual (reference title hyphen) | 450 dpi crop |
| 11 | 1006 | 0 | 3 | 8 | text-layer | — |

Every page carries 122 rotated characters: the ACS download stamp printed up the right margin
("Downloaded from pubs.acs.org/jafcau/article-pdf/… by WASHINGTON UNIV user on 27 October 2026"). It
is a margin stamp, not content, and was removed with the other running text.

## What was corrected, and why

1. **Headings.** The PDF has no outline, and this journal sets its headings run-in: `2.1. Bacterial
   Strains and Culture Condition.` is the first sentence of its own paragraph. The draft found six
   headings and swallowed the opening sentence of §2.3 into the heading line. All **21** printed
   headings are now markdown headings, with the body text separated from each: the title, ABSTRACT,
   KEYWORDS, 1. INTRODUCTION, 2. MATERIALS AND METHODS and §§2.1–2.6, 3. RESULTS AND DISCUSSION and
   §§3.1–3.4, ASSOCIATED CONTENT, Supporting Information, AUTHOR INFORMATION, ACKNOWLEDGMENTS and
   REFERENCES. The author byline, which the draft had marked as a heading, is body text. The five
   ACS sub-labels inside AUTHOR INFORMATION (Corresponding Authors, Authors, Author Contributions,
   Funding, Notes) are kept as body text, as printed in bold run-in form.
2. **Two false figure captions.** The draft turned two mid-sentence cross-references,
   "(Supporting Information Figure S1a,b)" and "(Supporting Information Figure S3c)", into caption
   blocks with their own files, splitting two sentences of §3.3 in half. Both sentences are rejoined
   and the two stub files are deleted. **Figures S1–S5 are supplementary and are not in `raw/`**
   (`gaps.md` item 1); only Figures 1–4 exist here.
3. **Superscripts and subscripts in the tables.** The text layer flattens them, so Table 1 came out
   with `Cm r`, `Km r`, `lacI q`, `aroG fbr`, `serA fbr`, `Ptrc`, `P11F`, `Ptac`, and the italic *gfp*
   and *rfp* split into "gf p" and "rf p". All were restored from 200 dpi renders of pp. 2–3 and
   written as `Cm^r^`, `P~trc~` and so on.
4. **The cell text of both tables was in `fulltext.md`.** §8.1.1 keeps tables in `tables/` and leaves
   only the caption and the path in the full text, so 694 words of table cells were removed from the
   page-2 and page-3 blocks — checked token by token against a copy taken first, so that only table
   vocabulary left (`pcrRNA` ×49, `derivative` ×24, `this study` ×24, `Km^r^` ×18 and so on). Two
   sentences of body text that the draft had buried **inside** those blocks were recovered and put
   back: the end of the Introduction's third paragraph, which runs from page 1 to page 2, and the
   sentence of §2.1 that the Table 2 header row had cut into ("Bacterial strains and plasmids used in
   this study are listed in Tables 1 and 2.").
5. **Four paragraphs broken by the layout were rejoined**, each marked inline: the Introduction
   paragraph split across pages 1–2; the sentence on page 1 that the journal's copyright stamp
   ("© 2024 American Chemical Society") was printed into the middle of; the first sentence of §2.3,
   which the run-in heading had separated from its own paragraph; and a sentence of §3.1 broken at a
   column end in the middle of the strain name *C. glutamicum* ATCC 13032::*rfp*::*gfp*.
6. **The same flattening in the body**, where it changes a name: the feedback-resistant DAHP synthase
   gene is printed ***aroG*^S180^** and came out of the text layer as `AroGS180`. Checked at 450 dpi
   and corrected. `OD562` was set as OD~562~ throughout, as the source prints it.

After this pass, `tools/extraction_check.py` reports 13 paragraphs ending without sentence
punctuation. Twelve are front matter printed that way — the author byline, the "Cite This" line, the
"ACCESS Metrics & More" line, the KEYWORDS list, the Received/Revised/Accepted/Published line and the
seven affiliation blocks — and the thirteenth ends in a reference superscript ("…γ-aminobutyrate
(GABA).5−7"). None is a real break.

## Caption census

| Element | Mentioned on pages | Captioned on page | File |
|---|---|---|---|
| Table 1 | 3 ("Tables 1 and 2") | 2 | `tables/table-1.md`, `tables/table-1.csv` |
| Table 2 | 3 | 3 | `tables/table-2.md`, `tables/table-2.csv` |
| Fig. 1 | 4 (1c, 1d) | 4 | `figures/fig-1.png`, `figures/fig-1.md` |
| Fig. 2 | 5 (2b, 2c, 2d) | 5 | `figures/fig-2.png`, `figures/fig-2.md` |
| Fig. 3 | 6–7 (3a, 3b, 3d, 3e) | 6 | `figures/fig-3.png`, `figures/fig-3.md` |
| Fig. 4 | 8–9 (4a, 4b, 4c, 4d, 4e) | 8 | `figures/fig-4.png`, `figures/fig-4.md` |
| Formula E1 (DCW) | 3 | run into the text, unnumbered | `equations.md` |

Every figure and table mentioned has a caption and a file, and every caption found is mentioned.
Figures S1–S5 and Table S1 are referred to and belong to the Supporting Information, which is not in
`raw/` (`gaps.md` item 1).

## Line-break hyphens

52 words were broken at a line end. 39 were decided by the document's own unbroken occurrences. The
remaining 13 occur only at the break; the draft closed up twelve of them and kept one. The decisions:

| Page | Broken as | Decision | Why |
|---|---|---|---|
| 1 | `encompass-ing` | encompassing | split word |
| 2 | `high-copy` | **high-copy** | compound modifier of "plasmids"; the draft had closed it up |
| 3 | `In-Fusion` | In-Fusion | product name (In-Fusion Seamless Cloning Kit, TaKaRa); the draft kept it |
| 3 | `over-lapped` | overlapped | split word |
| 3 | `spectropho-tometer` | spectrophotometer | split word |
| 4 | `trans-formation` | transformation | split word |
| 5 | `fluctua-tions` | fluctuations | split word |
| 9 | `by-production` | **by-production** | inside a reference title published as "suppressed succinate by-production by pckA inactivation"; checked at 450 dpi |
| 10 | `sacB-based` | **sacB-based** | gene name plus "-based", inside a reference title; checked at 450 dpi |
| 10 | `reprogram-ming` | reprogramming | split word |
| 10 | `Co-expression` | **Co-expression** | inside a reference title published as "Co-expression of feedback-resistant threonine dehydratase…"; checked at 450 dpi |
| 10 | `acetohy-droxy` | acetohydroxy | split word, in the same reference title |
| 10 | `phenylalanine-sensitive` | **phenylalanine-sensitive** | compound modifier of "DAHP synthase", inside a reference title |

The five in bold were restored; the other eight stand as the draft left them. Neither extraction tool
was allowed to arbitrate a hyphen (§8.1.4).

## Running headers and footers removed

Per page: `Article` ×11, `pubs.acs.org/JAFC` ×11, the DOI line ×11, `J. Agric. Food Chem. 2024, 72,
3077−3087` ×11, the rotated ACS download stamp ×11, `Journal of Agricultural and Food Chemistry` ×10,
and the page numbers 3077–3087. Nothing else was dropped.

## Docling cross-check (words per page)

| Page | Text layer | Docling | Only in text layer | Only in Docling | Resolution |
|---|---|---|---|---|---|
| 1 | 690 | 690 | 6 | 6 | identical count; the differences are header fragments |
| 2 | 782 | 294 | 488 | 0 | Docling routes Table 1 to its table extractor instead of the page text; the table is in `tables/` and the body text came from the text layer. No loss |
| 3 | 1226 | 1140 | 122 | 36 | same, for Table 2 |
| 4 | 600 | 598 | 16 | 14 | caption line breaks |
| 5 | 589 | 592 | 19 | 22 | caption line breaks |
| 6 | 582 | 559 | 23 | 0 | caption line breaks |
| 7 | 1086 | 1090 | 9 | 13 | no loss |
| 8 | 608 | 653 | 12 | 57 | Docling repeats the running header per column |
| 9 | 814 | 755 | 59 | 0 | reference list line breaks |
| 10 | 1089 | 1083 | 6 | 0 | no loss |
| 11 | 85 | 91 | 0 | 6 | header fragments |

No page shows a discrepancy that is not accounted for by the tables or by header handling.

## Image protocol

- True page count from PyMuPDF: 11. Pages rendered: 1–8 at 200 and 300 dpi, plus 400–450 dpi crops of
  pp. 3, 6, 7, 9 and 10 for the DCW formula, the aroG^S180^ superscript and the four reference-title
  hyphens. Pages 9–11 are the reference list and the back matter, and apart from those crops needed no
  render.
- 5 embedded rasters were exported losslessly. Four are Figures 1–4 (pp. 4, 5, 6, 8), kept as
  `figures/fig-1.png` … `fig-4.png`, each 300 dpi at its printed size. The fifth, on p. 1, is the
  journal's cover artwork for the issue — a farm scene with a protein structure inset — and carries no
  article content; it is not kept.
- Every figure panel was read, not just the captions. **The only values printed anywhere in the four
  figures are axis ticks, gene names and the significance marks `**`.** No bar, point or error bar
  carries a number, so no titer was taken from any figure; `gaps.md` item 2 records what that costs.
- Nothing was unreadable.

## Discrepancies found and how they were resolved

- **Table 1 against Figure 1d.** The `pcrRNA-G1 to G6` row lists five target distances for six
  plasmids; panel d's axis supplies the sixth, −66. Recorded (`gaps.md` item 3); the table is
  transcribed as printed.
- **Figure 1 caption against Figure 1d.** The caption says the crRNAs target "61−132 bp upstream"; the
  axis reads −66 as the shortest. Recorded (item 4).
- **Table 1 against everything else.** `pcrRNA-31` targets "*glyA*, *pick*, *gnd*"; every other mention
  writes *pyk*. Recorded (item 5), transcribed as printed.
- **Three figure labels printed inconsistently** — "Oemga", "sigH", "*arok*". Recorded (item 6),
  transcribed as printed.
- **No text–figure numeric conflict was found.** Every fold change in the body is consistent with the
  ranking of the corresponding figure panel; none could be checked against a value, because no bar is
  labelled (item 2).
