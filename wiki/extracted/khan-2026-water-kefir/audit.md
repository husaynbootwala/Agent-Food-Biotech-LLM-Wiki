---
source: "khan-2026-water-kefir"
raw_file: "13 water kefir multi omics.pdf"
extracted: 2026-10-27
pages_total: 21
pages_processed: 21
figures_mentioned: 3
figures_extracted: 3
tables_mentioned: 4
tables_extracted: 4
equations_mentioned: 0
equations_extracted: 0
references_listed: 236
references_extracted: 236
headings_total: 19
headings_in_fulltext: 19
text_poor_pages: []
open_gaps: 7
---

# Extraction audit — khan-2026-water-kefir

**`tools/extract.py` could not assemble this source, so the text was rebuilt.** The draft it produced
put 95,371 characters — pages 5 to 14 — into a single page-5 block, left thirteen page markers empty,
found 2 references where there are 236, extracted no figures, and reached 10 of 26 headings. The
draft was discarded and `fulltext.md` built with a layout-aware pass written for this article
(described under "Reading order"). The draft's Docling output for Table 1 was kept, since that table
is printed upright and came through correctly.

## Tools

| Element | Tool | Notes |
|---|---|---|
| Page count, page profile, rendering | PyMuPDF 1.28.2 | 21 pages, none text-poor (minimum 1390 characters, p. 12, a figure page) |
| Body text | PyMuPDF 1.28.2 `rawdict`, custom two-column pass | horizontal spans only; see "Reading order" |
| Table 1 (upright) | Docling 2.140.0 | structure kept from the draft; every cell checked against the 200 dpi render of p. 3 |
| Tables 2–4 (sideways) | PyMuPDF word coordinates, custom pass; renders at 200 dpi | Docling returns nothing for rotated tables; see "Sideways tables" |
| Figures | PyMuPDF page-region renders (200 dpi; 300 dpi for Fig. 3) | all three are vector artwork, so the page region was rendered rather than a raster exported |
| Hyphens, spacing | PyMuPDF character positions + the document's own occurrences | see "Text fidelity" |
| OCR | not needed | every page has a full text layer |

## Per-page coverage

| Page | Chars | Images | Drawings | Rotated chars | read_via | Rendered |
|---|---|---|---|---|---|---|
| 1 | 4292 | 1 | 17 | 30 | text-layer | 200, 300 dpi |
| 2 | 8586 | 0 | 2 | 0 | text-layer | - |
| 3 | 7410 | 0 | 54 | 0 | text-layer, visual (Table 1) | 200, 300 dpi |
| 4 | 8756 | 0 | 2 | 0 | text-layer | - |
| 5 | 5380 | 2 | 989 | 0 | text-layer, visual (Fig. 1) | 200, 300 dpi |
| 6 | 5184 | 0 | 119 | 5090 | visual, text-layer (Table 2) | 200, 300 dpi |
| 7 | 8608 | 0 | 2 | 0 | text-layer | - |
| 8 | 8754 | 0 | 2 | 0 | text-layer | - |
| 9 | 5450 | 0 | 101 | 1101 | visual, text-layer (Table 3) | 200, 300 dpi |
| 10 | 3309 | 0 | 83 | 3214 | visual, text-layer (Table 4) | 200, 300 dpi |
| 11 | 8615 | 0 | 2 | 0 | text-layer | - |
| 12 | 1390 | 6 | 1770 | 0 | text-layer, visual (Fig. 2) | 200, 300 dpi |
| 13 | 7303 | 0 | 26 | 0 | text-layer, visual (Fig. 3) | 300 dpi crop |
| 14 | 8527 | 0 | 2 | 0 | text-layer | - |
| 15 | 7950 | 1 | 2 | 0 | text-layer | 200, 300 dpi |
| 16–21 | 6971–7419 | 0 | 2 | 0 | text-layer | - |

Pages 16–21 are the reference list; page 21 also carries the acknowledgements, author contributions,
competing interests and licence statements, all of which are in `fulltext.md`.

## Removed running text

`https://doi.org/10.1038/s41522-026-00985-x` and `Review` (the running header, every page), and
`npj Biofilms and Microbiomes | (2026)12:116` with the page number (the running footer, every page).
Dropped by position: any line whose top is below y = 750 pt or whose bottom is above y = 40 pt.

## Caption census

