---
name: wiki-ingest
description: "Ingest a source document from raw/ into the LLM wiki (§8.1, §9): build its lossless extraction folder (full text, tables, figures, equations, audit) with the image protocol, then write the source page, create or merge entity pages, record contradictions, update the index, register sections and log, then lint. Use whenever the user asks to ingest, add, process or read a paper or file into the wiki, or when raw/ has a file not yet ingested."
---

# Ingest: adding a source to the wiki

Load the `wiki-page-format` skill first if it isn't loaded yet: it has the page templates and
conventions this workflow uses.

Section numbers (§) are shared by `CLAUDE.md` and all `wiki-*` skills. The table "Where each section
lives" in CLAUDE.md §8 says which file holds a section. The hard rules in CLAUDE.md §2 always apply.

---

### 8.1 Ingest (one source at a time)
0. **Version control (only if `VERSION_CONTROL` is on):** sources are ingested in batches of
   `INGEST_BATCH_SIZE` (§0). If this is the first source of a batch, open the batch first
   (`wiki-version-control` skill, §10.4 step 1): record the batch's raw/ baseline, get the batch
   approval, create the batch branch. Otherwise continue on the branch the batch already has. Commit
   the extraction after step 1 and the pages after step 10 (§10.4 step 2); the merge and the push
   happen once, after the last source of the batch.
1. **Extract the source losslessly** into `EXTRACTION_DIR/<source-slug>/` (§8.1.1), with the image
   protocol (§8.1.2) and the tools in §8.1.3. Finish the audit and `gaps.md`, then append the `extract`
   log entry (§6.4) and run `python tools/lint.py --only extracted,raw` **and
   `python tools/extraction_check.py <slug>` (§8.1.4)**. Fix every error the checker reports, and
   inspect every warning and record what you decided in `audit.md`.
   - **File new since the baseline?** First follow §8.2 (`wiki-maintenance` skill): check whether it
     duplicates, versions or supplements a source already in the wiki. Its baseline line was recorded
     when the batch was opened (§10.4 step 1); if it was not — a source added mid-batch, or version
     control `off` — record it now, in the `extract` entry.

2. **Read the source fully,** from the extraction and, where the audit flags doubt, from the PDF itself.
   Text extraction alone is not a full read: read every figure and table description.
   - **Very large sources** (e.g. more than ~150 pages): you may delegate reading of sections to helper
     agents if available. Each must return structured, location-cited notes plus verbatim key quotes.
     Read the introduction and conclusion yourself. **Verify every quote you rely on for a
     contradiction or definition** against the raw text before using it.
   - Log what was delegated, skimmed or not read.
3. **Create the source page** from §6.2, including Experimental System, Conditions & Scale, Quantitative
   Results (§7.7) and Figures & Tables.
4. **Extract entities:** list candidates and apply §5.2 (including the always-a-page rule), §5.4 (variants
   as rows) and §5.5 (category fields). Do not extract people (§5.3). For each qualifying entity:
   - **If the page exists:** read it, then merge in the new information under a source-attributed
     subsection. Add the slug to `sources`, add new aliases, add the "Sources" line, extend the
     classification fields and Profile rows, add Variants and Quantitative Data rows, and bump
     `updated`. Re-derive every Profile row and the classification fields from all the page's
     sources, keeping each row a short cross-source summary (§5.5): cite the sources that determine a
     value by `[[slug]]`, move long lists to the Variants and Quantitative Data tables, and add the new
     slug to the `Sources reviewed` row. A merge that only adds a Key Details subsection leaves a stale
     Profile (lint `profile-sources`). If the page now has more than 5 sources, regroup Key Details by
     theme (§6.3, hub pages). Check that each existing alias still names exactly this page's subject.
     Compare the new claims with the existing ones, taking conditions and scale into account (§7.7). If
     they conflict, add a callout and, per the register rule in §7.4, a register entry (§6.4).

     > **This is the step most often skipped, and the skip is invisible without looking.** Of the ~125
     > defects found on 2026-10-26, 28 were Profiles left stale by exactly this shortcut: the slug went
     > into `sources` and `Sources reviewed`, a Key Details subsection was appended, and no descriptive
     > row was touched. The instruction above already said to re-derive the rows; it was not followed,
     > and the check that should have caught it counted the `Sources reviewed` row and passed. When
     > merging, open the Profile and read each row against the new source **before** writing the Key
     > Details subsection, so the row work cannot be left until after the interesting part is done.
     > The symptoms to look for afterwards: a row saying "either source" on a page with three sources,
     > a `not stated` that the new source actually states, and a `Scale` or `Source organism` the new
     > source supplies.
   - **If it is new:** create it from §6.3.
