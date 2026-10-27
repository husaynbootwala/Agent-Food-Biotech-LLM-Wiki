# CLAUDE.md — LLM Wiki Schema & Operating Manual

Operating manual for an **LLM-maintained wiki** (Karpathy "LLM wiki" pattern), in two parts: this file
holds what every session needs, and the `wiki-*` skills in `.claude/skills/` hold one job each, loaded
when that job starts (§8). Project-specific choices live only in **§0 Project configuration**.

---

## 0. Project configuration (the ONLY section to change for a new wiki)

> **For a new wiki:** copy this file, `.claude/skills/` and `tools/` (`lint.py`, `extraction_check.py` and
> `extract.py`) into the new project root,
> replace the values in this section (the settings table, the category table, the category-fields table
> and the controlled vocabularies), and show the result to the user for approval before doing anything
> else (§8.0). Nothing outside §0 should need editing. If something does, record it as a schema change
> (§8.6). `tools/lint.py` reads all four tables, so keep their layout: one row per item, values in
> backticks.

| Setting | Value for this project | What it controls |
|---|---|---|
| `TOPIC` | Food biotechnology: precision fermentation; microbial and cultivated protein; enzymes in food processing; fermented foods; strain and metabolic engineering; synthetic biology for food; computational and AI-driven biodesign; novel-food safety and regulation | Purpose statement; what counts as relevant |
| `SOURCE_TYPES` | `paper` (PDF research articles and reviews) | Allowed `source_type` values (§6.2) and extraction methods (§8.1.3) |
| `ENTITY_CATEGORIES` | `enzyme`, `organism-strain`, `gene-protein`, `compound-metabolite`, `substrate-ingredient`, `food-product`, `process`, `pathway`, `equipment`, `analytical-method`, `metric`, `regulatory-safety`, `organization`, `concept`, `engineering-method`, `computational-model`, `dataset` | Allowed `category` values (§5.1). Each one is defined in the category table below |
| `PEOPLE_POLICY` | `no-person-pages` | §5.3. The alternative is `person-pages` (allows `category: person`). Eponymous methods, models and organisms are ordinary entities |
| `SOURCE_SLUG_PATTERN` | `<first-author-surname>-<year>-<short-title>` | Source filenames (§7.1) |
| `LOCATOR_STYLE` | `§<section>, p. <PDF page index>` | Citation locators (§7.3) |
| `LANGUAGE` | English | Language of wiki pages (quotes stay in the source language) |
| `VIEWER` | Obsidian-compatible markdown (also readable as plain markdown) | Link, embed and callout syntax (§7.2, §7.4) |
| `EXTRACTION_DIR` | `wiki/extracted` | Persistent, lossless extraction layer: one folder per source (§4, §8.1.1) |
| `EXTRACTION_TOOLS` | `docling`, `marker`, `mineru`, `pdfplumber`, `camelot`, `pymupdf`, `pdftotext`, `ocr` | Order of preference for extraction (§8.1.3): layout-aware first, then text-layer fallback, OCR for scanned pages |
| `RENDER_DPI` | `200` (figures and tables), `300` (small text, quoted text, labelled values) | Minimum resolution for rendered images (§8.1.2) |
| `TOOLS_ENV` | `C:/Users/Tanglab/.wiki-tools/venv` | Persistent Python environment for heavy extraction tools, outside the project (§3) |
| `VERSION_CONTROL` | `git-github` | §10 (`wiki-version-control` skill): git, with a private GitHub repository as backup. The alternative is `off`; if `off`, skip §10 entirely |
| `INGEST_BATCH_SIZE` | `5` | How many sources are ingested on one branch before the batch is merged and pushed (§10.4). Each source still gets its own `extract:` and `ingest:` commits. `1` restores the one-source-per-branch workflow |

**Category table.** One row per value in `ENTITY_CATEGORIES`, saying what belongs in it. Rewrite this
table together with `ENTITY_CATEGORIES` for a new wiki.