| Element | Mentioned on pages | Captioned on page | File |
|---|---|---|---|
| Table 1 | 2, 3 | 3 | `tables/table-1.md` + `.csv` |
| Table 2 | 4, 6 | 6 | `tables/table-2.md` + `.csv` |
| Table 3 | 8, 9 | 9 | `tables/table-3.md` + `.csv` |
| Table 4 | 9, 10 | 10 | `tables/table-4.md` + `.csv` |
| Fig. 1 | 4, 5 | 5 | `figures/fig-1.md` + `.png` |
| Fig. 2 | 11, 12 | 12 | `figures/fig-2.md` + `.png` |
| Fig. 3 | 13 | 13 | `figures/fig-3.md` + `.png` |

Every mentioned figure and table has a caption and a file, and every caption found is mentioned in
the text. No equation is printed (see `equations.md`).

## Headings

The 19 printed section headings are all in `fulltext.md`. They are set in the subsetted bold face
`AdvOT34fe1490.B` at 8.7 pt — the same size as the body text, so they can only be told apart by font,
and a line counts as a heading here only when **every** span on it is bold (reference entries mix a
bold journal name with regular text and would otherwise be caught).

Introduction to water kefir · Insights from omics studies · Water kefir as a model system for
microbial ecology and fermentation research · Revolutionizing fermented food research with
multi-omics: opportunities and challenges · Limitations of single-omics approaches and the need for
multi-omics integration · A roadmap to integrated multi-omics study of fermented foods using water
kefir as a model system · Key challenges of multi-omics integration and circumvention strategies ·
Genome-scale metabolic modelling for the rational design of microbial communities in fermented foods ·
A complete workflow of microbial community design for water kefir using genome-scale metabolic
modelling · Why use genome-scale metabolic modelling to design microbial communities for water kefir? ·
Challenges and future directions in microbial community design using genome-scale metabolic
modelling · Regulatory and safety considerations for using genome-scale metabolic modelling-based
synthetic communities in water kefir production · Outlook · Data availability · References ·
Acknowledgements · Author contributions · Competing interests · Additional information.

The draft's count of 26 included the article title (three printed lines), the byline, Table 1's own
column header "Approach / Insights obtained / References", and bold lead-ins of figure captions. None
of those is a section heading; the title and byline are kept as prose at the top of page 1, and the
table header lives in `tables/table-1.md`. The body also contains run-in markers "Step 1:" to
"Step 5:" inside the GSMM section (pp. 7–10); they are bold but run into their paragraph, so they are
kept inline rather than promoted.

## Reading order

The article is two-column with sideways tables, and the rebuild handles each case explicitly:

- **Two columns.** Lines are assigned to the left or right column by their left edge against the
  gutter at x = 300 pt, and each column is read top to bottom. The draft's single-stream order is
  what produced its 95,000-character page-5 block.
- **Paragraphs.** A paragraph ends where a line stops short of its column's right margin. That margin
  is computed per column **and per type size**, because page 1's abstract is set wider and larger than
  the body; with one margin for the whole page the abstract broke into one paragraph per line.
- **Sideways tables (pp. 6, 9, 10).** Excluded from the prose (their text is rotated and is not part
  of the reading order) and extracted separately; see below.
- **Figure artwork (pp. 5, 12, 13).** The labels inside the three figures are live text and were
  being emitted as body paragraphs. The artwork region of each figure page is now excluded from the
  prose, and those labels are transcribed in `figures/*.md` instead.
- **Reference list.** Split to one entry per line. Two entries (109 and 145) carry their number after
  the first line rather than before it in reading order; both were moved to the front
  (`gaps.md` item 6). Entries 1–236 are present with none missing.

## Sideways tables

Tables 2, 3 and 4 are printed rotated 90°, which Docling does not read at all. They were rebuilt from
the text layer by coordinate: a printed line is one x-band read in decreasing y, a printed row begins
at each band carrying a word in the row-key column, and the column boundaries are taken from the
positions of the header labels themselves rather than guessed. Continuation lines — a wrapped row with
no Reference value — are merged into the row above.

The result was then checked cell by cell against the 200 dpi renders:
- **Table 2** (12 tools) and **Table 4** (11 tools in 2 approach groups) matched the render and were
  kept. In Table 4 the Approach and Description cells each span a whole group of tool rows; the
  fragments were re-joined into the group's first row, as printed.
