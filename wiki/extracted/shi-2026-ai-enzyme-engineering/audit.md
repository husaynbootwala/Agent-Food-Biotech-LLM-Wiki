---
source: "shi-2026-ai-enzyme-engineering"
raw_file: "09 structural to de novo.pdf"
extracted: 2026-10-25
pages_total: 16
pages_processed: 16
figures_mentioned: 4
figures_extracted: 4
tables_mentioned: 5
tables_extracted: 5
equations_mentioned: 0
equations_extracted: 0
references_listed: 78
references_extracted: 78
headings_total: 50
headings_in_fulltext: 50
text_poor_pages: []
open_gaps: 7
---

# Extraction audit — shi-2026-ai-enzyme-engineering

A 16-page review in *Journal of Agricultural and Food Chemistry* (2026, 74, 9975−9990), two columns
throughout, with one sideways table on p. 11. Every page has a text layer; no page is text-poor and no
OCR was needed.

## Tools

| Element | Tool | Notes |
|---|---|---|
| Page count, page profile, rendering, figure export | PyMuPDF 1.28.2 | 16 pages; lowest character count is p. 16 (1195), far above the 200-character threshold |
| Body text, headings, captions, references (`fulltext.md`) | PyMuPDF text layer, two-column reading order by `tools/extract.py`, then the corrections below | the text layer keeps the minus-like dashes (U+2212), the typographic quotes and the superscript reference markers |
| Tables 1–4 | Docling 2.140.0 (OCR off) table structure, every cell checked against a 250–300 dpi render | two cells corrected (see Discrepancies 3) |
| Table 5 (rotated) | transcribed by hand from two 250 dpi renders | Docling's output for this page was unusable; see Discrepancies 4 |
| Figures | the four embedded rasters exported losslessly with PyMuPDF (1667–2088 px wide, about 300 dpi at printed size) | each read visually, panel by panel |
| Cross-check of every word | Docling 2.140.0, plus a word-by-word comparison of the PDF text layer against the finished `fulltext.md` | see Completeness check |

## Per-page coverage

Characters are from the PDF text layer. "Rendered" lists what was produced for the image protocol;
renders live in the scratchpad `_work/` and are not part of the wiki.

| Page | Chars | Images | Drawings | read_via | Rendered |
|---|---|---|---|---|---|
| 1 | 4921 | 1 | 86 | text-layer, visual | 200, 300 dpi |
| 2 | 5063 | 1 | 4 | text-layer, visual | 200, 300 dpi; Fig. 1 raster |
| 3 | 4686 | 1 | 4 | text-layer, visual | 200, 300 dpi; Fig. 2 raster |
| 4 | 7004 | 0 | 3 | text-layer | 300 dpi (two hyphenation checks) |
| 5 | 4452 | 1 | 4 | text-layer, visual | 200, 300 dpi; Fig. 3 raster |
| 6 | 6721 | 0 | 8 | text-layer, visual | 200, 300 dpi (Table 1 region) |
| 7 | 6323 | 0 | 9 | text-layer, visual | 200, 250 dpi (Table 2 region) |
| 8 | 3880 | 1 | 10 | text-layer, visual | 200, 250 dpi (Table 3 region); Fig. 4 raster |
| 9 | 6780 | 0 | 3 | text-layer | — |
| 10 | 6390 | 0 | 9 | text-layer, visual | 200, 250 dpi (Table 4 region; reading order checked) |
| 11 | 5379 | 0 | 9 | text-layer, visual | 200, 250 dpi rotated (Table 5, transcribed by hand) |
| 12 | 7065 | 0 | 3 | text-layer | — |
| 13 | 6332 | 0 | 18 | text-layer | — |
| 14 | 8292 | 0 | 3 | text-layer | — |
| 15 | 8194 | 0 | 3 | text-layer | — |
| 16 | 1195 | 0 | 3 | text-layer | — |

The single image on p. 1 is the journal's issue-cover thumbnail ("Pelargonic acid", vol. 74 no. 12); it
carries no content of this article and is not extracted as a figure. The four images on pp. 2, 3, 5 and
8 are Figs. 1–4. The high vector-drawing counts are table rules, the green section headings and the
page furniture, not hidden text.

