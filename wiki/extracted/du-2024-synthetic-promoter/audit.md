---
source: "du-2024-synthetic-promoter"
raw_file: "15 synthetic promoter e.coli.pdf"
extracted: 2026-10-27
pages_total: 16
pages_processed: 16
figures_mentioned: 4
figures_extracted: 4
tables_mentioned: 1
tables_extracted: 1
equations_mentioned: 15
equations_extracted: 15
references_listed: 37
references_extracted: 37
headings_total: 40
headings_in_fulltext: 40
text_poor_pages: []
open_gaps: 13
---

# Extraction audit — du-2024-synthetic-promoter

Du, Q., Poon, M.N., Zeng, X., Zhang, P., Wei, Z., Wang, H., Wang, Y., Wei, L., and Wang, X. (2024).
*Synthetic promoter design in Escherichia coli based on multinomial diffusion model.* iScience 27,
111207. https://doi.org/10.1016/j.isci.2024.111207. Open access, 16 PDF pages.

Built from the `tools/extract.py` draft, then corrected element by element. Everything the draft could
not do mechanically was resolved, and every draft marker it left behind is gone.

## Tools

| Element | Tool | Notes |
|---|---|---|
| Page count, page profile, rendering, lossless image export | PyMuPDF 1.28.2 | |
| Body text, reading order, headings, captions | PyMuPDF text layer via `tools/extract.py` | two-column reading order; running headers and footers removed |
| References | PyMuPDF text layer, re-read column by column (scratchpad script) | the draft read the 4-column list on pp. 9–10 in the wrong order and found 1 entry where there are 37 |
| Key resources table | 300 dpi page renders, transcribed by hand | the text layer interleaves the cells; Docling returned 5 words for p. 11 |
| Equations | 300 dpi page renders, transcribed by hand to LaTeX | the math fonts are not mapped to Unicode (see below) |
| Figures | the figures' own embedded rasters, exported losslessly (300 dpi at printed size); panel 3D re-rendered at 600 dpi to read its cell labels | |
| Tables cross-check | Docling 2.140.0 (OCR off) | per-page word comparison below |
| OCR | not needed | no page is text-poor |

## Per-page coverage

| Page | Chars | Images | Drawings | Fonts | read_via | Rendered |
|---|---|---|---|---|---|---|
| 1 | 629 | 2 | 36 | 9 | text-layer | 200, 300 dpi |
| 2 | 5260 | 1 | 31 | 11 | text-layer | 200, 300 dpi |
| 3 | 3587 | 1 | 9 | 17 | text-layer + visual (Fig. 1) | 200, 300 dpi |
| 4 | 7350 | 0 | 9 | 10 | text-layer + visual (minus signs) | 300 dpi |
| 5 | 2145 | 1 | 9 | 10 | text-layer + visual (Fig. 2) | 200, 300 dpi |
| 6 | 6664 | 0 | 9 | 16 | text-layer + visual (equation E1) | 300 dpi |
| 7 | 2048 | 1 | 9 | 10 | text-layer + visual (Fig. 3) | 200, 300, 600, 700 dpi |
| 8 | 3602 | 1 | 9 | 12 | text-layer + visual (Fig. 4) | 200, 300 dpi |
| 9 | 4178 | 0 | 9 | 13 | text-layer (references re-read by column) | 300 dpi |
| 10 | 6490 | 0 | 9 | 10 | text-layer (references re-read by column) | — |
| 11 | 2328 | 0 | 190 | 9 | **visual** (key resources table) | 300 dpi |
| 12 | 4120 | 0 | 23 | 23 | text-layer + **visual** (all equations and inline maths) | 300 dpi |
| 13 | 5591 | 0 | 27 | 12 | text-layer | — |
| 14 | 4627 | 0 | 19 | 14 | text-layer + visual (equations E10–E13) | 300 dpi |
| 15 | 5111 | 0 | 11 | 13 | text-layer + visual (equation E14, primes, °C) | 300 dpi |
| 16 | 1835 | 0 | 9 | 10 | text-layer | — |

No page has fewer than ~200 extractable characters, so none was OCRed.

