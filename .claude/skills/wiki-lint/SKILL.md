---
name: wiki-lint
description: "Run and act on the LLM wiki lint (§8.4): python tools/lint.py, what each check means, the judgment checks the script can't make, fixing and logging findings, and maintaining tools/lint.py. Use when asked to lint or check the wiki, after any ingest or structural change, or before editing tools/lint.py."
---

# Lint: checking the wiki

Fixing findings edits pages, so also load `wiki-page-format` before fixing anything.

Section numbers (§) are shared by `CLAUDE.md` and all `wiki-*` skills. The table "Where each section
lives" in CLAUDE.md §8 says which file holds a section. The hard rules in CLAUDE.md §2 always apply.

---

### 8.4 Lint
Run `python tools/lint.py` from the project folder. Fix what it reports, re-run, and log a `lint` entry
with the results and anything left unfixed (with reasons).
- `--summary` prints counts only. `--only raw,broken-link` runs selected checks. `--strict` treats
  warnings as failures.
- Exit codes: `0` = no errors (warnings alone still exit `0`), `1` = errors. A setup problem is
  documented as `2`, but the script reports those with `sys.exit("<message>")`, which also exits `1`;
  so `2` never actually occurs. Tell the two apart by whether the output has a `[FAIL]` line, not by
  the code. **With version control on, a non-zero exit blocks the commit** (§10.3 hook, section 4).
- `uncited`, `locators` and `derived` are heuristic, and the warnings need judgment: review those
  findings rather than "fixing" them mechanically. Some checks can't be scripted at all; see the
  judgment checks below.
- **Opt-in checks** (in `OPT_IN` in the script) exist but don't run by default, because their
  false-positive rate is high enough that including them teaches a reader to skip the whole warning
  category. Run one deliberately with `--only <name>`. Currently just `units`; see below for why.
  When a check's findings turn out to be worthless run after run, measure that and propose moving it
  here (§8.6) rather than leaving it to be ignored.

**Maintaining the script:**
- When this section's checks change, update `tools/lint.py` to match. Each check is one `check_<name>`
  function registered in its `CHECKS` table.
- Settings come from the §0 tables (settings, categories, category fields, controlled vocabularies).
  Never hardcode a category, field or vocabulary value in the script.
- Test a changed check against a scratchpad copy of the project with a deliberately injected fault
  (`--root <copy>`). Never inject faults into the real project.
- **Also test it against a real known-bad tree**, which is stronger than an injected fault because it
  shows whether the check fires on defects the wiki actually produced. Export one with
  `git archive <commit-before-the-fixes> | tar -x -C <scratchpad>/prefix`, run `--root` against it and
  against `HEAD`, and confirm the check fires on the former and is quiet on the latter. The commit
  before `lint: full-wiki quality review fixes` (2026-10-26) carries ~125 confirmed defects across the
  classes that review found, so it is the corpus to use. Note that PNGs come out of `git archive` as
  Git LFS pointer files, so `extracted` reports a couple of errors on such a tree; ignore those.
- A check that reports 0 on the known-bad tree is not passing, it is blind. Three checks were blind
  this way until 2026-10-26 (`locators`, `profile-sources`, and `stale` through being a warning).