## Caption census

| Element | Mentioned on pages | Caption on page | Extracted file |
|---|---|---|---|
| Fig. 1 | 2 | 2 | `figures/fig-1.md` + `fig-1.png` |
| Fig. 2 | 3 | 3 | `figures/fig-2.md` + `fig-2.png` |
| Fig. 3 | 5 | 5 | `figures/fig-3.md` + `fig-3.png` |
| Fig. 4 | 9 | 8 | `figures/fig-4.md` + `fig-4.png` |
| Table 1 | 6 | 6 | `tables/table-1.md` + `.csv` |
| Table 2 | 7 | 7 | `tables/table-2.md` + `.csv` |
| Table 3 | 9 | 8 | `tables/table-3.md` + `.csv` |
| Table 4 | 10 | 10 | `tables/table-4.md` + `.csv` |
| Table 5 | 10 (twice) | 11 | `tables/table-5.md` + `.csv` |

Every captioned element is mentioned in the text and every mentioned element has a caption and an
extracted file. Figs. 3 and 4 and Tables 3 and 5 are mentioned on the page before or after the page
that carries them, which is ordinary two-column placement. No supplementary figure or table is cited
(`gaps.md` item 6).

## Heading census

50 printed headings, all present in `fulltext.md` at matching levels:

- the article title (level 3);
- 30 numbered section headings, printed in green: 1; 2 with 2.1–2.6; 3 with 3.1–3.5; 4 with 4.1–4.6;
  5 with 5.1–5.4; 6 with 6.1–6.3 (level 4);
- 14 run-in sub-subsection headings, printed bold-italic at the start of their paragraph and ending in
  a full stop — 3.1.1–3.1.3, 3.2.1–3.2.3, 3.4.1–3.4.3, 3.5.1–3.5.3, 6.3.1, 6.3.2. They are written as
  level-5 headings and the trailing full stop of the run-in style is dropped (level 5);
- 5 back-matter headings: ■AUTHOR INFORMATION, Corresponding Author, Authors, Notes, ■ACKNOWLEDGMENTS
  (levels 4 and 5) — the ■ is printed in the source;
- ■REFERENCES (level 2).

The PDF has no outline, so the headings were identified by their print style (green Myriad semibold for
sections, bold italic for run-in sub-subsections) and checked one by one against the renders. The draft
builder had detected 26 of them; the missing 24 were the 14 run-in headings and the 10 headings the
text layer ran together with the body text (2, 2.1, 4.6, 6, 6.1, 6.2, 6.3 and the back matter).
`fulltext.md` adds no heading of its own beyond the file's own title line; the author byline on p. 1 is
plain text, not a heading.

## References

78 entries, numbered (1)–(78) without a gap, spanning pp. 13–16. Counted from the text layer and
checked against Docling's reading of the same pages; both give 78 in the same order. The highest
reference cited in the body is 78. DOIs broken across lines keep the space exactly as printed, which is
this wiki's convention.

## Running headers, footers and margin stamps removed

Removed from `fulltext.md` and listed here: the running header "Journal of Agricultural and Food
Chemistry" (pp. 2–16), "pubs.acs.org/JAFC" (all pages), the "Review" tab (all pages), the footer
"https://doi.org/10.1021/acs.jafc.6c01781" and "J. Agric. Food Chem. 2026, 74, 9975−9990" (all pages),
the printed page numbers 9975–9990, and the vertical download stamp "Downloaded from
pubs.acs.org/jafcau/article-pdf/74/12/9975/64946092/jf6c01781.pdf by WASHINGTON UNIV user on 26 October
2026" (all pages). The p. 1 front matter — the "Cite This" line, "ACCESS / Metrics & More / Article
Recommendations", the © line and the Received/Revised/Accepted/Published dates — is kept as labelled
front matter.

## Line-break hyphens

132 hyphens fell at a line end. 102 were decided by the document's own unbroken occurrences elsewhere.
The remaining 30 occur only at the break, so the document cannot settle them; each was decided by what
the compound is, and every decision is listed here.