## The text layer's encoding, and what was done about it

This is the decisive finding of the extraction. The PDF's text layer is complete but **lossy in ways
that change what the source says**, and the losses are invisible to a character count. Three classes:

1. **Control characters for real glyphs.** 103 characters in the range U+0002–U+000B stand for glyphs
   the fonts never map: `U+0002` = the minus sign (and, in the reference font, the acute accent),
   `U+0003` = the en dash and the ™ mark, `U+0004`–`U+000B` = bullet dingbats and the growing brackets
   of the display equations, `U+0006` = the degree sign. The draft left them in place. **All 103 were
   resolved against 300 dpi renders of their pages; none is left in `fulltext.md`.** The ones that
   change meaning in prose: 20 dropped minus signs (16 in "−10 region" / "−35 region", plus "from
   −50 to −1", "number set to −50" and "set to −1,000"); 4 dropped en dashes in `N1–N4`, `R1–R4`,
   `C1–C4`; `70 °C`; and `mean ± SD`, which the text layer prints as "mean G SD", twice. The rest are
   the brackets and operators of the display equations, handled under point 2.
2. **Look-alike letters in the mathematics.** On pp. 3, 12, 14 and 15 the maths fonts map round brackets
   to `ð`/`Þ`, the vertical bar to `j`, `θ` to `q`, `β` to `b`, `α` to `a`, `μ` to `m`, `ψ` to `c`, `∏`
   to `Y`, `≥` to `R`, `×` to `3` and `′` to `0`. The draft's text for the whole "MDM training process"
   section was therefore unreadable as mathematics. Every display equation and every run of inline
   maths on those pages was re-read from the renders and rewritten; the 15 display equations are in
   `fulltext.md` as `$$` blocks tagged `read_via: visual`, and in `equations.md` with their symbol
   definitions. The prime-as-zero mapping also hit ordinary prose: "5′ end" printed as "50 end",
   "3′ end" as "30 end", and all six primer sequences (`5′-…-3′`) as `50-…-30`; "200 μl" came out as
   "200 ml". Each was fixed against the render of p. 15. Two more of the same kind outside the maths:
   "4⁵⁰" printed as "450" (p. 2, the size of the 50 bp sequence space) and "σ70 promoters" as "s70 promoters"
   (p. 3).
3. **Cell order.** The key resources table's cells come out of the text layer interleaved with the
   wrong resource names. It was transcribed from the render instead and is not re-typed in
   `fulltext.md` (`tables/table-1.md`, `tables/table-1.csv`).

Two further mechanical repairs: 22 URLs in the reference list were broken by line wraps (`https://doi.
org/…`) and were closed up; the running footer "iScience 27, 111207, November 15, 2024 9" had been
welded onto reference 37 and was removed.

## Caption census

| Element | Mentioned on pages | Captioned on page | File |
|---|---|---|---|
| Fig. 1 | 2, 13 | 3 | `figures/fig-1.png`, `figures/fig-1.md` |
| Fig. 2 | 4 (2A, 2B, 2C), 5 (2D, 2E, 2F) | 5 | `figures/fig-2.png`, `figures/fig-2.md` |
| Fig. 3 | 6 (3B, 3C, 3D), 7 | 7 | `figures/fig-3.png`, `figures/fig-3.md` |
| Fig. 4 | 7 | 8 | `figures/fig-4.png`, `figures/fig-4.md` |
| Key resources table | 9 (twice, in Data and code availability), 16 (twice) | 11 (section heading only; no caption line) | `tables/table-1.md`, `tables/table-1.csv` |
| Equation 1 (E1) | p. 3 | numbered `(Equation 1)` on p. 3 | `equations.md` |
| Equations E2–E15 | pp. 6, 12, 14, 15 | unnumbered in the source | `equations.md` |

Every figure mentioned has a caption and a file, and every caption found is mentioned. Figures S1, S3,
S4, S5, S6, S7 and Tables S1, S2 are referred to but belong to the supplemental information, which is
not in `raw/` (`gaps.md`).

## Headings

The PDF outline has 41 entries. The first, `ELS_ISCI111207_annotate_v27i11.pdf`, is the production
filename and not a heading in the document, so **40** headings were expected. All 40 are in
`fulltext.md`. The article title was present as body text on pp. 1 and 2 but not as a heading; it is
now the `##` heading of the page-2 block (the page-1 cover repetition is left as body text).
`STAR★METHODS` appears twice, once as the outline list printed on p. 9 and once as the section itself
on p. 11; both are kept. The outline spells the star as `★`, which the text layer returns as `+`; it
was restored.

## Line-break hyphens

89 words were broken at a line end. 74 were decided by the document's own unbroken occurrences. The
remaining 15 occur only at the break, and were decided as follows:

| Page | Broken as | Decision | Why |
|---|---|---|---|
| 2 | `do-mains` | domains | split word |
| 4 | `dissimi-larity` | dissimilarity | split word |
| 6 | `con-verted` | converted | split word |
| 6 | `tradi-tional` | traditional | split word |
| 6 | `pre-serve` | preserve | split word |
| 6 | `accu-rately` | accurately | split word |
| 6 | `ribo-somal` | ribosomal | split word |
| 8 | `promoter-design` | promoter-design | inside the Benchling URL `…-synthetic-promoter-design-in-…`; the hyphen is part of the address |
| 9 | `Insti-tute` | Institute | split word ("Guoqiang Institute") |
| 10 | `AI-empowered` | AI-empowered | the published title of reference 28 is "GPro: generative AI-empowered toolkit for promoter design"; the hyphen is part of the compound |
| 11 | `design-in` | design-in | inside the same Benchling URL |
| 11 | `multinomial-diffusion` | multinomial-diffusion | inside the same Benchling URL |
| 13 | `recti-fied` | rectified | split word |
| 13 | `encap-sulated` | encapsulated | split word |
| 15 | `ex-tracted` | extracted | split word |

The draft had joined all 15. The four URL cases were therefore wrong and were restored by checking the
address against its printing in the key resources table (p. 11), where it is set over five lines with
its hyphens intact. One further unresolved break, `AI- empowered` in reference 28, and one,
`cis- regulatory` on p. 4, were closed to `AI-empowered` and `cis-regulatory`.

## Running headers and footers removed

Per page: `iScience` ×16, `ll` ×16, `iScience 27, 111207, November 15, 2024` ×14, and the page numbers
1–15. A further 23 stray `Article` / `OPEN ACCESS` lines that the draft had left inside page blocks
were removed. Nothing else was dropped.

## Docling cross-check (words per page)

| Page | Text layer | Docling | Only in text layer | Only in Docling | Resolution |
|---|---|---|---|---|---|
| 1 | 90 | 88 | 4 | 2 | cover-page fragments; no loss |
| 2 | 713 | 686 | 27 | 0 | Docling drops the author affiliation superscripts |
| 3 | 532 | 507 | 28 | 3 | figure caption split differently |
| 4 | 1055 | 1189 | 2 | 136 | Docling repeats the running header per column; text layer used |
| 5 | 297 | 153 | 145 | 1 | Docling drops most of the Figure 2 caption; text layer used |
| 6 | 1013 | 1006 | 9 | 2 | equation fragments; render used for the equation |
| 7 | 302 | 296 | 6 | 0 | no loss |
| 8 | 496 | 490 | 6 | 0 | no loss |
| 9 | 1508 | 595 | 915 | 2 | Docling loses the 4-column reference list; references re-read by column |
| 10 | 0 | 902 | 0 | 902 | the text layer returns p. 10 empty because the references there are in the p. 9 content stream; the reference re-read covers both pages and recovered all 37 entries |
| 11 | 321 | 5 | 316 | 0 | neither tool reads the key resources table correctly; transcribed from the render |
| 12 | 677 | 586 | 120 | 29 | the equations; both tools fail on the maths fonts; renders used |
| 13 | 823 | 784 | 43 | 4 | no loss |
| 14 | 702 | 672 | 39 | 9 | equation fragments; renders used |
| 15 | 771 | 758 | 14 | 1 | equation fragment; render used |
| 16 | 254 | 251 | 3 | 0 | no loss |

Neither tool was allowed to arbitrate a hyphen (§8.1.4).

## Image protocol

- True page count from PyMuPDF: 16. Pages rendered: 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 14, 15 — at
  200 dpi for figure overviews and 300 dpi for every passage of small text, quoted text, labelled
  values and mathematics; Fig. 3 panel D at 600 dpi and Fig. 3 panel C at 700 dpi to read their labels
  and colour-bar ticks. Pages 10, 13 and 16 are plain body text and needed no render.
- 7 embedded rasters were exported losslessly. Four are the figures (pp. 3, 5, 7, 8) and are kept as
  `figures/fig-1.png` … `fig-4.png`, each 300 dpi at its printed size. The other three are the journal
  logo and the Cell Press mark on pp. 1–2 and carry no content.
- Every figure panel was read, not just the captions. The only labelled numeric values anywhere in the
  four figures are: Fig. 2F `p = 1.7 × 10⁻¹⁶`; Fig. 2B's bracket `16 ∼ 18`; Fig. 3B `13bp`, `50bp`,
  `6 × 6 = 36 pairs`; and the 35 drawn cells of Fig. 3D, all of which are transcribed in
  `figures/fig-3.md`. No value was estimated from a bar height, a point position or a colour.
- Nothing was unreadable.

## Discrepancies found and how they were resolved

- **Text vs. figure, Fig. 3D.** The text claims 24/36 motif pairs; the panel draws 35 cells and leaves
  (306, 306) blank, of which 23 are positive. Not resolvable from the article; recorded in `gaps.md`
  and on the figure page, nothing corrected.
- **Text vs. figure, Fig. 3C.** The method fixes the heat-map range at 5.5–18; the panel's three colour
  bars run 0–12. Recorded; nothing corrected.
- **Caption vs. axis, Fig. 3A.** "intra class diversity" against the axis label "Inner Distance".
  Recorded.
- **Body vs. caption, Fig. 4.** The body calls the random controls R1–R4, the caption and axis C1–C4.
  Recorded.
- **Equation vs. its own sentence, p. 12.** The second display equation prints `q(x_t|x_{t−1})` where
  the sentence introducing it defines the distribution of `x_t` by `x_0`. Transcribed as printed, with
  an inline note; recorded.
- **Reference numbering, p. 11 vs. pp. 9–10.** The key resources table's superscripts belong to a
  different numbering from the article's own reference list; the body text uses the reference list's.
  Transcribed as printed; recorded.
- **taxid, p. 4 vs. p. 14.** The Results give the BLAST organism as *E. coli* K12 MG1655
  (taxid:83333); STAR Methods give *Escherichia coli* MG1655 (taxid:511145). Both transcribed as
  printed; recorded.
- **Epoch count, p. 4 vs. p. 4.** MDM and DDSM are said to be trained for 100 epochs and, two
  paragraphs later, for 200. Recorded.
- **A sentence printed twice on p. 6**, in two versions, both saying the same thing. Verified against
  the render as a printing in the published text, not an extraction artefact. Recorded.
- **Two printed typos kept verbatim:** "Dirichlet diffusion **sore** model" (key resources table) and
  the Figure 2 panel title "**Seuqence** logos".

## `tools/extraction_check.py`

Run on 2026-10-27: **0 errors, 2 warning groups**, both inspected.

- `hyphens` (12 cases the PDF cannot settle): every one is listed with its decision in the
  "Line-break hyphens" table above.
- `paragraphs` (21 blocks that end without sentence punctuation): 6 are front matter printed that way
  — the title line, the short author list of the cover page, the three Highlights, the numbered author
  list of p. 2 and the "Received / Revised / Accepted / Published" line — and 15 are display-equation
  blocks, which end with `$$`. The three paragraphs that really were broken by a page break (p. 2 → 3,
  p. 3 → 4, p. 4 → 5) have been joined and are marked inline with
  `<!-- page N continues this paragraph | read_via: text-layer -->`; in each case the next page's
  running header (`Article`, `OPEN ACCESS`) had been welded onto the continuation and was removed.
