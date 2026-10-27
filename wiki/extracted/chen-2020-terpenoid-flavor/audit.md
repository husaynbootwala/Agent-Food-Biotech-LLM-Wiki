---
source: "chen-2020-terpenoid-flavor"
raw_file: "12 terpenoid flavor and fragrance.pdf"
extracted: 2026-10-26
pages_total: 13
pages_processed: 13
figures_mentioned: 3
figures_extracted: 3
tables_mentioned: 2
tables_extracted: 2
equations_mentioned: 0
equations_extracted: 0
references_listed: 131
references_extracted: 131
headings_total: 15
headings_in_fulltext: 15
text_poor_pages: []
open_gaps: 12
---

# Extraction audit — chen-2020-terpenoid-flavor

Built from the draft of `tools/extract.py`, then completed by hand: every draft marker the tool left
behind was resolved against the PDF, the renders and the exported rasters. Counts above are verified,
not mechanical.

## Tools

| Element | Tool | Notes |
|---|---|---|
| Page count, page profile, rendering, body text | PyMuPDF 1.28.2 | text layer; multi-column reading order by `tools/extract.py`, corrected by hand (see "Reading order" below) |
| Tables | Docling 2.140.0 (OCR off) | structure only; every cell re-read on the 300 dpi renders of pp. 2–3 and corrected |
| Cross-check of the text layer | Docling 2.140.0 | per-page word comparison below |
| Figures | PyMuPDF lossless raster export | the three figures are embedded rasters; no crop or re-render was needed |
| Typography decisions (hyphens, primes, dashes) | PyMuPDF text layer + 400 dpi crops | each case decided against the document itself, §8.1.4 |
| OCR | not needed | no text-poor page; the lowest character count is p. 13 (615 chars, the last page of references) |

## Per-page coverage

| Page | Chars | Images | Drawings | Fonts | read_via | Rendered |
|---|---|---|---|---|---|---|
| 1 | 5152 | 1 | 94 | 17 | text-layer | 200, 300 dpi |
| 2 | 5599 | 1 | 20 | 12 | text-layer (Fig. 1 visual) | 200, 300 dpi |
| 3 | 5543 | 0 | 15 | 13 | text-layer (Table 2 visual) | 200, 300 dpi |
| 4 | 3579 | 2 | 13 | 10 | text-layer (Figs. 2–3 visual) | 200, 300 dpi |
| 5 | 7586 | 0 | 11 | 10 | text-layer | - |
| 6 | 7561 | 0 | 11 | 10 | text-layer | 400 dpi crop ("2- and 4- fold") |
| 7 | 7485 | 0 | 11 | 10 | text-layer | 200 dpi (reading-order check) |
| 8 | 7551 | 0 | 11 | 11 | text-layer | - |
| 9 | 6888 | 0 | 26 | 17 | text-layer | - |
| 10 | 8146 | 0 | 11 | 10 | text-layer | - |
| 11 | 7978 | 0 | 11 | 13 | text-layer | - |
| 12 | 8115 | 0 | 11 | 12 | text-layer | - |
| 13 | 615 | 0 | 11 | 9 | text-layer | - |

The "drawings" on every page are the journal's rules and the ■ section bullets; on p. 1 the 94
drawings are the ACS cover furniture (ACCESS / Metrics & More / Article Recommendations badges), and
on p. 9 the 26 are the section bullets of AUTHOR INFORMATION / ABBREVIATIONS USED / REFERENCES. None
of them carries text that the text layer lacks, checked on the renders of pp. 1–4 and p. 7.

## Removed running text

Removed from `fulltext.md` and recorded here: `Review` (13×), `pubs.acs.org/JAFC` (13×),
`https://dx.doi.org/10.1021/acs.jafc.9b06203` (13×), `J. Agric. Food Chem. 2020, 68, 10252−10264`
(13×), the margin download stamp `Downloaded from pubs.acs.org/jafcau/article-pdf/68/38/10252/…`
(13×), `Journal of Agricultural and Food Chemistry` (12×), and the printed page numbers
10252–10264 (1× each). The bare reference-number stamps the extractor also stripped (`6`, `87`, `42`,
…) are the superscript citation markers of the Table 2 "refs" column, which survive in `table-2.md`.