| category | Meaning | Examples |
|---|---|---|
| `enzyme` | A catalytic protein, as an enzyme class or a specific enzyme; engineered variants are rows on its page (§5.4) | α-amylase, transglutaminase, chymosin, β-galactosidase |
| `organism-strain` | An organism relevant to food: production hosts, starter and probiotic cultures, pathogens and spoilage organisms; a species, or a named strain when it meets §5.2 on its own; derivatives are rows on its page (§5.4) | *Komagataella phaffii*, *Fusarium venenatum* A3/5, *Lactobacillus plantarum*, *Listeria monocytogenes* |
| `gene-protein` | A gene, a non-catalytic protein, or a genetic part | leghemoglobin, β-lactoglobulin, ovalbumin, AOX1 promoter |
| `compound-metabolite` | A defined chemical species, including when it serves as a substrate | heme, lactose, 2′-fucosyllactose, ethanol |
| `substrate-ingredient` | A feedstock, medium component or food ingredient that is a material, not one defined molecule | whey, molasses, corn steep liquor, soy protein isolate |
| `food-product` | A finished or intermediate food, or a specific commercial product | mycoprotein, cultivated meat, yogurt, kimchi |
| `process` | A production, processing or downstream procedure | precision fermentation, solid-state fermentation, enzymatic hydrolysis, spray drying |
| `pathway` | A metabolic, biosynthetic, degradation, secretion or signalling pathway, or a regulatory network, taken as one series of reactions or interactions in an organism; its enzymes, genes and compounds have their own pages and link to it with `part-of`. A laboratory procedure is a `process` or `engineering-method`, not a pathway | mevalonate pathway, shikimate pathway, unfolded protein response, Leloir pathway |
| `equipment` | Physical equipment and platforms | stirred-tank bioreactor, airlift bioreactor, extruder |
| `analytical-method` | A laboratory or sensory method used to measure or characterize | HPLC, LC-MS/MS, differential scanning calorimetry, sensory panel |
| `metric` | A measured or computed quantity | kcat/Km, melting temperature (Tm), titer, yield, half-life |
| `regulatory-safety` | A regulation, regulatory status, authority procedure or safety-assessment concept | GRAS, EU novel food authorization, QPS status, allergenicity assessment |
| `organization` | Companies, regulators, labs, institutions | EFSA, FDA |
| `concept` | An abstract idea, phenomenon or framing | stability–activity trade-off, biocatalysis, food security |
| `engineering-method` | A laboratory technique for engineering, screening or modifying enzymes, proteins or organisms | directed evolution, site-directed mutagenesis, CRISPR-Cas9 genome editing, high-throughput screening |
| `computational-model` | A computational model, algorithm, software or simulation method used for prediction, design or analysis | AlphaFold2, ProteinMPNN, RFdiffusion, molecular dynamics, genome-scale metabolic model |
| `dataset` | A named collection of data that sources train on, benchmark against or draw their material from: a database, a curated dataset or a benchmark. The software that queries it is a `computational-model`; the data itself belongs here | BPS-1000, BRENDA, UniRef50, BTP640 |

(Example category sets for other subjects are in `wiki-init`.)

**Category fields.** Fields that entity pages of a category must carry (§5.5, §6.3). Frontmatter fields
take values from the controlled vocabularies below, as an inline list (`[A, B]`) when more than one applies.
Profile rows are rows of the page's `## Profile` table; every listed row must be present, with
`not stated` or `n/a (<reason>)` when the sources give nothing. Categories not listed have no extra fields.

| category | required frontmatter fields | required Profile rows |
|---|---|---|
| `computational-model` | `model_class`, `validation`, `code_or_weights_available` | `Architecture`, `Task`, `Inputs`, `Outputs`, `Training data`, `Performance`, `Validation details`, `Code or weights`, `Source wording`, `Classification rationale` |
| `enzyme` | `engineering_approach` | `EC number`, `Source organism`, `Mutations`, `Screening or selection method`, `Library size`, `Rounds`, `Measured improvements`, `Approach combination`, `Source wording`, `Classification rationale` |
| `organism-strain` | `engineering_approach` | `Species`, `Food role`, `Parent strain`, `Genetic modifications`, `Products`, `Approach combination`, `Source wording`, `Classification rationale` |
| `process` | `approach` | `Steps or unit operations`, `Key parameters`, `Scale`, `Approach combination`, `Source wording`, `Classification rationale` |

**Controlled vocabularies.** The only place allowed values are defined. Matching is exact (case
included). `Not stated` is for sources that don't say; `Other` must be explained in the Profile.