- Log script changes as `update` entries.
- With version control on, `tools/pre-commit` (§10.3) reads the raw-check
  messages ("CHANGED since baseline", "missing from raw/", "no raw/ baseline", "not in the log
  baseline"). Keep that wording stable, or update the hook to match.
- **The hook blocks commits on lint errors**, so changing a check's severity from warning to error makes
  it a gate on every commit. Before promoting one, run it over the whole wiki and confirm that what it
  reports is always a real defect; a heuristic belongs at warning severity. Promoting one also blocks
  commits until the existing findings are cleared, so clear them in the same change.

**Script checks** (names as printed by the script; details in the header of `tools/lint.py`):
- **Errors:**
  - `structure`: `wiki/` holds only the three meta pages, flat `sources/` and `entities/`, the
    extraction folder `EXTRACTION_DIR`, and the viewer's `.obsidian` and `.trash` folders. No stray
    files, no subfolders, no nested viewer vaults. Inside `EXTRACTION_DIR`: one folder per source slug,
    holding only the listed files plus `tables/` and `figures/`, no deeper folders.
  - `duplicate-filename`: a page name in two page folders (makes links ambiguous, and an empty duplicate
    can hijack them). Files in `EXTRACTION_DIR` are not pages and are exempt.
  - `empty-page`: empty or near-empty notes, usually made by a viewer when a link is clicked.
  - `raw`: every file in `raw/` matches its baseline hash and size; no unrecorded files or subfolders;
    system files ignored (§4, §8.2).
  - `frontmatter`: required fields, allowed `type`/`category`/`source_type`, `sources` lists only
    existing source slugs, `raw_file` exists, pages are in the right folder.
  - `fields`: entity pages carry their category's required frontmatter fields with values from the
    controlled vocabularies, any optional `approach` value is in its vocabulary, and the `## Profile`
    table has every required row (§0 Category fields, §5.5).
  - `extracted`: every source page has a complete extraction folder (`fulltext.md`, `equations.md`,
    `audit.md`, `gaps.md`, `tables/`, `figures/`); the audit frontmatter has all counts and they balance
    (pages processed = total; extracted ≥ mentioned; references and headings complete), or `open_gaps`
    is > 0 and `gaps.md` lists entries; every `table-<n>.md` has its `.csv`, every `fig-<n>.md` has at
    least one image; `read_via` values are in the vocabulary.
  - `quant`: quantitative-data tables have the §7.7 columns; Unit, Organism / strain, Scale and
    Conditions are never blank; Scale is in the `scale` vocabulary.
  - `sources-mismatch`: on entity pages, `sources` equals the "Sources" section and covers every source
    cited in the body.
  - `broken-link`, `broken-anchor`: links to missing pages or headings (code spans ignored). Path links
    and embeds into `EXTRACTION_DIR` must point to existing files; any other path link or embed is
    reported.
  - `orphan`: content pages need an inbound link from another content page; meta pages need only an
    index link.
  - `dup-alias`: a title or alias used by two pages, or an alias equal to another page's name.
  - `index`: the index lists exactly the existing pages.
  - `log`: every source page has an ingest log entry and an extract log entry.
  - `people`: under `no-person-pages`, no person pages and no links to them.
  - `counts`: a claim of the form "N of the M Table K rows" matches the real row count of `table-K.csv`
    in the extraction. Conservative: reported only when no source the page cites has a `table-K` with
    M data rows, so a page citing several sources is not flagged for the check picking the wrong one.
    It verifies the denominator only — the numerator ("17 of the 29 rows naming *E. coli*") depends on
    what is being counted, so state that basis in the text and check it by hand.
  - `source-count`: a phrase like "in either source" or "any of the three sources" agrees with the
    page's own `sources` list. These go stale silently every time a later source is merged into a page
    (§8.1 step 4), and 36 of them had accumulated by 2026-10-26.
- **Warnings:**
  - `stale`: pages named in a register entry must link to it (§8.1 step 8); every entry has a Status.
    `Pages affected` wraps onto continuation lines, and until 2026-10-26 the check read only its first
    line, so a page named on a later line was never checked — the same single-line-regex blind spot
    that hid the `locators` findings. Adding a page to `Pages affected` without giving it an
    `## Agreements & Contradictions` section is the usual cause of a finding here.
  - `rationale-values`: every value in a page's classification frontmatter is accounted for in the
    `Classification rationale` row (§5.5). A value no rationale mentions is one nothing on the page
    supports — on 2026-10-26 two of three findings were values the sources did not support at all. An
    acronym of the value counts as a mention, since rationales often abbreviate.
  - `register-upkeep`: register bookkeeping that goes stale as sources are added — a source page
    claiming "Register entries involving this source: none" when `contradictions.md` names it, the
    preamble's "With N sources ingested" count, and a `Status` line printed before a later `Update`
    block instead of after every one (§6.4).
  - `organism-column`: the `Organism / strain` column of a quantitative-data table holds an organism,
    not the enzyme or model being measured (§7.7). Where a source gives no host, `not stated` or
    `n/a (<reason>)` is the right value; the enzyme's identity belongs in the Quantity column, where it
    already is. `quant` only checks that the cell is non-blank, so an enzyme name passed it.
  - `image-coverage`: every source has a `- image coverage` log line (§8.1.2). Missing means an
    image-reading pass is due.
  - `uncited`: "Key Details" bullet blocks with no locator and no §7.5 label (heuristic).
  - `units` (**opt-in, does not run by default**): numbers in the prose of Overview, Key Contributions,
    Results/Main Claims and Key Details with no unit after them (heuristic; years, locators, citations,
    counts followed by a noun, mutations, EC numbers and strain designations are skipped). Tables are
    covered by `quant`, which is exact. Moved out of the default set on 2026-10-26 with the user's
    approval: it reported 219–220 findings on four consecutive full-wiki lints with no true positive
    among them, and made up more than half of all warning volume. The check cannot tell a measured
    magnitude missing its unit from a number that correctly has none — a GRAS notice or reference
    number, a patent, a count, a ratio, a model version, a page range — because that needs to know what
    the number refers to. Run it with `--only units` if that specific question is ever worth asking.
  - `extracted-orphan`: an extraction folder with no source page yet (normal between the extract and
    ingest steps; a problem if it persists).
  - `gaps-coverage`: every numbered item in a source's `gaps.md` is referenced **by its number** from a
    page — the source page's Limitations, a register entry or an entity page (§7.4). Item numbers are
    collected across the whole paragraph holding the gaps link, so the usual style of one link followed
    by a run of `(item N)` references works, and ranges are expanded. Describing an item without its
    number does not count: the number is what makes the mapping checkable, so add it to the mention
    that already exists. Both numbering styles in use are recognised (`- **(1)** …` and `- 1. **…`),
    and a `gaps.md` with findings but **no** numbering is reported rather than skipped — an unnumbered
    file cannot be checked, and passing it quietly is how this wiki's blind checks came about.
  - `profile-sources`: an entity page with a required Profile and two or more sources whose Profile
    never cites one of them by `[[slug]]` in a **descriptive** row (§5.5). It means a
    later source was merged into Key Details without updating the Profile rows and the classification
    (§8.1 step 4). Re-derive both from all sources, then add the slug to `Sources reviewed`.
    The `Sources reviewed` row is excluded from the match on purpose: it records only that a source was
    weighed, so counting it let a Profile that had never been rewritten pass. Before that exclusion
    (2026-10-26) the check reported 0 on a tree carrying 34 un-re-derived Profiles.
  - `locators`: a quotation followed directly by a `p. N` locator is not on that page of its source's
    `fulltext.md`, judged by the page markers (heuristic; quotations from tables and figures, and those
    not found in `fulltext.md`, are left to `tools/extraction_check.py`). Check the page marker and
    correct the locator, including in the register. The check scans the page with whitespace collapsed:
    pages are hard-wrapped, so most quotations and their citations span a line break, and before
    2026-10-26 the check saw only the 42% that fit on one line and reported nothing.
  - `derived`: a ranking, uniqueness claim or count in the page's own voice with no §7.5 label and no
    stated basis (`count over Table 1`, `by Table 2`). These are the statements the agent computes
    rather than copies, so nothing in the extraction layer can confirm them, and a wrong one reads
    exactly like a sourced fact — the 2026-10-26 review found this the single largest class of defect.
    Either verify the claim and label it with its basis, or drop it. Quotations, table rows and
    callouts are exempt, because there the claim belongs to a source. Heuristic: expect false
    positives where a source's own superlative sits outside quotation marks.
    **It matches a list of phrasings, so its silence is weak evidence.** The list was written from the
    defects of 2026-10-26, which makes it good at those wordings and blind to others; its score against
    the known-bad corpus flatters it for the same reason, because that corpus is where the wordings came
    from. The 2026-10-27 QC pass showed it missing "4 of the 16 sources", "three of the five promoters"
    and "the most widely used host" while catching "the highest" in the same page, and widening it then
    found seven claims on a wiki that had just been reviewed and reported clean. Treat a clean `derived`
    as "no known phrasing matched", never as "no derived claims are wrong", and do the §8.7 read anyway.
    When adding a phrasing, measure both corpora: on 2026-10-27, allowing any noun after `N of the M`
    gained 5 findings on the known-bad corpus and cost 13 false positives on the live wiki, because
    `24 of 24 designs` and `7 of 12 panelists` are results the source measured, not the agent's
    arithmetic. The noun list keeps the distinction, so extend it with corpus- and table-level nouns
    only. Accepting a locator as a stated basis was also tried and rejected: it cut the known-bad
    findings from 95 to 21, since a locator says where to look without showing the count is right.

**Judgment checks the script can't make** (do these during every lint):
- The same entity under two different names (including old species names and trade names): merge into
  the canonical page and update inbound links, with approval if a page is deleted.
- Newer sources that contradict or qualify a claim without a callout, and register entries that are no
  longer accurate.
- Cross-source comparisons of numbers that don't state differences in organism, scale or conditions
  (§7.7).
- Classification values that don't match the Profile evidence, and `Other` values without an
  explanation.
- Under `no-person-pages`, a page that in effect describes an individual.

When lint finds duplicate or empty files, check their sizes and contents. Empty viewer-created stubs
may be deleted with user approval (§8.6, `wiki-maintenance`). A non-empty duplicate needs a merge decision from the user.

---

### 8.7 Reviewing the pages a batch touched
Run this after every ingest batch, between the batch review and the merge (§10.4 step 5). It is the
judgment pass the script cannot do, scoped to where defects actually are.

**Why scoped and not whole-wiki.** The full-wiki review of 2026-10-26 read all 358 pages with nine
agents and found ~125 defects. Every stale Profile and every miscount among them sat on a page that the
most recent batch had touched. A per-batch pass costs roughly a fifth as much and catches the same
classes while the source is still fresh in context. Do a whole-wiki sweep only after a schema change
that alters what pages must contain, or when a check is added that has never run against the corpus.

**Scope:** `git diff --name-only main...ingest/batch-<date> -- wiki/entities wiki/sources`, plus
`wiki/contradictions.md` and `wiki/index.md` if either changed.

**What to look for,** in rough order of how often it has been wrong:

1. **Derived claims** — every count, ranking and uniqueness claim the batch added or touched. Verify it
   against the table or section it is drawn from, then check it carries its basis and a §7.5 label
   (§7.5; lint `derived`, `counts`). This has been the largest defect class every time.
2. **Profiles of merged pages** — for each page the batch added a source to, read every Profile row
   against that source. The row work is what gets skipped (§8.1 step 4; lint `profile-sources`).
3. **Locators in quotations the batch added**, especially where a paragraph spans a page break: the
   citation must name the page carrying the quoted words, not the page the paragraph starts on
   (lint `locators`).
4. **Disagreement with earlier sources** — for each touched page with more than one source, decide
   explicitly between agreement, tension and not-comparable (§8.1 step 5, §7.4). Silence is the default
   outcome when this is skipped, and four tensions reached the wiki that way.
5. The judgment checks above (duplicate entities under two names, classification against Profile
   evidence, cross-source numbers without their conditions, de-facto person pages).

**Delegating it.** Splitting the pages across read-only reviewer agents works, with two cautions learned
on 2026-10-26: give each agent a slice small enough to finish, because two of nine were interrupted
mid-slice and their pages had to be reassigned; and **verify every finding yourself against the
extraction before editing**, because reports came back with claims that were wrong in both directions.
A finding that only a human or a check can settle should be reported, not fixed.

**Record** the result as a `lint` entry: what was found and fixed, what was left and why, and which
pages were read in full.