**Joined (a single word split across lines):** `activa-tion` → activation (p. 1);
`pharmaceut-icals` → pharmaceuticals (p. 1); `multiparamet-ric` → multiparametric (p. 2, twice);
`general-izability` → generalizability (pp. 4, 12); `revolu-tionized` → revolutionized (p. 6);
`computa-tionally` → computationally (p. 9); `dimen-sional` → dimensional (p. 9, in
"high-dimensional", whose own hyphen is printed and kept); `multi-parametric` → multiparametric (p. 5 —
the same term the article breaks as "multiparamet-ric" on p. 2, so the one-word form is used
throughout); `valor-ization` → valorization (p. 12); `simu-lation` → simulation (p. 12);
`acknowl-edged` → acknowledged (p. 12); `se-quence-level` → sequence-level (p. 4, a split word whose second half carries the printed hyphen of "sequence-level features"); `galactooligo-saccharides` → galactooligosaccharides (p. 8 —
the draft had kept this hyphen; the standard term is one word and the article abbreviates it "GOS").

**Hyphen kept (a hyphenated compound that happened to break at its own hyphen):** `high-accuracy`
(p. 3); `labor-intensive` (p. 3, confirmed on a 300 dpi crop); `self-supervised` (p. 3);
`GT-Predict` (p. 4, a model name); `isozyme-recognition` (p. 4); `industrial-grade` (p. 6, twice);
`high-pressure` (p. 8); `Ene-reductase` (p. 8 — broken as `Ene-` at the end of p. 7 with the table
block between the halves); `build-test` (p. 9, inside "design-build-test-learn");
`high-parameter` (p. 11); `co-optimized` (p. 12); `hardware-efficient` (p. 13); `multi-enzyme` (p. 13);
`context-dependency` (p. 13); `Low-complexity` (p. 16, in a reference title).

The draft builder had joined all of these; the 15 compounds were restored by hand. One further
break, `data-specifically` (p. 11), turned out not to be a hyphen at all but a dropped em dash (see
Discrepancies 1).

## Other normalisations

- **Em dashes dropped by the text layer.** The PDF encodes its em dashes as the control character
  U+0001, which the draft builder deleted, welding the surrounding words together
  ("networksproviding", "microenvironment factors"). All 12 occurrences — on pp. 1, 2, 4 (×2 pairs),
  8, 10, 11 and 12 — were restored as "—" set solid, as printed.
- **Superscripts and subscripts.** The sequence-space expression on p. 1 is written 20²⁰⁰ with Unicode
  superscripts (the text layer flattens it to "20200"). Subscripts are written plainly, as in the rest
  of this wiki: kcat, Km, t1/2, Tm, CO2. Superscript reference markers are plain digits attached to the
  preceding word, as printed.
- **Dashes.** The article's compound and range dash is the minus-like U+2212 ("stability−activity",
  "60−80%"); it is kept. Two of them fell at a line end with a following space ("stability− activity",
  p. 1; "(30− 80%)", p. 10) and were closed up after checking the renders. Where the article itself
  sets a plain hyphen in the same construction, the hyphen is kept as printed (`gaps.md` item 4).
- No unmapped glyph (U+FFFD) remains, and no zero-width space survives outside the removed stamp.

## Discrepancies found and how they were resolved

1. **Em dashes deleted by the draft builder (12 occurrences).** Found by scanning the PDF text layer
   for control characters. Restored as described above. One of them had been reported by the draft as
   an undecided line-break hyphen (`data-specifically`), which it was not.

2. **Table text left inside the body text (pp. 6–8, 10).** The two-column reader had poured the cells
   of Tables 1–4 into `fulltext.md` as paragraphs, in column order, and in three places the table block
   sat between the two halves of a body sentence. All four blocks were removed — tables belong in
   `tables/` — and the three interrupted sentences rejoined: "As AI continues to bridge the gap between
   structure and function, the boundary between redesigning the old and designing the new will become
   increasingly blurred" (pp. 6–7); "to 'reshape' the pocket of Ene-reductase (SeER)" (pp. 7–8); and
   "using structure-based supervised learning to balance activity and stability.36 Representative AI
   algorithms and tools in enzyme engineering were summarized in Table 4" (pp. 9–10). Each join is
   marked inline with the page-continuation comment.

