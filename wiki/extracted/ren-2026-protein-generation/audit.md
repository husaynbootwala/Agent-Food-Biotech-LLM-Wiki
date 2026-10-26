---
source: "ren-2026-protein-generation"
raw_file: "11 data scarcity in LLMs.pdf"
extracted: 2026-10-25
pages_total: 12
pages_processed: 12
figures_mentioned: 7
figures_extracted: 7
tables_mentioned: 1
tables_extracted: 1
equations_mentioned: 3
equations_extracted: 3
references_listed: 34
references_extracted: 34
headings_total: 21
headings_in_fulltext: 21
text_poor_pages: []
open_gaps: 14
---

# Extraction audit — ren-2026-protein-generation

## Tools

| Element | Tool | Notes |
|---|---|---|
| Page count, page profile, rendering, body text | PyMuPDF 1.28.2 | text layer; multi-column reading order by `tools/extract.py`, then corrected by hand (see below) |
| Tables | Docling 2.140.0 (OCR off), then verified cell by cell against a 200 dpi render | Docling appended the table's dotted leader rules to every header cell and turned the minus signs into hyphens; both corrected from the render |
| Equations | visual reading of 300–400 dpi crops | the text layer destroys all three display equations (discrepancy 1) |
| Figures | embedded rasters exported losslessly with PyMuPDF; panels re-read from 300–600 dpi page crops | one embedded raster per figure, 1900–2000 px wide ≈ 300 dpi at printed size |
| References | PyMuPDF text-layer parse, numbered list 1–34 | checked against the 200 dpi renders of pages 11–12 |
| OCR | not used | every page has a text layer; no page falls below 200 extractable characters |

## Per-page coverage

| Page | Chars | Images | Drawings | read_via | Rendered |
|---|---|---|---|---|---|
| 1 | 5632 | 0 | 9 | text-layer | 200 dpi (front matter, abstract check) |
| 2 | 7011 | 0 | 0 | text-layer, visual | 200 dpi; 300 dpi for equation (1) |
| 3 | 1181 | 1 | 0 | text-layer, visual | 200 dpi; Fig. 1 raster extracted (1900 × 2351 px) |
| 4 | 4612 | 1 | 0 | text-layer, visual | 200, 300 dpi; 400 dpi crops for Fig. 2 panels and equation (2) |
| 5 | 6883 | 0 | 0 | text-layer, visual | 200, 300 dpi; 300 dpi crop for the Module-2 loss equation |
| 6 | 4180 | 1 | 0 | text-layer, visual | 200, 300 dpi; Fig. 3 raster (2000 × 1165 px); 300 dpi panel crops |
| 7 | 1062 | 1 | 0 | text-layer, visual | 200, 300 dpi; Fig. 4 raster (2000 × 2168 px) |
| 8 | 3272 | 1 | 0 | text-layer, visual | 200, 300 dpi; Fig. 5 raster (2000 × 1345 px); 600 dpi crops of panel c |
| 9 | 500 | 1 | 0 | text-layer, visual | 200, 300 dpi; Fig. 6 raster (2000 × 2433 px) |
| 10 | 6033 | 1 | 0 | text-layer, visual | 200, 300 dpi; Fig. 7 raster (2000 × 361 px); 500 dpi crops for its four panels; 200 dpi for Table 1 |
| 11 | 5649 | 0 | 5 | text-layer, visual | 200 dpi (Key Points box, back matter, references) |
| 12 | 3725 | 0 | 0 | text-layer, visual | 200 dpi (references) |

Pages 3 and 9 hold a figure and its caption only (1181 and 500 characters); both are above the
200-character threshold, so neither counts as text-poor, and both were read visually as the table
shows. Every page was rendered and read; pages 1, 2, 11 and 12 were rendered at 200 dpi for checking
rather than for extraction, which is why the draft builder had not listed them.

## Caption census

| Element | Mentioned on pages | Caption on page | Extracted file |
|---|---|---|---|
| Fig. 1 | 2 | 3 | `figures/fig-1.md` + `fig-1.png` |
| Fig. 2 | 4 | 4 | `figures/fig-2.md` + `fig-2.png` |
| Fig. 3 | 5, 6 | 6 | `figures/fig-3.md` + `fig-3.png` |
| Fig. 4 | 5 | 7 | `figures/fig-4.md` + `fig-4.png` |
| Fig. 5 | 6, 8 | 8 | `figures/fig-5.md` + `fig-5.png` |
| Fig. 6 | 6 | 9 | `figures/fig-6.md` + `fig-6.png` |
| Fig. 7 | 8, 10 | 10 | `figures/fig-7.md` + `fig-7.png` |
| Table 1 | 8 | 10 | `tables/table-1.md` + `.csv` |
| Eq. (1) | 2 | — | `equations.md` |
| Eq. (2) | 4 | — | `equations.md` |
| Eq. (3, unnumbered) | 5 | — | `equations.md` |

