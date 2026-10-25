---
source: lu-2026-microbial-proteins
raw_file: "alternative proteins for food.pdf"
extracted: 2026-10-23
pages_total: 29
pages_processed: 29
figures_mentioned: 5
figures_extracted: 5
tables_mentioned: 2
tables_extracted: 2
equations_mentioned: 0
equations_extracted: 0
references_listed: 213
references_extracted: 213
headings_total: 50
headings_in_fulltext: 50
text_poor_pages: []
open_gaps: 14
---

# Completeness audit — Lu et al., *Microbial Production of Alternative Proteins for Food Applications* (CRFSFS, 2026)

Built from the draft of `tools/extract.py`, then completed by hand. Every draft marker it left has
been resolved; the decisions are below.

## Tools, by element type

| Element | Tool | Why |
|---|---|---|
| Page count, page profile, rendering, body text | PyMuPDF 1.28.2, via `tools/extract.py` | Text layer is complete on all 29 pages; two-column reading order, running heads removed |
| Table 1 (pp. 5-8, printed rotated over four pages) | PyMuPDF text layer read with rotated line coordinates, laid out by column band, verified against 200 dpi renders | A rotated four-page table defeats block extraction; Docling saw only the page-8 tail and merged its cells across rows |
| Table 2 (p. 21) | Docling 2.140.0 (OCR off), verified cell by cell against the 200 dpi render | Upright, ruled table; Docling's structure matched the render exactly |
| Figures 1-5 | PyMuPDF image extraction by xref, saved losslessly | Each figure is one embedded raster, 2050 px wide (about 300 dpi at printed size) |
| Figure reading | Visual reading of the extracted rasters at native resolution | All five are schematics whose labels exist only in the image |
| Cross-check of every word | Docling 2.140.0 (per-page word comparison), plus a script comparing every PDF token against the extraction | Independent reading order and de-hyphenation, used only to verify that nothing was lost |

Marker, MinerU, pdfplumber, camelot and OCR were not needed: the text layer is complete, no page is
scanned, and the two tables were handled as above. `tools/extract.py` ran with OCR enabled but found
no text-poor page to OCR.

## Per-page coverage

| Page | Chars | Images | Drawings | Fonts | Rotated chars | read_via | Rendered |
|---|---|---|---|---|---|---|---|
| 1 | 3764 | 0 | 191 | 7 | 0 | text-layer | 200, 300 dpi |
| 2 | 4017 | 1 | 3 | 5 | 0 | text-layer | 200, 300 dpi |
| 3 | 1777 | 1 | 3 | 4 | 0 | text-layer | 200, 300 dpi |
| 4 | 6615 | 0 | 5 | 6 | 0 | text-layer | - |
| 5 | 2354 | 0 | 5 | 4 | 2288 | text-layer | 200, 300 dpi |
| 6 | 1656 | 0 | 5 | 4 | 1590 | text-layer | 200, 300 dpi |
| 7 | 1544 | 0 | 5 | 5 | 1478 | text-layer | 200, 300 dpi |
| 8 | 3873 | 0 | 7 | 5 | 648 | text-layer | 200, 300 dpi |
| 9 | 6591 | 0 | 5 | 5 | 0 | text-layer | - |
| 10 | 6821 | 0 | 4 | 6 | 0 | text-layer | - |
| 11 | 6507 | 0 | 5 | 7 | 0 | text-layer | - |
| 12 | 6603 | 0 | 5 | 4 | 0 | text-layer | - |
| 13 | 6664 | 0 | 4 | 4 | 0 | text-layer | - |
| 14 | 1969 | 1 | 2 | 4 | 0 | text-layer | 200, 300 dpi |
| 15 | 6583 | 0 | 4 | 4 | 0 | text-layer | - |
| 16 | 6697 | 0 | 4 | 5 | 0 | text-layer | - |
| 17 | 7235 | 0 | 2 | 5 | 0 | text-layer | - |
| 18 | 6637 | 0 | 5 | 4 | 0 | text-layer | - |
| 19 | 3869 | 1 | 3 | 5 | 0 | text-layer | 200, 300 dpi |
| 20 | 6639 | 0 | 5 | 4 | 0 | text-layer | - |
| 21 | 4568 | 0 | 6 | 4 | 0 | text-layer | 200, 300 dpi |
| 22 | 3802 | 1 | 4 | 4 | 0 | text-layer | 200, 300 dpi |
| 23 | 6357 | 0 | 4 | 4 | 0 | text-layer | - |
| 24 | 7269 | 0 | 1 | 4 | 0 | text-layer | - |
| 25 | 7695 | 0 | 1 | 3 | 0 | text-layer | - |
| 26 | 7576 | 0 | 1 | 3 | 0 | text-layer | - |
| 27 | 7385 | 0 | 1 | 3 | 0 | text-layer | - |
| 28 | 7536 | 0 | 1 | 3 | 0 | text-layer | - |
| 29 | 6114 | 0 | 1 | 3 | 0 | text-layer | - |

