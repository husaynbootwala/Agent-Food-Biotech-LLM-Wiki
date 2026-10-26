---
source: "li-2024-phenolic-acids"
raw_file: "08 metabolic engineering phenolic acids.pdf"
extracted: 2026-10-25
pages_total: 14
pages_processed: 14
figures_mentioned: 4
figures_extracted: 4
tables_mentioned: 2
tables_extracted: 2
equations_mentioned: 0
equations_extracted: 0
references_listed: 128
references_extracted: 128
headings_total: 33
headings_in_fulltext: 33
text_poor_pages: []
open_gaps: 14
---

# Extraction audit — li-2024-phenolic-acids

*Recent Advances in Microbial Metabolic Engineering for Production of Natural Phenolic Acids*,
Jin Li, Xiumin Lu, Xiang Zou and Bang-Ce Ye, *J. Agric. Food Chem.* **2024**, 72, 4538−4551
(doi 10.1021/acs.jafc.3c07658). A review, 14 pages, two-column, with one page (3) printed sideways.

## Tools

| Element | Tool | Notes |
|---|---|---|
| Page count, page profile, rendering, body text | PyMuPDF 1.28.2 | text layer; two-column reading order by `tools/extract.py`, then the corrections listed below |
| Reading-order cross-check | Docling 2.140.0 (OCR off) | per-page word comparison only; its text was not used |
| Table 1 | visual transcription from the embedded raster at full resolution | page 2 carries **no text layer** for the table — the whole table is one image |
| Table 2 | PyMuPDF text layer of the rotated page, line coordinates re-sorted; superscripts and subscripts confirmed on 400 dpi rotated crops | Docling reported no table on page 3 |
| Figures | PyMuPDF lossless export of the four embedded rasters | each figure is a single raster at about 300 dpi for its printed size |
| Figure reading | visual, at full raster resolution | all four are schematics whose labels exist only in the image |
| References | PyMuPDF text-layer parse, split on the printed `(n)` numbers | 128 entries, numbered 1–128 with no gap |