- **Table 3 did not match.** The superscript reference markers in its Database column sit at a
  slightly different height, which in the rotated layout put them in the neighbouring row — so
  Pathway Tools was given ModelSEED's database, and so on down the column. **Table 3 was therefore
  transcribed by hand from the render** and the coordinate rebuild kept only as a cross-check. This is
  the one table in this extraction whose cells are `read_via: visual` in the strict sense.

## Text fidelity (§8.1.4)

**Inter-word spaces.** This PDF justifies by glyph positioning rather than with space characters on
many lines, so a plain span join produced runs such as
`GSMMhasthepotentialtodevelopastable,defined,andminimalSynComs`. Spaces are now reconstructed from
character positions: a space is inserted wherever the gap between consecutive glyphs exceeds the
line's own space width (or 0.8 pt where the line has no space glyph at all). No run of 30 or more
unbroken lowercase characters remains in `fulltext.md`.

**Line-break hyphens.** Decided against the document's own unbroken occurrences. 25 cases the document
cannot settle were inspected one by one; the heuristic's choice was accepted for the genuine compounds
(`two-species`, `steady-state`, `qRT-PCR`, `well-understood`, `learning-guided`, `ethanol-producing`,
`substrate-associated`, `whey-based`, `amine-degrading`, `research-driven`, `analysis-guided`,
`culture-dependant`, `food-specific`, `conserved-synteny`, `reference-independent`, `trial-and`) and
for the split words (`relationships`, `processed`, `prototyping`, `toxigenicity`, `consumers`,
`Afterwards`, `simpli-`, `volatilomics`). Nineteen were overridden by hand:

| Decided | Broken as | Why |
|---|---|---|
| glue | high-lighted, geo-graphical, destabili-zation, amal-gamated, reg-ulate, com-pletely, dis-seminate, compar-ability, do-bacterium (Bifido-bacterium) | split words; the left half is not a word |
| keep hyphen | de-emphasise, WKG-based, Low-quality, Kabura-zushi | genuine compounds; Kabura-zushi is a Japanese fermented food name |

**Glyph artefacts.** The `fi`/`fl` ligatures are preserved as the single characters the PDF uses
(`ﬁ`, `ﬂ`), as printed. No unmapped glyph (U+FFFD) is present.

**URLs broken by the line break.** Sixteen URLs were split by a line break into two pieces with a
space between them (`https://www.fda. gov/food/...`, `licenses/bync -nd/4.0/`,
`how-gmos-are-regulated-united -states`, `https://doi.org/10.1101/2023.10.04. 556561` and others). A
space inside a URL is always an artefact, so each was closed up. This is the only place where the
extraction deliberately departs from the character sequence in the text layer.

**What `tools/extraction_check.py` reports, and why.** It finds 206 line-break hyphens, of which 48
it cannot decide from the PDF; all 48 were inspected and are listed above or covered by the policy.
Nine of the 48 it reports as "absent" — `fer-mentedfoodcommunitieslikeWK`,
`WKG-basedfermentationincludeexcessiveethanolproduction`, `withtheextensivetrial-and-error`,
`co-culturestudiesundercontrolledconditionsandacombinationofomicsdata`,
`WK-associatedspeciesonthelistincludeLABsuchasLacticaseibacillusparacasei`,
`developmentofasample-speci`, and the three URLs. "Absent" here means the checker's PDF-side word
does not appear in `fulltext.md` **because the extraction is more faithful than the raw text layer**:
those are exactly the run-together lines whose inter-word spaces were restored, and the URLs whose
breaks were closed. Each was verified by eye against the render before the repair.

Its paragraph check ends with one finding, the author byline, which is front matter printed without
final punctuation.

## Discrepancies found and how they were resolved

- **Draft vs. PDF**: resolved by rebuilding the text, as described above. Nothing from the draft's
  `fulltext.md` survives except the Table 1 extraction.
- **Table 3, coordinate rebuild vs. render**: resolved in favour of the render, by hand transcription.
- **Figure vs. text**: Figure 1 omits volatilomics, which the text and Table 1 treat as a layer
  (`gaps.md` item 1). Decided in favour of the text, which is explicit; the figure is described as
  printed.
- Items 2–6 of `gaps.md` are omissions and layout artefacts that change nothing the wiki states.