## Caption census

Mention pages are the page blocks of `fulltext.md`, counting the body text only and not the caption
lines; a paragraph joined across a page break (see "Reading order") is counted under the page it
begins on.

| Element | Mentioned on pages (count) | Captioned on page | File |
|---|---|---|---|
| Figure 1 | 2 (×3) | 2 | `figures/fig-1.md` + `fig-1.png` |
| Figure 2 | 3 (×3) | 4 | `figures/fig-2.md` + `fig-2.png` |
| Figure 3 | 3 (×1), 5 (×3), 7 (×2) | 4 | `figures/fig-3.md` + `fig-3.png` |
| Table 1 | 2 (×3) | 2 | `tables/table-1.md` + `.csv` |
| Table 2 | 2 (×1), 3 (×2), 5 (×1), 6 (×3), 7 (×3), 8 (×2) | 3 | `tables/table-2.md` + `.csv` |

Every mentioned figure and table has a caption and a file, and every caption found is mentioned in
the text. No equation is mentioned or printed (see `equations.md`).

## Headings

All 15 printed headings are in `fulltext.md`. The article uses ACS run-in headings, so they were
identified from the PDF's own fonts rather than from the layout: level 1 is set in the 10.5 pt bold
face and marked with ■, level 2 in the 10 pt bold face, level 3 in the 10 pt bold-italic face, and
the three author-block headings in a 9.5 pt bold face.

| Printed heading | Page | In fulltext |
|---|---|---|
| ■INTRODUCTION | 1 | ✓ |
| Pathway Design. | 2 | ✓ |
| Biosynthesis of the Building Blocks: IPP and DMAPP. | 2 | ✓ |
| Diversification of Terpenoid Structures. | 3 | ✓ |
| Balance the Biosynthetic Pathway. | 5 | ✓ |
| Transcriptional Control. | 5 | ✓ |
| Translational and Post-Translational Control and Enzyme Engineering. | 6 | ✓ |
| Genomic and Strain Optimization. | 7 | ✓ |
| ■OUTLOOK | 8 | ✓ |
| ■AUTHOR INFORMATION | 9 | ✓ |
| Corresponding Author | 9 | ✓ |
| Other Authors | 9 | ✓ |
| Notes | 9 | ✓ |
| ■ABBREVIATIONS USED | 9 | ✓ |
| ■REFERENCES | 9 | ✓ |

The draft had detected only 6 headings and had wrongly promoted the article title, the byline and two
author-affiliation lines to headings; all four were demoted to prose and the eight run-in headings
the draft had missed were added. Note that only "Pathway Design." is set in the bold run-in face —
its six sibling sections are set in bold-italic, which is how the journal prints them, so the
hierarchy above follows the typography as printed rather than regularising it.

## Reading order

Corrected by hand in five places, each verified on a render:
- **p. 1 → p. 2**: the INTRODUCTION's last paragraph ("…in model microorganisms (*E. coli* and") runs
  on to "*S. cerevisiae*) to produce high TRYs…". Joined, marked inline.
- **p. 2 → p. 3**: the text layer dumped the whole of Table 1 into the middle of the sentence "It is
  noted that … DMAA was also accumulated". The table text was removed from `fulltext.md` (it lives in
  `tables/table-1.md`) and the sentence joined across the page break, marked inline.
- **p. 3**: the whole of Table 2 was likewise dumped into the prose and removed.
- **p. 3 → p. 4**: the paragraph ending "β-copaene and cubebol synthases, from the" continues after
  the Figure 2 and Figure 3 blocks with "Basidomycota *Coniophora puteana*, enabling…". The two
  halves are not adjacent in reading order, which is the case §8.1.4 warns a naive joiner misses.
  Joined, with the marker naming the intervening figure blocks.