Every captioned element is mentioned in the text and every mentioned element has a caption and an
extracted file. Figures S2, S6, S7a, S7b and S10 are referred to in the text but belong to the
supplementary file, which is not in `raw/` (`gaps.md` item 11); they are not counted as figures of this
source.

**Three body sentences had been taken for captions, and two draft figure stubs were deleted.**
`tools/extract.py` treats a sentence that opens with a figure reference as a caption, which misfires
where this article begins a sentence with "Figure N…":
- "Figure 3b presents the Shannon entropy…" (p. 5) → a sentence of §Results, restored to the body text.
  Fig. 3b is a panel of Fig. 3, not a figure of its own, so the stub `figures/fig-3b.md` was deleted.
- "Figure S2 of the Supplementary Materials. Entropy is employed to…" (p. 8) → the second half of a
  §Results sentence, rejoined to "The training process is illustrated in". Fig. S2 is supplementary and
  not in `raw/`, so the stub `figures/fig-S2.md` was deleted (`gaps.md` item 11).
- "Figure 5 show the general analysis result…" (p. 6) → a sentence of §Results, restored to the body
  text. Figure 5's own caption is on page 8 and is kept there.
No figure file was lost: the seven figures each keep their printed caption and their own `fig-<n>.md`.

## Headings

The PDF outline holds 13 entries (the title and 12 top-level sections). The printed article has 21
headings: the outline's 13, plus `References`, plus seven run-in or display subheadings the outline
omits — `Abstract`, `Datasets`, `Evaluation metrics`, `Method`, `Lysozyme sequences`,
`Malate dehydrogenase sequences` and `Comparative analysis: diverse protein sequences`. All 21 are
present in `fulltext.md` at matching levels; `headings_total` counts the printed headings, not the
outline.

| Heading | In fulltext |
|---|---|
| De novo functional protein sequence generation: overcoming data scarcity… (title) | ✓ |
| Abstract | ✓ |
| Introduction | ✓ |
| Materials and methods | ✓ |
| — Datasets | ✓ |
| — Evaluation metrics | ✓ |
| — Method | ✓ |
| Results | ✓ |
| — Lysozyme sequences | ✓ |
| — Malate dehydrogenase sequences | ✓ |
| — Comparative analysis: diverse protein sequences | ✓ |
| Discussion | ✓ |
| Conclusion | ✓ |
| Key Points | ✓ |
| Acknowledgements | ✓ |
| Author contributions | ✓ |
| Supplementary material | ✓ |
| Conflicts of interest | ✓ |
| Funding | ✓ |
| Data availability | ✓ |
| References | ✓ |

## References

34 entries, numbered 1–34 without gaps, spanning pages 11–12. Counted from the text layer and checked
against 200 dpi renders of both pages. DOI line-break spaces are kept as printed, per the wiki
convention used by the earlier extractions in this project.

**Two reference DOIs had been truncated by the draft builder and were restored** (discrepancy 3).

## Running headers, footers and decoration

Removed from `fulltext.md`: the running header `Briefings in Bioinformatics, 2026, Vol. 27, Issue 2`
(pages 2–12), the printed page numbers, the `|` separator that precedes them, and the two decorative
dot rules that frame the abstract on page 1 (rows of `•` characters, which carry no content). The
page-1 journal line, DOI, publication date and article-type line are kept as labelled front matter. The
"Received / Revised / Accepted" and copyright block at the foot of page 1 is kept as `[^fn-1]`,
referenced from the corresponding-author line.

## Discrepancies found and how they were resolved