5. **Compare with earlier sources:** fill in "Relation to Other Sources". Re-examine open register
   entries for which the new source provides evidence, and append an `Update ([[slug]])` line.

   Do this **page by page, not only source by source**: for every existing page the new source was
   merged into, decide explicitly between three outcomes — the sources agree (say so, or say nothing),
   they are in tension or conflict (callout plus register entry, §7.4), or the comparison is not
   meaningful because organism, scale or conditions differ (say that next to the numbers, §7.7). Writing
   nothing is only correct for the first case, and it is the default outcome when this step is done from
   the source page alone. The 2026-10-26 review found four between-source tensions that no page or
   register entry mentioned, each one visible on a page both sources touch: a regulatory status one
   source calls unauthorized and another calls approved, a Tm claim no reported value supports, two
   titres for one protein from different primary studies, and a four-source divergence on one remedy.
   A new source that contradicts a *review's own cited reference* counts too (§7.4): the ESM-Ezy case,
   where a review's text and its reference list name different enzyme classes, decided what the wiki
   states on two pages and had no entry.
6. **Link:** the source page links to all its entities and to its extraction files. Entities link back
   and to each other via Relationships.
7. **Update the index:** add or refresh entries for every page created or changed (§6.4).
8. **Refresh the Agreements & Contradictions sections:** for every page named in "Pages affected" of any
   register entry, regenerate that page's section from the register. Entity pages get the section;
   source pages get the "Register entries involving this source" line. Remove links to entries that no
   longer list the page.
9. **Append the `ingest` log entry** (§6.4).
10. **Run lint (§8.4, `wiki-lint` skill)** and fix what it finds, then run
    `python tools/extraction_check.py <slug>` once more — now that the pages exist, its quote check
    compares every quotation on them against the extraction (§8.1.4). Log both.

    A clean lint is necessary and not sufficient: the checks test what can be tested mechanically. When
    the batch is finished, review the pages it touched (§8.7 in `wiki-lint`) before the merge — that is
    where the derived claims, the merged Profiles and the cross-source comparisons get judged.

#### 8.1.1 Extraction layer (lossless; one folder per source)
The goal is that **nothing in the source is lost**: every paragraph, caption, footnote, table cell,
figure panel, equation, reference and appendix exists in `EXTRACTION_DIR/<source-slug>/`. Work in the
scratchpad, then copy the finished files into the folder.

**Files** (layout in CLAUDE.md §4):
- **`fulltext.md`**: the whole text in reading order.
  - Page markers on their own line: `<!-- page 7 -->` (PDF page index, 1-based).
  - Two-column and multi-column layouts are put into reading order; running headers, footers and page
    numbers are dropped (say so in the audit), but nothing else is.
  - **No sentence and no word is left broken by the layout** (§8.1.4): paragraphs interrupted by a
    column break, a page break or a figure caption are joined, and words hyphenated at a line end are
    resolved. Where a join crosses a page, mark the break inline:
    `<!-- page 8 continues this paragraph | read_via: text-layer -->`, so locators stay exact.
  - Section headings as markdown headings with the source's numbering (`## 3.2 Directed evolution`).
  - Captions in place, verbatim, as `> **Fig. 2.** <caption>` / `> **Table 1.** <caption>`, followed by
    the path of the extracted file.
  - Footnotes at the end of their page block, marked `[^fn-n]`. Equations inline as `$$ … $$` with
    their number. Tables are not re-typed here, only referenced.
  - References: the full list, one per line, numbered as in the source.
  - Appendices, supplementary pages, author statements, data-availability and funding sections included.
  - **Provenance tags:** a page block's default method follows its marker, e.g.
    `<!-- page 7 | read_via: layout-tool -->`; any element obtained differently is tagged inline with
    `<!-- read_via: ocr -->` or `<!-- read_via: visual -->`. Values come from the §0 `read_via`
    vocabulary.