- **p. 4 and p. 7**: three paragraphs the draft had split mid-sentence were rejoined (before
  "Therefore, engineering terpene synthases…", before "Carotenoids are hydrophobic molecules…", and
  across the column break "…>130 g/L β-farnesene production in | 200 000 L industrial bioreactors").

## Text fidelity (§8.1.4)

`tools/extraction_check.py` reports **0 errors**. 51 line-break hyphens were found in the PDF; 33 the
document settles itself. Two of those the draft had got wrong and they were fixed: `high-level`
(p. 11) and `high-yield` (p. 12), both in reference titles, had been glued.

The 18 the document cannot settle were each decided and are listed here, as §8.1.4 requires.

| Page | Broken as | Decision | Why |
|---|---|---|---|
| 1, 9 | nature-identical | keep hyphen | both halves are complete words; the term is the standard trade usage, and the abstract's parallel phrase is "natural-identical" |
| 2 | IPP-accumulation | keep hyphen | "IPP" and "accumulation" are both complete; a typesetter never inserts a hyphen between two words, so the hyphen is the author's |
| 2 | malle-ability | glue | split word: "malleability" |
| 3 | trans-prenyltrans-ferases | first hyphen kept, second glued | "trans-prenyltransferases"; the article prints "cis-prenyltransferases" unbroken in the next sentence, which settles the prefix hyphen |
| 3 | dephosphor-ylation | glue | split word |
| 5 | well-understood | keep hyphen | standard compound modifier; both halves complete |
| 6 | accumu-lates, simulta-neous | glue | split words |
| 6 | α-helical | keep hyphen | Greek-letter prefix; the article prints "α-ionone", "β-ionone" and "β-carotene" the same way throughout |
| 7 | palin-dromic | glue | split word (inside the CRISPR expansion) |
| 8 | design-build-test-learn | keep hyphens | the DBTL cycle, a four-part compound |
| 8 | g-viridiflorol | keep hyphen | the printed unit is "0.22 g-viridiflorol/g-glucose"; the parallel "g-glucose" survives unbroken on the same line |
| 8 | trans-lated | glue | split word |
| 9 | 2-C-methyl-D-erythritol (×2) | keep hyphens | chemical name; the same name is printed unbroken in the IspE entry of the same list |
| 9 | acetoacetyl-coA | keep hyphen | the article writes "acetyl-coA" unbroken throughout |
| 11 | multi-protein | keep hyphen | reference title; published as "multi-protein genetic systems" |
| 12 | Carotenoid-based | keep hyphen | reference title; published as "Carotenoid-based phenotypic screen" |

Glyph and spacing artefacts: 42 text-layer spacing artefacts were closed up by the draft; three more
were found and fixed by hand — `635 mg/ L` → `635 mg/L` (a line break at the slash, p. 6),
`αhelical` → `α-helical` (p. 6) and `structure− function` → `structure−function` (p. 4, where the
article uses U+2212 as the compound dash). No unmapped glyph (U+FFFD) remains. **`2- and 4- fold`
(p. 6) is printed that way** — checked on a 400 dpi crop — and is kept verbatim; it is `gaps.md`
item 6. `short-comings` (p. 5) is likewise as printed, within a single line, so it is not a break.

Paragraph check: 10 paragraphs still end without final punctuation and all ten were inspected. Each
is front matter or a list printed that way — the "Cite This" line, the KEYWORDS line, the Special
Issue line, the Received/Revised/Accepted/Published line, the corresponding-author and affiliation
lines, the "Complete contact information" line, the abbreviations list, and one body paragraph ending
"…with fusion-partners.6,50,92−94" whose full stop precedes the superscript citation.

## Docling cross-check (words per page)