| field | allowed values |
|---|---|
| `model_class` | `GenAI`, `Deep Learning`, `Machine Learning`, `Statistical`, `Mechanistic/Kinetic`, `Constraint-based/Systems Biology`, `Physics-based/Molecular Simulation`, `Hybrid`, `Other`, `Not stated` |
| `validation` | `computational only`, `experimentally validated`, `both`, `Not stated` |
| `code_or_weights_available` | `code and weights`, `code only`, `weights only`, `web server or API only`, `none`, `Not stated` |
| `engineering_approach` (enzyme) | `Rational design`, `Semi-rational design`, `Directed evolution`, `ML-guided engineering`, `De novo design`, `Ancestral sequence reconstruction`, `Natural/unengineered`, `Other`, `Not stated` |
| `engineering_approach` (organism-strain) | `Rational metabolic engineering`, `CRISPR/genome editing`, `Adaptive laboratory evolution`, `Random mutagenesis`, `Heterologous expression`, `Synthetic biology circuit design`, `Computational/ML-guided`, `Natural isolate`, `Other`, `Not stated` |
| `approach` | `One-factor-at-a-time`, `DoE/RSM`, `ML-guided`, `Mechanistic modelling`, `Empirical/trial-and-error`, `Other`, `Not stated` |
| `scale` | `in silico`, `in vitro`, `microplate`, `flask`, `bench`, `pilot`, `industrial`, `human sensory`, `not stated` |
| `read_via` | `text-layer`, `layout-tool`, `ocr`, `visual` |

**About examples in this manual:** names such as `vaswani-2017-attention`, BERT or "multi-head attention"
outside §0 come from the wiki this manual was first written for. They show format only. They are not
content to reuse, and they need no editing for a new wiki.

---

## 1. Purpose

The wiki is a markdown knowledge base about `TOPIC`, built and maintained by an LLM agent from source
documents in `raw/`. The sources are the ground truth. The agent reads them and writes `wiki/` pages that
link together:
- the **sources** (one summary page per document),
- the **entities** the sources discuss (one page per entity), and
- the places where sources **agree, disagree, or leave questions open**.

Beneath the pages sits a **lossless extraction layer** (`EXTRACTION_DIR`): the full text, tables,
figures and equations of every source, so nothing in a source is lost even when a page summarizes it.

The wiki is used to:
- answer questions with citations back to specific sources and locations,
- browse entities and see how they relate across sources,
- compare quantitative results with their organisms, scales and conditions, and
- track agreements, contradictions and open questions.

---

## 2. Hard Rules