- **`tables/table-<n>.csv`** and **`tables/table-<n>.md`** for every table (`table-a1` for appendix
  tables; `table-<n>-part<k>` for tables split across pages, then also a merged CSV). The CSV holds the
  cells exactly (UTF-8, header row, units kept in headers or cells as printed, merged cells repeated and
  noted). The `.md` holds: caption verbatim, page, the table as markdown, footnotes and abbreviations
  verbatim, `read_via`, tool, and any cell that could not be read (`[illegible]`, also in `gaps.md`).
- **`figures/fig-<n>.png`** (and `fig-<n><panel>.png` per panel when useful) rendered per §8.1.2, and
  **`figures/fig-<n>.md`** with: caption verbatim; page; `read_via`; for each panel: chart type, axes and
  units, scales (log/linear), legend entries, what is plotted, trends in words, and **only labelled
  values** (numbers printed on the figure, as printed); for schematics and structures, every label and
  arrow in reading order; for photos, what is shown. Never estimate unlabelled values from bar heights or
  point positions; write "values not labelled".
- **`equations.md`**: every numbered and unnumbered display equation in LaTeX, with number, page,
  `read_via`, and the definition of every symbol as the source gives it. Write `none` if there are none.
- **`audit.md`**: the completeness check, with machine-readable counts in frontmatter (lint reads them):
  ```yaml
  ---
  source: <slug>
  raw_file: "<exact filename in raw/>"
  extracted: YYYY-MM-DD
  pages_total: 19            # from the PDF library
  pages_processed: 19
  figures_mentioned: 7       # distinct figure numbers cited or captioned in the text
  figures_extracted: 7       # fig-<n>.md files
  tables_mentioned: 3
  tables_extracted: 3
  equations_mentioned: 0
  equations_extracted: 0
  references_listed: 182     # entries in the reference list
  references_extracted: 182
  headings_total: 24         # headings in the source (from the PDF outline or layout tool)
  headings_in_fulltext: 24
  text_poor_pages: []        # pages with < ~200 extractable characters
  open_gaps: 0               # entries in gaps.md
  ---
  ```
  Body: tools and versions used per element type; per-page table (page, characters, images, drawings,
  `read_via`, rendered at dpi); the caption census (each figure, table and equation number: mentioned
  on pages / captioned on page / extracted file); the heading list with a tick for each found in
  `fulltext.md`; how running headers were removed; every discrepancy found (text vs. table, text vs.
  figure, tool vs. tool) and how it was resolved.
- **`gaps.md`**: every discrepancy or loss not resolved — illegible cells, missing panels, references
  to material not in `raw/` (e.g. online supplements), count mismatches — one bullet each with page and
  reason. Write `none` if there are none. Never fill a gap from memory.

**Completeness rules:** `pages_processed` equals `pages_total`; every mentioned figure, table and
equation is extracted, and every caption found is mentioned (or the difference is in `gaps.md`);
`references_extracted` equals `references_listed`; every heading is in `fulltext.md`. Lint's `extracted`
check enforces the counts.

**Cross-check:** compare the layout tool's text with the PDF text layer page by page (character counts
and a sample of sentences, numbers and minus signs). A tool that drops text, reorders columns wrongly or
corrupts numbers is overruled by the other method; record which one was used.