No OCR was used: every page has a usable text layer (page 3's is rotated, not absent).

## Per-page coverage

| Page | Chars | Images | Drawings | Fonts | Rotated chars | read_via | Rendered |
|---|---|---|---|---|---|---|---|
| 1 | 4795 | 1 | 86 | 11 | 122 | text-layer | 200, 300 dpi |
| 2 | 3906 | 1 | 4 | 8 | 122 | text-layer, visual | 200, 300 dpi; Table 1 raster read at full resolution |
| 3 | 4760 | 0 | 11 | 8 | 4611 | text-layer, visual | 200, 300 dpi; three 300 dpi rotated band renders and 400 dpi cell crops for Table 2 |
| 4 | 4433 | 1 | 4 | 8 | 122 | text-layer, visual | 200, 300 dpi; Fig. 1 raster read at full resolution |
| 5 | 5246 | 1 | 4 | 8 | 122 | text-layer, visual | 200, 300 dpi; Fig. 2 raster; 300 dpi crops for the AroG^S180F and DAHP lines |
| 6 | 7572 | 0 | 3 | 7 | 122 | text-layer | — |
| 7 | 7324 | 0 | 3 | 8 | 122 | text-layer | — |
| 8 | 7381 | 0 | 3 | 8 | 122 | text-layer | 300 dpi crops for the *tal-sam5-comt* and C3H-encoding line breaks |
| 9 | 5680 | 1 | 4 | 8 | 122 | text-layer, visual | 200, 300 dpi; Fig. 3 raster read at full resolution |
| 10 | 4785 | 1 | 4 | 8 | 122 | text-layer, visual | 200, 300 dpi; Fig. 4 raster; 300 dpi crop for EsaR_I70V |
| 11 | 7024 | 0 | 13 | 9 | 122 | text-layer | 300 dpi crops for the fax number and reference 9 |
| 12 | 8208 | 0 | 3 | 8 | 122 | text-layer | — |
| 13 | 8365 | 0 | 3 | 8 | 122 | text-layer | — |
| 14 | 7095 | 0 | 3 | 8 | 122 | text-layer | — |

No page falls below 200 extractable characters, so none is text-poor. Page 3's 4760 characters are almost
all rotated (4611): the page is Table 2 printed sideways and carries no running text. The "122 rotated
characters" on every other page are the vertical download stamp in the margin, which is removed.

The single image on pages 1, 2, 4, 5, 9 and 10 is, respectively, the ACS/journal banner, Table 1, Fig. 1,
Fig. 2, Fig. 3 and Fig. 4. The banner carries no content beyond the article metadata already in the text
layer and is not extracted as a figure.

## Caption census

| Element | Mentioned on pages | Caption on page | Extracted file |
|---|---|---|---|
| Table 1 | 1, 2 | 2 | `tables/table-1.md` + `.csv` |
| Table 2 | 1 | 3 | `tables/table-2.md` + `.csv` |
| Fig. 1 | 2, 5 | 4 | `figures/fig-1.md` + `fig-1.png` |
| Fig. 2 | 2, 8 | 5 | `figures/fig-2.md` + `fig-2.png` |
| Fig. 3 | 10 | 9 | `figures/fig-3.md` + `fig-3.png` |
| Fig. 4 | 10 | 10 | `figures/fig-4.md` + `fig-4.png` |

Six captions in all: four figures and two tables. Every mentioned element has a caption and an extracted
file, and every caption found is mentioned in the text, so the counts balance. The draft placed Table 2's
caption in the page-4 block because the rotated page 3 yielded no reading-order anchor; it was moved into
the page-3 block, where it is printed.

## Heading census

33 headings, all present in `fulltext.md`: the article title; `ABSTRACT`; the eight numbered sections
(1. INTRODUCTION; 2. STRUCTURES OF PHENOLIC ACIDS; 3. ENHANCING THE METABOLIC FLUX OF SHIKIMATE PATHWAY
FOR THE PRODUCTION OF PHENOLIC ACIDS; 4., 5. and 6. ENGINEERING THE BIOSYNTHESIS PATHWAY FOR PRODUCTION OF
THE HYDROXYBENZOIC / HYDROXYCINNAMIC / HYDROXYPHENYLACETIC ACID FAMILY; 7. DYNAMIC REGULATION OF THE
BIOSYNTHESIS OF PHENOLIC ACIDS; 8. CONCLUSION AND FUTURE PROSPECTS); the seventeen numbered subsections
(3.1–3.3, 4.1–4.7, 5.1–5.4, 6.1–6.3); `AUTHOR INFORMATION` with its four blocks (Corresponding Author,
Authors, Funding, Notes); and `REFERENCES`.

The PDF has no outline, so headings were taken from the printed page. Two conventions were applied and are
recorded here because they change the file's shape, not its words:
1. **Run-in headings were promoted.** The journal prints the numbered subsection titles (`3.1. Engineering
   Precursor PEP Supply Module.`) as bold lead-ins inside the first paragraph, and sets the section titles
   of §§2, 3, 5 and 6 at the end of the preceding column so that the following sentence runs on. All of
   them are split out as markdown headings; no word was added or removed.
2. **`ABSTRACT` was promoted** from its printed run-in label to a heading, and the `KEYWORDS:` line that
   the text layer glued to the end of the abstract was put on its own line, as printed.

## References

128 entries, numbered (1)–(128) without a gap, spanning pages 11–14, one per line. Line-break spaces inside
DOIs are kept as printed, following the convention of the earlier extractions in this wiki.

## Running headers, footers and margin stamps removed

Per page: `Journal of Agricultural and Food Chemistry` (13×), `pubs.acs.org/JAFC` (14×), `Review` (14×),
`https://doi.org/10.1021/acs.jafc.3c07658` (14×), `J. Agric. Food Chem. 2024, 72, 4538−4551` (14×), the
vertical margin stamp `Downloaded from pubs.acs.org/jafcau/article-pdf/72/9/4538/1855387/jf3c07658.pdf by
WASHINGTON UNIV user on 26 October 2026` (14×), and the printed folios 4538–4551 (one per page).

**One removal was wrong and has been undone:** the draft also stripped the string `64252094` from page 11
as if it were a folio. A 300 dpi crop shows it is the second half of the corresponding author's fax number,
`Fax: 0086-21-64252094`, broken across two lines. It is restored in `fulltext.md`.

## Text fidelity (§8.1.4)

**Line-break hyphens.** 91 were decided automatically from the document's own unbroken occurrences; 24 more
could not be decided that way and were each settled against a 300–400 dpi render. Thirteen of them were
wrong in the draft and are corrected:

| Printed break | Draft | Corrected to | Why |
|---|---|---|---|
| `3-deoxy-D-arabino-` | 3-deoxy-Darabino- | `3-deoxy-D-arabino-heptulosonate` | §3.3 render; standard form of the name |
| `tryptophan-producing` | tryptophanproducing | `tryptophan-producing` | compound adjective |
| `anti-inflammatory` (×2) | antiinflammatory | `anti-inflammatory` | §4.4 render; ref 66 title |
| `vanillate-O-demethylase` | vanillate-Odemethylase | `vanillate-O-demethylase` | Fig. 1 caption prints it unbroken |
| `2-O-β-D-glucoside` | 2-O-β-Dglucoside | `2-O-β-D-glucoside` | same line prints `β-D-glucoside` unbroken |
| `C3H-encoding` | C3Hencoding | `C3H-encoding` | p. 8 render |
| `tal-sam5-comt` | talsam5-comt | `tal-sam5-comt` | p. 8 render; hyphen is part of the cassette name |
| `p-hydroxybenzoic` | phydroxybenzoic | `p-hydroxybenzoic` | ref 25 title |
| `trans-cinnamate` | transcinnamate | `trans-cinnamate` | ref 78 title |
| `circuit-assisted` | circuitassisted | `circuit-assisted` | ref 107 title |
| `lignocellulosic-biomass-derived` | …biomassderived | `lignocellulosic-biomass-derived` | ref 123 title |
| `L-ornithine` (ref 9) | Lornithine | `L-ornithine` | p. 11 render; printed unbroken on p. 2 |

Eleven were already right and are kept joined: disadvantages, petrochemical, supplementation,
translational, fluorescence, complications, Antibiotics (journal name), cocultures (ref 70 title),
bioactivity (ref 1 title), and the two uppercase breaks `L-Phe` and `de-Bashan`, which keep their hyphens.
`Pyruscommunisl` (ref 59) is left joined because the source itself prints the species name run together;
it is recorded in `gaps.md` item 14. No `word- rest` remains anywhere in the file.

**`tools/extraction_check.py` result: 0 errors, 2 warning groups.** The checker first reported two
genuine errors, both line-break hyphens the draft had closed up although the article prints the word
unbroken elsewhere: `cis,cismuconic` for `cis,cis-muconic` (reference 8, p. 11; printed unbroken twice)
and `solventtolerant` for `solvent-tolerant` (reference 79, p. 13; printed unbroken three times). Both are
corrected, and the checker now reports no error.

Its 21 undecided hyphens — the ones the document never prints unbroken — were inspected one by one; the
decision and its reason for each:

| Page | Break | Decision | Reason |
|---|---|---|---|
| 1 | dis-advantages | glued | ordinary word split |
| 5 | deoxy-D-arabino-heptulosonate | hyphen kept | stereochemical descriptor; standard form of the name |
| 5 | dehydro-quinate | glued | ordinary word split (`3-dehydroquinate`) |
| 6 | petrochem-ical | glued | ordinary word split |
| 6, 13 | anti-inflammatory (×2) | hyphen kept | prefixed compound; ref 66 title prints the hyphen |
| 7 | supplementa-tion | glued | ordinary word split |
| 7 | D-glucoside | hyphen kept | the same line prints `β-D-glucoside` unbroken |
| 8 | C3H-encoding | hyphen kept | 300 dpi render of p. 8 |
| 8 | tal-sam(5-comt) | hyphen kept | 300 dpi render; the hyphen is part of the cassette name |
| 9 | transla-tional | glued | ordinary word split |
| 10 | fluo-rescence | glued | ordinary word split |
| 11 | bio-activity | glued | ref 1's published title ends "and Bioactivity" |
| 12 | p-hydroxybenzoic | hyphen kept | locant prefix; ref 25's published title |
| 13 | complica-tions | glued | ordinary word split |
| 13 | Pyruscom-munisl | glued | the source prints the species name run together (`gaps.md` item 14) |
| 13 | Anti-biotics | glued | journal name *Antibiotics* |
| 13 | co-cultures | glued | ref 70's published title prints "cocultures" |
| 13 | trans-cinnamate | hyphen kept | italic stereo-descriptor; ref 78's published title |
| 14 | circuit-assisted | hyphen kept | compound adjective; ref 107's published title |
| 14 | lignocellulosic-biomass-derived | hyphen kept | compound adjective; ref 123's title |

The checker's second warning group lists six paragraphs that end without sentence punctuation. All six
were inspected and none is a broken sentence: five are front- or back-matter lines that are printed
unpunctuated (the author list, the `Cite This` line, the `KEYWORDS:` line and two affiliation lines), and
the sixth, "…were developed and showed enhanced catalytic activity.22−25", is a complete sentence whose
full stop is followed by the superscript citation range `22−25`, which the checker's heuristic cannot see
past.

**Paragraphs.** Eight paragraphs run across a page break and carry the inline
`<!-- page N continues this paragraph -->` marker. Two breaks the draft left open are repaired:
1. The §2 paragraph ending "…are phenylacetic" (p. 1) was separated from its continuation on p. 2 by the
   journal's `Received / Revised / Accepted / Published` block and the copyright line, which the column
   flow drops into the middle of the text. Both blocks are moved to a footnote `[^fn-1]` at the end of the
   page-1 block, as printed front matter, and the sentence is joined across the page break.
2. The §5.1 sentence ending "…which abundantly produced" (p. 7) was left hanging; its continuation,
   "L-phenylalanine.74 After fed-batch culturing…", follows a column break on the same page, so the halves
   are simply joined with no marker.
No line now ends mid-sentence except the author and affiliation lines of the back matter, which are
legitimately unpunctuated.

**Glyph artefacts.** No unmapped glyph (U+FFFD) is left. Superscripts and subscripts that the text layer
flattens were restored where flattening changed the meaning, each confirmed on a render: `AroG^S180F`,
`aroG^D146N`, `aroG^fbr`, `ubiC^pr`, `aroF^fbr`, `pheA^fbr`, `tyrA^fbr`, `pobA^Y385F/T294A`, `pobA^Y385F`,
`pobA^mut`, `vanAB^opt`, `tal^opt`, `trpE^P290S`, `aroF-1^P148L`, `pheA^T310I` (superscripts, written with
`^`); and `aro10_6D5-TIGR-feaB_2E1`, `EsaR_I70V`, `P_trc`, `P_rpsh`, `P_padC`, `P_esaR`, `FADH_2`
(subscripts, written with `_`). `PTS−Glucose+` is written `PTS⁻Glucose⁺` with the superscript signs it is
printed with. Following the convention of the earlier extractions in this wiki, ordinary chemical and
mathematical subscripts are written plainly where no ambiguity arises (`V_max` is the one exception, kept
marked because `Vmax` would read as a word), and the superscript reference-citation markers are written as
plain digits attached to the preceding word, exactly as `wu-2026-food-enzymes` did.

## Completeness check

Every word of the PDF text layer was compared against the extraction (`fulltext.md` plus the table and
figure files). 103 word-instances remain unmatched, and each falls into one of four expected classes:
the running footer `J. Agric. Food Chem. 2024, 72` and the download stamp (removed, listed above); the
flattened forms of the superscripted gene names (`arogfbr` against the restored `aroG^fbr`, and so on);
the halves of the correctly rejoined hyphenated words (`ing`, `tion`, `thesis`, `environ`/`mental`, …);
and the printed folios. Nothing of the article's content is missing.

## Docling cross-check (words per page)

| Page | Text layer | Docling | Only in text layer | Only in Docling |
|---|---|---|---|---|
| 1 | 610 | 610 | 5 | 5 |
| 2 | 543 | 540 | 3 | 0 |
| 3 | 0 | 16 | 0 | 16 |
| 4 | 573 | 606 | 15 | 48 |
| 5 | 638 | 850 | 25 | 237 |
| 6 | 1015 | 754 | 265 | 4 |
| 7 | 992 | 991 | 4 | 3 |
| 8 | 1021 | 1020 | 3 | 2 |
| 9 | 730 | 835 | 4 | 109 |
| 10 | 624 | 724 | 75 | 175 |
| 11 | 906 | 683 | 223 | 0 |
| 12 | 1037 | 1044 | 7 | 14 |
| 13 | 1088 | 1095 | 0 | 7 |
| 14 | 897 | 897 | 1 | 1 |

The large divergences were inspected and none indicates lost text:
- **Page 3** (0 vs 16): the page is rotated, and the extractor's upright reading order yields nothing;
  Docling picks up a handful of header words. The page was instead read from re-sorted line coordinates
  and from rotated renders, and its content is in `tables/table-2.*`.
- **Pages 4, 5, 9, 10** (Docling ahead by 48–237): these are the four figure pages. Docling reads the long
  abbreviation-list captions as separate blocks and repeats parts of them; the words are the caption text,
  which is present in `fulltext.md` and in the figure files.
- **Pages 6 and 11** (text layer ahead by 265 and 223): Docling truncates the dense body column on page 6
  and drops most of the reference entries on page 11. The text layer keeps them, and both pages are
  complete in `fulltext.md` — page 11's references were counted entry by entry.

## Discrepancies found and how they were resolved

1. **Table 2's caption placement** — moved from the page-4 block to page 3, where it is printed (above).
2. **The fax number removed as a folio** — restored after a 300 dpi check (above).
3. **Thirteen wrongly closed line-break hyphens** — corrected against renders (table above).
4. **Two unjoined paragraphs** — repaired (above).
5. **Flattened superscripts and subscripts in gene and promoter names** — restored (above).
6. **Within-source inconsistencies that extraction cannot resolve** — fourteen items in `gaps.md`:
   the incomplete Table 2 caption; the garbled phrase in §1; Table 2's empty cells, its `mM/L` unit and
   its omission of the results the text calls the highest known; the undefined `R4P` node, the
   `DHAP`/`DAHP` gloss and the truncated `Ech` gloss in Fig. 1; `CYP1992A2` against the text's `CYP199A2`;
   the duplicated and missing entries in Fig. 2's abbreviation list; `hcnk`/`hcnK` in Fig. 3; the
   subscript/superscript split for the EsaR variant; the unclear 4-HPA strain description in §6.2; and the
   run-together species name in reference 59. Items 4, 5 and 9 are the ones that could change what a wiki
   page states (a unit, a maximum titre and an enzyme's name).

No supplementary material, data repository or "Associated Content" section is referenced anywhere in the
article, so nothing it relies on is outside `raw/`.