## Removed running text

- 28× `Comprehensive Reviews in Food Science and Food Safety, 2026` (the footer; page 1 instead
  carries the full citation line `… 2026; 25:e70584 https://doi.org/10.1111/1541-4337.70584`,
  which is kept)
- 29× the page footer `N of 30`, one per page
- On pages 6, 7 and 8, the repeated table running head `TABLE 1 | (Continued)`, the repeated column
  header row of Table 1, and the `(Continues)` marker at the foot of pages 5, 6 and 7. These are
  noted in `tables/table-1.md` and not repeated in the table itself.

Nothing else was dropped.

## Caption census

| Element | Mentioned in text on pages | Captioned on page | Extracted file |
|---|---|---|---|
| Figure 1 | 2 | 2 | `figures/fig-1.md` + `.png` |
| Figure 2 | 2, 3, 4, 8, 9, 11 | 3 | `figures/fig-2.md` + `.png` |
| Figure 3 | 13, 14, 15, 17 | 14 | `figures/fig-3.md` + `.png` |
| Figure 4 | 18, 19 | 19 | `figures/fig-4.md` + `.png` |
| Figure 5 | 21, 22 | 22 | `figures/fig-5.md` + `.png` |
| Table 1 | 4, 8, 9, 10, 11, 12, 13 (plus the running head on 5-8) | 5 (continued 6, 7, 8) | `tables/table-1.md` + `.csv` |
| Table 2 | 20, 21 | 21 | `tables/table-2.md` + `.csv` |

Every mentioned figure and table has a caption and a file, and every caption found is mentioned.
No equation is mentioned or printed (see `equations.md`).

## Headings

All 50 headings of the article are present in `fulltext.md` with the article's own numbering: the
title, §1 and its two subsections, §2 with six subsections and twelve sub-subsections, §3 with six
subsections and three sub-subsections, §4 with five subsections and three sub-subsections, §5, and
the four back-matter headings (Author Contributions, Acknowledgments, Conflicts of Interest,
References). The run-in headings of §4.5.2 (`4.5.2.1 European Union.`, `4.5.2.2 United States.` and
the rest) are printed inline at the start of their paragraph and are kept that way, not promoted to
markdown headings; the PDF outline does not list them either.

## Reference list

213 entries, one per line. The draft builder's mechanical split produced 162, because it splits at
`Surname, X.` and the list also contains corporate and document authors (EFSA, FAO, FDA, FSANZ,
ANVISA, NHC, Health Canada, Singapore Food Agency, Thailand FDA, UK FSA, USDA, GFI India, Green
Queen, New Culture, Oobli, Perfect Day, Remilk, FoodNavigator-USA, BBC News, CFSA, CIRS/CFSN,
Keller and Heckman, EC 2015/2283, UK Legislation, and fifteen `GRAS Notice (GRN) No. …` entries),
which run on inside a personal-author entry. The split was redone to start a new entry at those
too, and the result was checked against the PDF itself: entry starts were detected on pages 24-29
from the line gaps of the printed list (entries are separated by a 14 pt gap against a 10 pt line
pitch, with no hanging indent). The two lists agree on 213 entries; the only differences are three
artefacts of the geometric detector (two entries that begin mid-line, and the final entry, which
has no following gap).

## Text fidelity (§8.1.4)