1. **`raw/` is read-only.** Never create, edit, rename, move or delete anything in `raw/`. Only read from
   it. Persistent extraction output goes to `EXTRACTION_DIR` (§4, §8.1.1); temporary output, test renders
   and helper scripts go to the scratchpad (§3). Nothing ever goes into `raw/`. If a file in `raw/`
   changes or disappears (lint's `raw` check), stop and tell the user (§8.2).
2. **The agent writes only to `wiki/` (including `EXTRACTION_DIR`), to `tools/` (maintained utility
   scripts, §4), and, with user approval, to this `CLAUDE.md`, the `wiki-*` skills in `.claude/skills/`
   and `.claude/settings.json`.** One-off helper scripts and temporary files live in the scratchpad, not
   in the project. Init creates `.claude/settings.json` with the raw/ deny rules (§8.0). With version
   control on (§10), setup also creates `.gitignore` and `.gitattributes` in the project root and
   `tools/pre-commit`, and adds the git rules to `.claude/settings.json`.
3. **Never invent facts.** Every substantive claim must be traceable to a source in `raw/`. Do not fill
   gaps with guesses about numbers, dates, names or results. Never estimate a value from a chart unless the
   value is printed on it. General knowledge not stated in any source is either left out or explicitly
   labelled `(background, not from sources)`.
4. **Merge, don't overwrite.** When updating a page, keep existing sourced content and add the new
   information. Remove content only if it misstates its own cited source, and log the removal.
5. **Surface disagreement.** When sources conflict, record both claims with citations (§7.4). Never
   quietly pick one.
6. **Ask before irreversible or structural actions.** Get explicit user approval before:
   - deleting or renaming wiki pages or extraction folders (§8.6),
   - changing this file, a `wiki-*` skill, `tools/lint.py` or `.claude/settings.json` (§8.6),
   - editing past log entries (normally forbidden; see §6.4), and
   - with version control on, any git command that records, moves or publishes history: commit,
     merge, push, switch branches, revert and the like (§10).

   For deletions, list exactly what will be removed and wait for approval.
7. **Label your own contributions.** Anything that is your inference rather than a statement in a source
   must carry one of the labels in §7.5.
8. **Numbers keep their context.** Every number is recorded with its unit, organism or strain, `scale`
   and conditions (temperature, pH, substrate, time), or with `not stated` for each item the source omits.
   Never compare numbers across sources without noting differences in conditions or scale (§7.7).

---

## 3. Environment and the scratchpad

- **Scratchpad:** a working directory **outside both `raw/` and `wiki/`**. Use the session's temporary
  or scratch directory if the environment provides one. Otherwise ask the user where to put it (never
  inside `wiki/`). It holds intermediate tool output, test renders, helper scripts and lint test copies.
  It is disposable: nothing in the wiki may depend on it. Anything the wiki relies on is copied into
  `EXTRACTION_DIR`.
- **Required capabilities:** reading files, writing files, running shell commands, and viewing images
  (needed to read figures and image-only pages).
- **Installing tools:** light tools (PyMuPDF, pdfplumber) may go into the scratchpad, e.g. `pip install
  --target <scratchpad>/pylib pymupdf`, run with `PYTHONPATH=<scratchpad>/pylib`. Heavy layout tools
  (Docling, Marker, MinerU, OCR engines) go into the persistent environment `TOOLS_ENV`, created once with
  the user's approval, so they are not reinstalled every session. Never install system-wide without
  asking the user. The tools for reading sources are listed in `wiki-ingest`.
- **Practical notes:**
  - **Keep long payloads out of the command string.** A large command can lose its heredoc opener in
    transit; the shell then reads the body as code and fails on the first apostrophe, whatever the
    content, so quote-free text is no safer. Write scripts, page content and commit messages to a
    scratchpad file and name it in the command (`python script.py`, `git commit -F msg.txt`). Short
    heredocs are fine, but don't mix shells: a PowerShell here-string (`@'…'@`) sent to Bash becomes
    part of the argument.
  - Read large text files in chunks.
  - Use UTF-8 for all reads and writes.
- **Dates:** get the current date from the system (`date`) before writing it anywhere. Never assume it.
- **Hashing:** SHA-256 (e.g. `sha256sum`) for the `raw/` integrity baseline (§8.0, §8.2).

---

## 4. Directory Structure

```
CLAUDE.md                  # this manual: always loaded
.claude/skills/            # the rest of the manual: one wiki-* skill per job (§8)
  wiki-page-format/SKILL.md, wiki-init/, wiki-ingest/, wiki-query/, wiki-lint/,
  wiki-maintenance/, wiki-version-control/
.claude/settings.json      # permission rules: raw/ deny rules from init; git rules with version control
.gitignore, .gitattributes # only with version control (§10.3)
raw/                       # immutable source documents (read-only), added by the user
tools/
  lint.py                  # permanent lint script (§8.4); read-only checker, Python standard library only
  extraction_check.py      # extraction text-fidelity checker (§8.1.4); read-only, needs PyMuPDF for the hyphen check
  extract.py               # draft extraction builder (§8.1.3); reads raw/, writes only to the scratchpad; TOOLS_ENV
  pre-commit               # only with version control: git hook (§10.3)
  post-checkout, post-commit, post-merge, pre-push   # only with Git LFS: its own hooks (§10.2)
wiki/
  index.md                 # catalog of every wiki page: link + one-line summary
  log.md                   # append-only chronological record of every operation
  contradictions.md        # register of contradictions, tensions and open questions
  sources/                 # one summary page per document in raw/
    <source-slug>.md
  entities/                # one page per entity (flat; the kind of entity is in `category`)
    <entity-name>.md
  extracted/               # EXTRACTION_DIR: lossless extraction layer, one folder per source (§8.1.1)
    <source-slug>/
      fulltext.md          # full text in reading order, with page markers and provenance tags
      equations.md         # every equation in LaTeX
      audit.md             # completeness audit (counts in frontmatter, read by lint)
      gaps.md              # discrepancies not resolved, or "none"
      tables/              # table-<n>.csv + table-<n>.md (caption, footnotes, provenance)
      figures/             # fig-<n>.png (or fig-<n><panel>.png) + fig-<n>.md (description)
```

- `wiki/entities/` and `wiki/sources/` are flat. Never create subfolders.
- `wiki/extracted/` has exactly one folder per source slug, and each holds only the files and the two
  subfolders shown above. Files in it are **not wiki pages**: they carry no page frontmatter (except
  `audit.md`), are not listed in the index and are not linked as pages. Pages reach them only through
  path embeds and path links (§7.2).
- `raw/` is flat too: one file per document, no subfolders. The baseline and lint only cover files at the
  top of `raw/`. Files that the operating system or sync tools create by themselves (`desktop.ini`,
  `Thumbs.db`, hidden files, Office `~$` lock files) are ignored, and they are never sources.
- `index.md`, `log.md` and `contradictions.md` are **meta** pages (`type: meta`).
- **Every page filename in `wiki/` must be unique across `sources/`, `entities/` and the meta pages**,
  because links use the bare filename (§7.2). Files in `extracted/` repeat names per source (every
  folder has a `fulltext.md`), which is why they are only reached by full path.
- **Viewer setup:** open `wiki/` itself as **one** vault in Obsidian or a similar viewer.
  - Never open `wiki/sources/` or `wiki/entities/` as separate vaults. Links across folders then look
    missing, and clicking them creates empty duplicate notes (lint's structure, duplicate-filename and
    empty-page checks catch this).
  - Don't open the project folder as the vault either. The viewer would then put such notes in the
    project root, where lint doesn't look.
- `tools/` holds maintained scripts that the user can also run. They must never write to `raw/`. None of
  them needs edits in a new project. `lint.py` and `extraction_check.py` are read-only checkers;
  `extract.py` builds a draft extraction folder and writes only to the directory given with `--out`, which
  it refuses to place inside `raw/` or `wiki/`.
  - `tools/lint.py` reads its settings from the §0 tables and the raw baseline from `wiki/log.md`. If it
    is missing, copy it from the project this manual came from; only if that's impossible, rewrite it
    from the check list in §8.4 (`wiki-lint`).
  - `tools/extraction_check.py` checks an extraction against its PDF and against the pages that cite it —
    line-break hyphens, paragraphs broken by the layout, glyph artefacts and quote fidelity (§8.1.4,
    `wiki-ingest`), and that no unfinished draft marker is left. It reads PDFs through PyMuPDF
    (`TOOLS_ENV`); without it the hyphen check is skipped and the others still run.
  - `tools/extract.py` builds the first draft of an extraction folder the same way for every PDF
    (§8.1.3). Everything it cannot do mechanically is marked `TODO(extract)`, and the checker refuses the
    folder until every marker is resolved.

---

## 8. Workflows (skills)

Load the matching skill before starting a job. Before writing or editing any page in `wiki/`, also load
`wiki-page-format`.

| Job | Skill |
|---|---|
| First run: set up a new wiki | `wiki-init` |
| Add a source from `raw/` (extraction, then pages) | `wiki-ingest` (always, before reading the source) |
| Answer a question | `wiki-query` |
| Check the wiki | `wiki-lint` (also after every ingest or structural change, including the §8.7 review of the pages a batch touched) |
| `raw/` changes, schema changes, deleting or merging pages | `wiki-maintenance` |
| Any git command | `wiki-version-control` (only when `VERSION_CONTROL` is `git-github`) |

**Where each section lives** (section numbers are shared across all files):

| Sections | File |
|---|---|
| §0–§4, §8 (this section), §10 summary | `CLAUDE.md` |
| §5 Entities, §6 Page templates, §7 Conventions | `wiki-page-format` |
| §8.0 Init | `wiki-init` |
| §8.1 Ingest (§8.1.1 extraction layer, §8.1.2 image protocol, §8.1.3 tools, §8.1.4 text fidelity), §9 Definition of done | `wiki-ingest` |
| §8.2 raw/ changes, §8.5 index and register upkeep, §8.6 schema changes and page removal | `wiki-maintenance` |
| §8.3 Query | `wiki-query` |
| §8.4 Lint, §8.7 reviewing the pages a batch touched | `wiki-lint` |
| §10.1–§10.7 Version control | `wiki-version-control` |

If a skill is missing, say so and ask the user. Don't improvise its procedure.

---

## 10. Version control (only when `VERSION_CONTROL` is `git-github`)

Skip this section if `VERSION_CONTROL` is `off`.

Everything about version control is in the **`wiki-version-control`** skill (§10.1–§10.7): the
one-time setup, the files to create (including the git hook `tools/pre-commit`), the ingest branch
workflow, commit conventions, the private GitHub repository and the hook tests. **Load that skill
before setting up git, and at the start of any session in which you will run a git command.** If it is
missing, don't improvise a git setup: tell the user.

Rules that always apply when version control is on (a summary; the full list is in §10.1 there):
- **Approval for every history action:** commit, merge, push, switch/checkout, revert, stash, restore,
  remote, tag and branch deletion each need the user's explicit approval. One approval covers one
  command. The single exception is the **batch approval** of §10.4: at the start of an ingest batch,
  one approval covers creating that batch's branch and every `extract:` and `ingest:` commit on it.
  It never covers a merge or a push, and it lapses when the batch ends.
- **Never rewrite or destroy history, and never bypass the hook** (no `--no-verify`, `reset --hard`,
  `--amend`, `rebase`, force push or `clean`). Undo with `git revert`.
- **raw/ alarm:** if git, the hook or lint shows any change to an existing file in `raw/`, stop and tell
  the user.
- **The GitHub repository is private.**
- **The extraction layer is tracked**, and extraction and page changes are committed separately
  (`extract:` then `ingest:`).
- **Checkpoint first:** before risky work (bulk cleanup, merging or deleting pages, schema changes),
  make sure everything is committed, or propose a checkpoint commit.