3. **Two table cells broken mid-word by the text layer (Table 2).** "( B-factor analysis)" and
   "(f lexible−rigid interface)" were read from the 250 dpi render as "(B-factor analysis)" and
   "(flexible−rigid interface)". All other cells of Tables 1–4 matched the renders exactly.

4. **Table 5 (p. 11) is printed sideways and Docling misread it.** Its reading of the rotated cells
   transposed the header into the first data row, merged the two prediction categories and split single
   cells across columns. The whole table was transcribed by hand from two 250 dpi rotated renders
   instead. Its six columns and five data rows are complete, with no merged and no empty cell.

5. **The Table 5 caption and the page-10 reading order.** The draft had taken a 1,200-character body
   paragraph from the left column of p. 10 as the caption of Table 5, and had placed the real caption
   on p. 12. The paragraph is the body text that introduces the table ("The quantitative benchmarks
   synthesized in Table 5 reveal a stratified landscape..."), and it runs on across the column break
   into "still requires extensive experimental directed evolution..."; the two halves were rejoined into
   one paragraph under p. 10. The caption line was moved to p. 11, where the table is printed.

6. **Section headings run together with the body.** Ten headings (2, 2.1, 4.6, 6, 6.1, 6.2, 6.3,
   ■AUTHOR INFORMATION, Notes, ■ACKNOWLEDGMENTS) were embedded mid-paragraph by the text layer, and the
   14 run-in sub-subsection headings were set inline by the article itself. All 24 were lifted out; see
   the heading census.

7. **The page-1 copyright line split a sentence.** "© 2026 American Chemical Society" is printed in the
   left margin between "the" and "potential sequence space is 20²⁰⁰"; the sentence was rejoined and the
   copyright line moved to the front-matter block.

8. **Figures against the text.** All four figures were cross-checked against the passages that cite
   them. Three agree. Fig. 4 names a PLM the text does not discuss (ESM-1b vs ESM3) — `gaps.md` item 2.
   No figure prints a numeric value, so no number was taken from a figure.

9. **Within-source problems that extraction could not resolve** are in `gaps.md`: the duplicated p. 2
   paragraph with its "[ref A]" placeholder, the ESM-1b/ESM3 difference, the three unreconciled de novo
   success rates, the mixed dash forms, "significantly advance" as a noun phrase, the absence of any
   supplementary material, and the unattributed "thrift store"/"bespoke tailoring" quotation.

## Completeness check

Every word of the PDF text layer on pp. 1–13 was compared with the finished `fulltext.md`. The only
words not present are, in every case, one of: a half of a line-break hyphen that was correctly rejoined;
removed page furniture (the header, footer, page number and download stamp); or a table cell, which
lives in `tables/` by design. Nothing else is missing. Pages 14–16 are the reference list, which is
reproduced in full, one entry per line.

`pages_processed` equals `pages_total`; every mentioned figure, table and equation is extracted;
`references_extracted` equals `references_listed`; every printed heading is in `fulltext.md`.

## `tools/extraction_check.py` result

Final run: **0 errors, 2 warning groups**, both inspected.

1. **27 line-break hyphens the PDF cannot settle.** These are the undecided cases described under
   "Line-break hyphens" above; every one is listed there with the decision made and the reason. The
   checker's count differs from the 30 the draft builder reported because three of the draft's cases
   turned out to be something else: `data-specifically` is a dropped em dash, and `Ene-methodology` and
   `galactooligo-saccharides` were artefacts of the table block and of a wrongly kept hyphen.

2. **10 paragraphs that end without final punctuation.** All ten are front matter printed that way:
   the author byline, the "Cite This" line, the keyword list, the Received/Revised/Accepted/Published
   line, and the six author-address blocks of §AUTHOR INFORMATION. None is a broken sentence.

Three errors the checker found on its first run were real and were fixed: the reference titles on
pp. 14 and 15 had been glued to "noxidation", "crossattention" and "topdown", where the article prints
"N-oxidation", "cross-attention" and "top-down" unbroken elsewhere. Two further findings were fixed in
the same pass: the two body sentences that the Table 2 and Table 3 blocks had interrupted were joined
into single paragraphs with the page-break marker inline, and the word "Ene-reductase", which breaks
across pp. 7–8 at its own hyphen, is now written whole with the marker after it.