1. **All three display equations are destroyed by the text layer (pp. 2, 4, 5).** The PDF stores the
   maths with the fragments out of order and the delimiters mapped to control characters U+0002,
   U+0003 and U+0004 rather than to glyphs — so they are unmapped glyphs that do not appear as U+FFFD
   and that the draft builder's glyph check therefore did not report. Equation (2) arrived as three
   separate lines in the order " log p (Y | X)" / "LCE = −E(X,Y)∼p(x,y)" / ". (2)", and the Module-2
   loss as "2" / "Rθ(R, t, y) −r" / "Ldiff(θ) = Et∼[1,T],R∼qt , where T represents…" with its norm
   bars, exponent and brackets lost. All three were read from 300–400 dpi crops and written to
   `equations.md` in LaTeX, with the symbol definitions the source gives; `fulltext.md` now carries
   them as `$$ … $$` blocks tagged `read_via: visual`. Every remaining control character was removed
   from `fulltext.md` after the equations were restored.
2. **`P(X | Y)` lost its vertical bar once (p. 4).** The text layer produced "ProteinRG aims to learn
   P(X Y) in a hierarchical manner"; the render shows `P(X | Y)`. Restored.
3. **Two reference DOIs were truncated (p. 12).** The draft builder removed the lines `75` and
   `0805923106` as page numbers, but they are the continuations of the DOIs of references 30
   (`…/msb.2011.75`) and 31 (`…/pnas.0805923106`), which break across a line. Verified against the page
   text and the render, and restored. This is the one case in this source where the draft had lost
   content outright.
4. **Figure 1 and Figure 6 captions were attached to the wrong page (pp. 3–4, 9–10).** Both figures
   occupy a page of their own (3 and 9), and the builder had placed both captions under the following
   page's marker, leaving the figure pages empty. Both were moved back, and each figure page now
   carries an inline note that it holds only that figure and its caption, so locators stay exact.
5. **Three body sentences were taken for captions.** Listed under "Caption census" above; all three
   were restored to running prose, and the two spurious figure stubs (`fig-3b.md`, `fig-S2.md`) were
   deleted.
6. **Run-in headings.** Seven printed headings are absent from the PDF outline (see "Headings"); they
   were added at the right places and levels.
7. **List structure lost.** The three Module bullets, the two generation Steps, the four
   comparison-method bullets and the three Key Points had each been flattened into one paragraph with
   `•` characters inline. All were restored as markdown lists; no wording was changed.
8. **Table 1 arrived interleaved with its own caption (p. 10).** The text layer runs the caption, the
   dotted leader rules, the column headers and the data row values together in one block. The caption
   in `fulltext.md` is now the printed caption alone, pointing to `tables/table-1.md`, where the table
   is reproduced from the verified cells.

## Line-break hyphens

`tools/extraction_check.py` finds 57 line-break hyphens in the PDF and settles 49 of them against the
document's own unbroken occurrences; it reports 8 that the document cannot settle. Two further cases
inside reference titles were decided by hand on the same reasoning. All ten are listed here (the eight
the checker reports, plus `deep-learning` and `text-conditional`):

| Page | Broken form | Decision | Reason |
|---|---|---|---|
| 2 | `eval-uates` | joined → "evaluates" | a split word; no compound reading exists |
| 4 | `clas-sify` | joined → "classify" | a split word |
| 5 | `incorpo-rate` | joined → "incorporate" | a split word |
| 5 | `homol-ogous` | joined → "homologous" | a split word |
| 7 | `the-art` | hyphen kept → "state-of-the-art" | the break falls inside the standard hyphenated compound "state-of-the-art", which the sentence is using as a modifier of "Transformer architecture" |
| 11 | `limita-tions` | joined → "limitations" | a split word |
| 11 | `nanoparti-cles` | joined → "nanoparticles" | a split word (in the title of reference 15) |
| 11 | `sensi-tization` | joined → "sensitization" | a split word (title of reference 16) |
| 11 | `effec-tiveness` | joined → "effectiveness" | a split word |
| 12 | `egg-white` | hyphen kept → "hen egg-white lysozyme" | the standard term in the lysozyme literature, and the form used in the title of reference 17 as published |