**Line-break hyphens.** 270 line-break hyphens; 203 were decided by the document's own unbroken
occurrences. `tools/extraction_check.py` reported one error, which was fixed: p. 9
`low-cell-density` had been glued to `low-celldensity`, although the article prints the compound
unbroken elsewhere. The 67 the document cannot settle were each decided by hand and are listed
below with the reason.

Kept as compounds (standard in the field, or the article's own style elsewhere):
`taste-receptor`, `time-consuming`, `three-dimensional`, `waste-derived`, `salting-out`,
`research-grade`, `systems-level`, `process-induced`, `short-read`, `precision-breeding`,
`cell-culture-derived`, `laboratory-scale`, `carry-over`, `Repeats-associated` (in "Clustered
Regularly Interspaced Short Palindromic Repeats-associated protein 9"), `aspartate-β-semialdehyde`.
`non-covalently` was closed up to `noncovalently`, because the article writes the unprefixed form
in fifteen other places (`nonanimal`, `nonbinding`, `nonglycosylated`, `nonmisleading`, …) and
hyphenates only `non-animal` once.

Closed up as split words (no compound reading): `cultivat-ing`, `summa-rize`, `syn-thesize`,
`flavo-rants`, `kilo-daltons`, `intrigu-ing`, `collabo-rates`, `exacer-bates`, `ser-iculture`,
`combi-natorial`, `inser-tion`, `hemo-protein`, `dele-tions`, `mathemat-ical`, `diges-tion`,
`compro-mise`, `challeng-ing`, `influ-enced`, `epi-topes`, `metage-nomic`, `comple-ment`,
`diver-gent`, `inconsis-tencies`, `commer-cialize`, `recog-nition`, `demon-strations`,
`trans-lation`, `Mono-clonal`, `Combi-natorial`, `Microfiltra-tion`, `Encephalopa-thy`,
`Rev-olutionize`, `Mech-anistic`.

Uppercase breaks, each decided individually: `μ-STAT`, `OUC-CglA`, `Taste-Modifying` and
`High-Activity` keep their hyphen (they are names and title-case compounds); `Single- and
Dual-Gene` in a reference title is a suspended hyphen and keeps it.

The remaining 19 undecidable cases are all inside URLs in the reference list, where a hyphen at a
line end is ambiguous with a hyphen in the path. Each was resolved against the URL's own structure
(`pt-br`, `para-comprovar`, `agrifood-economics`, `sh-proxy`, `food-ingredients-packaging`,
`industrial-scale-precision-fermentation-lines`, `food-standards-code`,
`framework-for-a-sustainable-food-future`, `gras-precision-fermentation-lactoferrin`,
`health-canada`, `genetically-modified-foods-other-novel-foods`, `gras-for-new-culture-animal-free-casein`,
`novel-sweet-protein-platform`, `non-animal-real-dairy-protein`, `cat2-health-products`,
`regulated-products`, `formal-agreement-regulate-cell-cultured-food-products`), and the
intra-token break in the `srsltid` query parameter of the Oobli URL was closed up. Line-end spaces
inside URLs (the typesetter breaks long URLs after punctuation) were removed so that every URL is
one token; this is the only place where the extraction removes spaces the text layer contains.

**Paragraphs.** 18 paragraphs ended mid-sentence in the draft. Nine were genuine breaks across a
page and are now joined, each marked inline with `<!-- page N continues this paragraph -->`: the
breaks at pages 2, 10, 11, 15, 19, 21 and the three in §2.4.2/§2.5. Four are front matter printed
without final punctuation and are left as they are: the author list, the affiliation line, the
received/revised/accepted line and the keyword line on page 1; the checker still reports these four
as warnings, which is correct. The remaining five were fragments of Table 2's cells on page 21,
removed as described below.

The Table 2 cells had been interleaved with the page's body text by the two-column reader, because
the table spans both columns above the text. They are removed from `fulltext.md` — the table is
held, complete and in order, in `tables/table-2.md` and `.csv` — and the two body paragraphs they
had split ("…labeling requirements and, where relevant, postmarket monitoring obligations…" and
"…these updates establish a more systematic and rigorous technical framework…") are joined.

**Glyph artefacts.** No U+FFFD remained. The draft closed up 475 spacing artefacts (`word ,`,
`( x`, spaced primes). Four `U+2011` non-breaking hyphens had a stray space before them
(`Plant ‑Based`, `Cell ‑Cultured`, `Self ‑Assessment`); the space was removed after checking the
300 dpi renders of pages 24-28, where the words are set solid.

Two further artefacts were found by the quote check after the wiki pages were written, and both are
fixed in `fulltext.md`:

- **The degree sign is mis-mapped in the text layer.** All five temperatures came out as
  `U+25E6` WHITE BULLET (`35◦C`, `37◦C`, `90◦C`, `8◦C`, `20◦C`). A 400 dpi crop of page 4 shows the
  page printing "biomass at 35°C", a true degree sign, so each was replaced with `U+00B0`. The
  spacing is kept as printed (`35°C`, not `35 °C`), since the article sets them solid.
- **A numeric range broken at a line end.** The PDF text layer holds `2–\n10 amino acids` on page 9;
  the draft left it as `2– 10`, and it is now closed to `2–10`. This is the same class of defect as
  a line-break hyphen, in a range rather than a word.

## Cross-checks and how they were resolved

- **Every PDF token against the extraction.** A script compared all 22,083 word tokens of the PDF
  text layer with `fulltext.md` plus the two table files. After the table, hyphen and paragraph
  work, no token is unaccounted for: the 813 differences are all explained classes — running heads
  and footers (removed deliberately), repeated table headers, and fragments of words that
  de-hyphenation joined.
- **Docling word comparison per page.** The largest divergences were pages 5-7 (Docling read the
  rotated Table 1 as 2-14 words; the text layer holds it in full), pages 12-21 (column order around
  figures and the table) and page 26 (Docling read the GRAS URL block as 193 extra tokens by
  splitting URLs). In every case the text layer was verified against the render and kept. Docling
  was never used to arbitrate a hyphen (§8.1.4).
- **Table 1 against the renders.** All 29 data rows were laid out from rotated coordinates and read
  against the 200 dpi renders of pages 5-8, row by row. Merged category cells, the empty strategy
  cells and the single-value cells against two hosts are as printed; they are listed in `gaps.md`.
- **Table 2 against the render.** All six rows and four columns match Docling's structure exactly.
- **Table 1 numbers against the text.** Every one of its titers except 201 mg/L (silk protein,
  Connor et al. 2023) occurs in the body text with the same value; the text gives that study only
  in relative terms. No numeric disagreement was found between the table and the text.
- **Figures against the text.** All five figures were read panel by panel. Three mismatches matter
  and are in the register: the thaumatin host (Table 1 vs §2.2.1), the EU approval status (Figure 5
  vs Table 2 and §4.5.2.1) and the US casein approval status (§2.3.1 and Table 2 vs §4.5.2.2 and
  Figure 5). The rest — figure-only proteins and hosts, caption wording — are in `gaps.md` and on
  the source page.
- **Quotations on the wiki pages, after they were written** (§8.1 step 10). The quote check compared
  275 quotations against this extraction and found six that were not verbatim. Four were quotations
  of mine that had silently dropped an author-year citation printed inside the quoted parenthesis
  (for example "(2 mg/L; Ito et al. 2007)" quoted as "(2 mg/L)"); each now carries an ellipsis. Two
  were the extraction defects described above, found this way and fixed here. Nothing else diverged,
  and the check is now clean for this source.
- **Page count.** 29 pages in the file; the footers number them "N of 30". Nothing readable is
  missing (the reference list ends at its last alphabetical entry), but the 30th page of the
  published article is not in `raw/`. Recorded in `gaps.md`.

## Image protocol

- True page count from PyMuPDF: 29.
- Pages rendered at 200 and 300 dpi: 1, 2, 3, 5, 6, 7, 8, 14, 19, 21, 22 — page 1 for its 191
  vector drawings (the journal banner), pages 2, 3, 14, 19 and 22 for their figures, pages 5-8 for
  the rotated Table 1, page 21 for Table 2. The renders stay in the scratchpad.
- Embedded rasters exported losslessly: 5, one per figure; these are the `figures/fig-N.png` files.
- No page is scanned, no page has under 200 extractable characters, and no OCR was needed.
- Nothing was unreadable.