#### 8.1.2 Image protocol (all paginated or visual sources)
Text extraction misses content that lives in images or drawn outlines: figure panels, plots, screenshots,
tables rendered as images, scanned pages, and pages whose text was converted to vector shapes (e.g.
journal reporting summaries). It can also silently corrupt numbers (e.g. dropped minus signs). For every
source:
1. **Get the true page count** from a PDF library (e.g. PyMuPDF), not by counting form-feeds in
   `pdftotext` output, which can add a phantom final page.
2. **Profile every page:** extractable text characters, embedded fonts, images (size and placement), and
   vector-drawing count. Flag a page for image reading if:
   - it has little or no extractable text (< ~200 characters), or no fonts but many vector drawings;
   - it contains a figure, a raster image or a table; or
   - its extracted text is garbled (scattered labels, broken words, missing symbols).
3. **Render flagged pages and every figure and image-only table** at ≥ the `RENDER_DPI` values in §0
   (200 dpi for figures and tables; 300 dpi for small text, quoted text and labelled values). Crop
   panels so small text is legible. Save the figure crops to `figures/`; keep other renders in the
   scratchpad.
4. **Transcribe image-only tables** into CSV and markdown (`read_via: visual`), and **read every figure
   panel, not just the caption.** Record numbers, labels, example inputs and outputs, sequences,
   mutations and structures that add to or differ from the text.
5. **Scanned pages:** OCR them, then check the OCR against the rendering visually (`read_via: ocr`; any
   correction from the visual check is noted in the audit).
6. **Cross-check figures against the text** (numbers, signs, counts, claims). List every mismatch in
   the audit and in `gaps.md`; it becomes a register entry and callout only if it changes or leaves
   undecidable what the wiki states (§7.4), otherwise it is noted in the source page's Limitations. Interpretations
   a figure leaves open are labelled `(ingest observation)`.
7. **Read non-body pages too:** reporting summaries, checklists, appendices, graphical abstracts and
   supplementary pages bundled in the file. If material is referenced but not in `raw/`, record it in
   `gaps.md` and on the source page.
8. **Log the coverage** in the `image coverage` line: true page count, pages rendered and why, and
   anything unreadable.

#### 8.1.3 Tools by source type
- **PDF (text layer present):** start with the draft builder, run with the `TOOLS_ENV` Python:
  ```
  <TOOLS_ENV python> tools/extract.py "<raw filename>" <slug> --out <scratchpad>
  ```
  It writes `<scratchpad>/<slug>/` the same way for every PDF: the page profile, `fulltext.md` from the
  text layer (multi-column reading order, running headers removed, hyphens decided by the document's own
  evidence, paragraphs joined across breaks, headings from the outline, captions, references one per
  line), OCR of text-poor pages, lossless image export and renders in `_work/`, Docling tables and a
  Docling cross-check, figure stubs and an audit with the counts. Everything it cannot do is marked
  `TODO(extract)`: reading figures, verifying tables against renders, undecidable hyphens, run-in
  headings, equations, unmapped glyphs (left as U+FFFD), OCR verification, the reference split of
  author-year lists. Resolve every marker with the image protocol (§8.1.2) and the tools below, then
  copy the folder **without `_work/`** into `EXTRACTION_DIR`. The `drafts` check of
  `tools/extraction_check.py` reports every marker, glyph or `_work/` left behind. If the draft is
  wrong for a source (e.g. an unusual layout), say so in the audit and build the text another way.
  The tool order for anything beyond the draft is `EXTRACTION_TOOLS` (§0):
  1. Layout-aware converters for reading order, headings, captions and tables: Docling, then Marker,
     then MinerU.
  2. Table extraction: the layout tool's tables, checked against pdfplumber (or camelot for ruled
     tables); a disagreement is resolved visually.
  3. Fallback and cross-check: PyMuPDF `get_text` (with `sort=True` or blocks) or `pdftotext -layout`.
  Record in the audit which tool produced each element type, with versions.
