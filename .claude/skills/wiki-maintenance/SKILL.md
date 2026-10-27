---
name: wiki-maintenance
description: "Maintain the LLM wiki outside ingest (§8.2, §8.5, §8.6): new, changed, duplicate, versioned or supplementary files in raw/; rebuilding the index and Agreements & Contradictions sections; schema changes to CLAUDE.md or the wiki-* skills; deleting, merging or renaming pages. Use for any of these tasks."
---

# Maintenance: raw/ changes, schema changes, page removal

Load the `wiki-page-format` skill first if it isn't loaded yet: it has the page templates and
conventions this workflow uses.

Section numbers (§) are shared by `CLAUDE.md` and all `wiki-*` skills. The table "Where each section
lives" in CLAUDE.md §8 says which file holds a section. The hard rules in CLAUDE.md §2 always apply.

---

### 8.2 New or changed files in `raw/`
- **A new file appears:** record its SHA-256 and size in the log, then ingest it with §8.1. With version
  control on, the baselines of a whole batch are recorded together in the `update` entry that opens the
  batch (§10.4 step 1), so lint's `raw` check stays clean while the rest of the batch waits its turn; a
  source added outside a batch records its line in its own `extract` entry ("raw/ baseline addition").
  If the user decides not to ingest a file at all, record its baseline line in an `update` log entry, so
  lint's `raw` check stays clean.
  **Record the baseline as the first thing you do.** An unrecorded file in `raw/` is a lint `raw` error,
  and with version control on the pre-commit hook blocks every commit while one is present (§10.3
  section 4) — so until the line is in the log, nothing can be committed, not even unrelated work.
  Writing the line needs no approval; it is an edit to `wiki/log.md`.
- **An existing file's hash differs from the baseline**, or a file disappears: stop and tell the user.
  Do not "fix" `raw/`. Re-ingest only if the user asks, and log it. A re-ingest also rebuilds the
  source's extraction folder; list the extraction files that changed in the log.
- **Re-extraction** (a better tool becomes available, or the audit was wrong): with the user's approval,
  rebuild `EXTRACTION_DIR/<slug>/` in the scratchpad, compare it with the existing folder, replace it,
  append an `extract` log entry naming what changed, and update pages whose citations or numbers are
  affected.
- **Folder metadata:** if `raw/` is on a cloud-synced drive, the folder's own timestamp may change when
  files are read. Only file hashes, sizes and the file set matter.
- **One source page per file in `raw/`**, even when files belong together:
  - **Supplements and separate appendices:** give the file its own source page, with the slug
    `<main-slug>-supp` (or `-supp-b`, … for more). Its "Relation to Other Sources" names the main
    source, and the main source's page links back. Entity pages cite whichever file holds the fact.
  - **Duplicates and versions** (e.g. a preprint and the published version of the same work): ask the
    user before ingesting either. Ingest the version the user names as canonical. If the user wants
    both, ingest both, and record real differences between them (numbers, claims) in the register as
    within-work contradictions or tensions. An exact duplicate (same hash) is never ingested twice.

### 8.5 Index and Agreements & Contradictions maintenance
- Rebuild the affected index sections whenever pages are created, renamed or deleted.
- Regenerate the Agreements & Contradictions sections from the register whenever the register changes
  (§8.1 step 7). Never hand-edit them in a way that diverges from the register.

### 8.6 Schema changes and page removal
- **Changing the manual (`CLAUDE.md`, a `wiki-*` skill, `tools/lint.py` or `.claude/settings.json`)**,
  e.g. adding a category, a category field or a vocabulary value, changing the people policy, or adding
  a source type:
  1. Propose the exact change to the user and get approval.
  2. Edit the file. If a lint check changed, test it on a scratchpad copy with an injected fault
     (§8.4).
  3. Log an `update` entry describing the change.
  4. Bring existing pages into line (e.g. recategorize pages, add new required fields or Profile rows,
     rename vocabulary values on every page that uses them).
  5. Run lint.
- **Deleting or merging pages:**
  1. List the pages to remove and why, and wait for approval. Removing a source page also removes its
     extraction folder; list that folder too.
  2. Before deleting, move any sourced facts worth keeping to the right remaining page.
  3. Replace every link to a removed page with plain text, or a link to the merged page, and reword
     sentences so they still read correctly. Links inside past log entries change only with the user's
     explicit approval (§6.4); without it, leave them and log the resulting lint errors as unfixed.
  4. Update the index and refresh the register sections.
  5. Log an `update` entry naming the removed pages.
  6. Run lint.