| Page | Text layer | Docling | Only in text layer | Only in Docling |
|---|---|---|---|---|
| 1 | 669 | 673 | 5 | 9 |
| 2 | 743 | 679 | 68 | 4 |
| 3 | 764 | 613 | 366 | 215 |
| 4 | 458 | 284 | 238 | 64 |
| 5 | 1038 | 917 | 121 | 0 |
| 6 | 1041 | 1041 | 5 | 5 |
| 7 | 1020 | 1020 | 2 | 2 |
| 8 | 1029 | 1029 | 2 | 2 |
| 9 | 836 | 819 | 18 | 1 |
| 10 | 1035 | 1046 | 8 | 19 |
| 11 | 1017 | 1024 | 1 | 8 |
| 12 | 1087 | 1087 | 0 | 0 |
| 13 | 42 | 46 | 0 | 4 |

Every page where the two sides differ by more than a handful of words was inspected on its render,
and in each case the difference is accounted for, with no text lost:
- **pp. 3 and 4** (the largest divergences): Docling re-flows Table 2 and the figure captions into its
  own structures, so the same words are counted in different places. The table is extracted
  separately and verified cell by cell; the captions are in `fulltext.md` verbatim.
- **p. 2**: Table 1 again, plus the Figure 1 caption.
- **p. 5**: Docling drops the running header and the margin stamp, which the text layer still carried
  at this stage.
- **pp. 1, 9–13**: the differences are the ACS cover badges, the ■ bullets and reference-list
  punctuation tokenised differently. The reference list itself was checked independently: entries
  (1)–(131) are present with no number missing.
- No page shows text present in Docling and absent from `fulltext.md` after these corrections.

## Image protocol (§8.1.2)

- True page count from PyMuPDF: **13**. All 13 profiled; none is text-poor (minimum 615 characters)
  and none is scanned, so no OCR was needed.
- Pages rendered: **1, 2, 3, 4** at 200 and 300 dpi (every page carrying a figure, a table or an
  embedded raster), **7** at 200 dpi (to settle the reading order of its two columns), and one
  **400 dpi crop of p. 6** (to decide whether "4- fold" is printed with a space — it is).
- Embedded rasters exported losslessly: 4. Three are the figures (`fig-1.png` 1000 × 665,
  `fig-2.png` 1594 × 786, `fig-3.png` 1375 × 722); the fourth (p. 1) is the journal's issue cover
  artwork (inspected: "Journal of Agricultural and Food Chemistry, September 23, 2020, Volume 68,
  Number 38", a photograph of a coffee cup with three inset food images). It carries no content of
  the article and is not kept.
- Every figure panel was read, not just its caption, and every label and arrow transcribed in the
  three `figures/*.md` files.
- Nothing was unreadable.

## Discrepancies found and how they were resolved

- **Text vs. table, 1,8-cineole titer (635 vs 653 mg/L)**: not resolvable from the source. Recorded as
  `gaps.md` item 1 and, because it changes a number the wiki reports, as a register entry (§7.4).
- **Figure vs. text, PMK's rate-limiting status**: `gaps.md` item 2. Decided in favour of the text,
  which states it in words; the figure's colour coding is the weaker evidence and the caption's own
  convention is what it violates.
- **Figure vs. text, the duplicated β-copaene label**: `gaps.md` item 3. The text and Table 2 are
  unambiguous (β-copaene and cubebol), so the wiki follows them.
- **Tool vs. tool**: no disagreement survived; see the cross-check above.
- Items 4–12 of `gaps.md` are printing slips and omissions in the source that change nothing the wiki
  states; they are recorded there and on the source page's Limitations. Items 11 ("DAMPP" for DMAPP) and 12 ("trichrome" for
  trichome) were both found while the entity pages were being written, after the extraction was first
  committed, and are the two items added in a second `extract:` commit. Item 12 was caught by the
  quote check of `tools/extraction_check.py`, which refused a quotation that had silently corrected
  the source's spelling.