- **Scanned PDF or image files:** no text layer. OCR (the layout tool's OCR, or Tesseract), then verify
  visually per §8.1.2.
- **HTML or Markdown:** read the text directly into `fulltext.md` (cite by heading or anchor); extract
  tables and figures as above. In the log's image-coverage line, write "not paginated" and list the
  images inspected (§6.4). `pages_total` and `pages_processed` are `0`.
- **Other formats** (slides, spreadsheets, audio/video transcripts): ask the user how to treat them before
  the first ingest. Then add the method here as a schema change (§8.6).

**Installing:** Docling, Marker, MinerU and OCR engines go into `TOOLS_ENV` (CLAUDE.md §3), created once
with the user's approval. PyMuPDF and pdfplumber may go into the scratchpad (`pip install --target
<scratchpad>/pylib pymupdf pdfplumber`, run with `PYTHONPATH=<scratchpad>/pylib`). If a preferred tool
cannot be installed or fails on a source, use the next one and say so in the audit and the log.
- **Page rendering:** PyMuPDF (`page.get_pixmap(dpi=..., clip=...)`) renders PDF pages and crops to
  PNG.

#### 8.1.4 Text fidelity: hyphens, paragraphs and the extraction checker
A PDF's text layer preserves the *typesetting*, not the text. Three of its artefacts survive every
element count a lint can do, and each one silently changes what the source says. Resolve all three while
building `fulltext.md`, then prove it with `tools/extraction_check.py`.

**1. Line-break hyphens.** A word broken at a line end carries a hyphen that is not part of it. Closing
it up is right for a split word (`reconstruc-tion` → "reconstruction") and wrong for a compound that
happened to break there (`cell-type-specific` → "celltype-specific" destroys the term). Neither "always
join" nor "always keep" is safe.
- **The arbiter is the document itself:** does the same word occur elsewhere in the same PDF *within a
  line*, hyphenated or not? That settles most cases.
- **Never let a second extraction tool arbitrate.** Docling, Marker and MinerU de-hyphenate with the same
  blunt rule and make the same mistake on the same words, so agreement between tools proves nothing here.
- **Cases the document cannot settle** (the word occurs only at the break): decide by what the compound
  is — a split word, or a compound that is standard in the field — and list every such decision in
  `audit.md`. For a product, model or paper title, check the name as it is published rather than guessing.
- Breaks before an **uppercase** letter are their own class: `Uni- Prot` → "UniProt", but
  `Antigen- Specific` → "Antigen-Specific". Decide each one; there are rarely many.
- A **suspended hyphen** is genuine and stays: "genome- and chromosome-scale".
- Never leave `word- rest`: a hyphen followed by a space is always an unresolved break.

**2. Paragraphs broken by the layout.** A sentence that runs across a column break, a page break, or
around a figure caption must be joined into one paragraph. Leaving the halves apart is not lossless in
practice: the sentence reads as truncated, and no quotation spanning the break can ever be verified.
- Keep the paragraph under the page where it **begins**, and mark the break inline:
  `<!-- page 8 continues this paragraph | read_via: text-layer -->`. Locators stay exact, because the
  marker still says where each page starts.
- Watch for the case where something sits *between* the halves in reading order — a figure caption, a
  table block, a whole page of figures. The halves are then not adjacent, and a naive joiner misses them.
- Front matter legitimately ends without punctuation (author lists, affiliations, "Cite This" lines).
  Those are not breaks; leave them.

**3. Glyph artefacts.** The text layer may place a prime away from its digit (`5 ′ UTR` for "5′ UTR"),
drop an unmapped glyph (em dashes are a common casualty), or lose inter-word spaces in a whole line.
Compare a rendering at ≥ 300 dpi where a line looks wrong. Note that `60 °C` is **not** an artefact: SI
puts a space between the number and °C.

**Then run the checker** (read-only; it never writes anything):

```
python tools/extraction_check.py <slug>        # one source; omit the slug for all of them
python tools/extraction_check.py --only=hyphens,paragraphs,quotes,artifacts
```

It decides every line-break hyphen in the PDF against the document's own unbroken occurrences and
reports, **as errors**, the ones the extraction got wrong, any dangling `word- rest`, and spaced primes;
**as warnings**, the hyphens the document cannot settle (listed one by one, with the choice the
extraction made), paragraphs that still end mid-sentence, and quotations on wiki pages that do not occur
in the extraction. It exits non-zero if any error was found. PDF reading needs PyMuPDF (`TOOLS_ENV`);
without it the hyphen check is skipped and the rest still runs.

Errors are fixed before any page is written. Warnings are judgement calls: inspect each one and record
the decision in `audit.md`, so the next reader can see what was decided and why.

**The quote check is also the last gate of an ingest.** Run it again after the pages are written (§8.1
step 10): every quotation on every page citing the source must occur in the extraction folder of one of
the sources that page cites. Each page is reported once, under the first of its sources being checked;
editorial insertions in square brackets and nested quotations written with single quotes are accepted.
A real mismatch is either a misquotation on the page or a defect in the extraction — the defects
described above were found exactly this way. Lint's `locators` check then confirms that quotations sit
on the page their locator names.

---

## 9. Definition of done for an ingest
An ingest is complete only when all of these hold:
- The extraction folder is complete: `fulltext.md`, `equations.md`, `audit.md`, `gaps.md`, `tables/`
  and `figures/`, with every element tagged by `read_via`.
- The audit balances (pages, figures, tables, equations, references, headings) or every difference is
  in `gaps.md`; lint's `extracted` check passes.
- `python tools/extraction_check.py <slug>` reports **no errors**, and every warning it raised has been
  inspected and the decision recorded in `audit.md` (§8.1.4) — including the quote check re-run after
  the pages were written.
- The whole source was read: text plus the image protocol, with any gaps logged.
- The source page is filled in, every claim is cited with locators, and every number is in a
  quantitative-data table with unit, organism or strain, scale and conditions (§7.7).
- Qualifying entities are created or merged, with no duplicates; category fields and Profile rows are
  filled; variants are rows on their parent; people are handled per §5.3.
- On every existing page this source was merged into, the Profile rows and classification fields cover
  all of the page's sources (lint `profile-sources` is clean for those pages), and every alias still
  names exactly the page's subject (no alias for a narrower, broader or different thing).
- Lint's `locators` check is clean for this source's quotations, and the quote check of
  `tools/extraction_check.py` reports no unexplained mismatch.
- Conflicts with earlier sources, and within-source problems that change a wiki statement (§7.4), are
  in the register and called out on pages; minor within-source slips are in `gaps.md` and the source
  page's Limitations,
  with conditions noted for numeric claims.
- **Every numbered `gaps.md` item is referenced by its number from a page** — the source page's
  Limitations, a register entry or an entity page (lint `gaps-coverage`). Writing an item into the
  extraction and never carrying it onto a page leaves a known problem with the source invisible to
  every reader of the pages; 31 items were in that state on 2026-10-26. Number the items when writing
  `gaps.md`, so the mapping can be checked at all.
- **Every count, ranking and uniqueness claim written in the wiki's own voice carries a §7.5 label and
  the basis it was derived from** (lint `derived`, `counts`). These are the statements the extraction
  layer cannot confirm, and they were the largest single defect class found on 2026-10-26.
- **A clean check counts as evidence only for a check that has been shown to fire.** `profile-sources`
  and `locators` were both listed as gates here and both passed on a tree holding 28 stale Profiles and
  22 wrong locators, because each tested a proxy. Before trusting a check you have not seen fail, run
  it against the known-bad corpus named in `wiki-lint` (maintaining the script).
- The index, the Agreements & Contradictions sections and the log (`extract` and `ingest` entries) are
  updated.
- Lint passes, or the remaining issues are logged with reasons.
- `raw/` is unchanged.
- With version control on: the user has reviewed the changes, and the extraction and the ingest are
  committed separately, merged and pushed, each with the user's approval (§10.4).