Two further line-break hyphens inside reference titles were decided the same way and are kept as
published: `deep-learning` (reference 18, "a universal deep-learning model of protein sequence and
function") and `text-conditional` (reference 24, "Hierarchical text-conditional image generation with
CLIP latents"). No `word- rest` sequence remains.

## Checker results (`tools/extraction_check.py`)

Run on a scratchpad copy of the project after the corrections above: **0 errors, 2 warning groups.**

- *hyphens (8):* the eight undecidable cases, each listed with its decision in the table above.
- *paragraphs (20):* every one inspected; none is a real break. They fall into four classes that are
  legitimately not full sentences: front matter printed without terminal punctuation (the journal and
  DOI line, the two affiliations, the keyword line); the three display equations, which end in `$$`,
  and the three prose lines that lead into them ("…which is defined as", "…the following loss
  function,", "…for a given annotation Y = y,"); the data-availability line, which ends in a URL; and
  nine reference entries that end in a DOI. The three genuine mid-sentence breaks the first run found
  were joined and marked inline: page 1 → 2 in the Introduction, a column break inside page 5 in the
  opening Results paragraph, and page 8 → 10 in the Discussion (the Fig. 6, Table 1 and Fig. 7 blocks
  sit between the halves in reading order).
- *quotes:* no wiki page cites this source yet, so the quote check has nothing to compare; it must be
  run again after the source and entity pages are written (§8.1 step 10).
- *artifacts* and *drafts:* clean — no spaced prime, no `word- rest`, no unresolved draft marker, no
  U+FFFD and no `_work/` folder in the copied extraction.

## Text-layer clean-up

- Spacing artefacts closed up (`word ,`, `( x`, `x )`, spaced primes): 238, by the draft builder.
- Control characters from the maths font (U+0002, U+0003, U+0004): removed after the equations were
  restored visually; see discrepancy 1. No U+FFFD remained at any point.
- No rotated text anywhere in this source.
- Typographic slips that are the source's own are kept verbatim and recorded in `gaps.md`: "compared
  twith" (p. 1), "Figure 5 show" (p. 6), "This mode is used" (p. 4), and the OpLGAN / OpL−GAN /
  OpL-GAN and CVAE / CAVE spellings (pp. 8, 10).

## Docling cross-check (words per page)

The draft builder's comparison flagged pages 3, 4, 5, 9, 10 and 12 for inspection. All were resolved:

| Page | Finding | Resolution |
|---|---|---|
| 3, 9 | 0 words in the text layer, 165 / 54 in Docling | These pages carry only a figure and its caption. Docling counts the caption; the text layer attributes it to the following page. Fixed by discrepancy 4; the captions are present once each. |
| 4 | 162 words only in the text layer, 52 only in Docling | The Module bullets and the equation-(2) fragments, read in different orders by the two tools. Resolved by discrepancies 1 and 7; no word is missing from `fulltext.md`. |
| 5 | 100 words only in the text layer | The diffusion-loss equation fragments and the surrounding prose; same resolution. |
| 10 | 81 words only in the text layer | Table 1's caption and cells, which Docling moves into its table structure. Resolved by discrepancy 8. |
| 12 | 73 words only in the text layer | Reference entries that Docling merges; the text-layer split into 34 numbered entries is correct and was verified against the render. |

## Image protocol (§8.1.2)

- True page count from PyMuPDF: 12.
- Every page rendered: pages 3–10 at 200 and 300 dpi by the builder; pages 1, 2, 11 and 12 at 200 dpi
  during this pass; additional crops at 300, 400, 500 and 600 dpi for the equations, the Fig. 2 and
  Fig. 7 panels and the two MSA panels.
- Seven embedded rasters exported losslessly, one per figure; each is the whole figure, so no figure
  was assembled from a page crop.
- Every figure panel was read visually, and every panel description in `figures/` records chart type,
  axes, scales, legend, what is plotted and the trends in words. **No figure in this source prints a
  data value**, so no number was taken from any figure; every panel's "Labelled values" line says
  "none".
- The two MSA panels (Figs. 3c and 5c) are images of sequence alignments. They are described as
  alignments — number of rows, gap structure, degree of conservation — and the individual residues are
  not transcribed: they are not values the article reports, the article prints no sequence in its text,
  and the underlying sequences live in the external repository (`gaps.md` item 3).
- Unreadable: the clipped colour-bar labels of the lower attention map in Fig. 4b (`gaps.md` item 2).
  Nothing else.

## Log line (image coverage)

true page count 12; pages rendered: all 12 (3–10 at 200 and 300 dpi for the figures and Table 1; 1, 2,
11, 12 at 200 dpi to check front matter, the abstract, the Key Points box and the references; crops at
300–600 dpi for the three equations, the Fig. 2 and Fig. 7 panels and the Fig. 3c and 5c alignments);
7 embedded rasters extracted losslessly, one per figure, all read panel by panel; unreadable: the
colour-bar tick labels of the lower attention map in Fig. 4b.
