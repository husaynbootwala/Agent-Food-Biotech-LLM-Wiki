---
name: wiki-page-format
description: "Page formats and writing conventions for the LLM wiki (§5–§7): what counts as an entity, the people policy, variants, category fields and classification, frontmatter, source/entity/meta page templates, log entry formats, the contradictions register format, file naming, links and embeds, citations, callouts, labels, dates and quantitative data. Load before creating or editing any page in wiki/ (ingest, saving a query answer, lint fixes, merges, init)."
---

# Wiki page formats and conventions

How every wiki page is written. Load this before creating or editing any page in `wiki/`.

Section numbers (§) are shared by `CLAUDE.md` and all `wiki-*` skills. The table "Where each section
lives" in CLAUDE.md §8 says which file holds a section. The hard rules in CLAUDE.md §2 always apply.

---

## 5. Entities

### 5.1 What counts as an entity
An entity is a named, reusable thing that a reader might look up on its own: an idea, object, method,
place, organization and so on, as fits `TOPIC`. Every entity page has exactly one `category`, taken from
`ENTITY_CATEGORIES` (§0). What each category means is set in the §0 category table; when unsure where
something belongs, follow that table. If no category fits, don't invent one. Propose adding a category
to the user (§8.6).

### 5.2 Own page vs. mention
Give something its **own entity page** if at least one of these holds:
- (a) it is a **core contribution** of a source (the source introduces, defines or centrally studies it),
- (b) it is **discussed substantively in ≥ 2 sources** (more than a passing citation), or
- (c) it is a **frequent link target** (≥ 3 other wiki pages would naturally link to it).

**Always a page:** an `enzyme`, `organism-strain` or `computational-model` that is central to a source (it is
engineered, produced, trained, benchmarked or analysed there, not only cited) gets its own page under (a),
even if it appears in only one source. In a review, "central" means the review discusses it
substantively (its design, results or properties), not just in a list of examples.

Otherwise **mention it inline** as plain text on the relevant page, with no wikilink. Each source page
lists such items under "Mentioned without a page". If a mentioned item later meets the threshold,
**promote** it: create the page and turn existing mentions into links.

### 5.3 People
With `PEOPLE_POLICY = no-person-pages`:
- **No entity pages for people.**
- Authors and creators appear **as plain text only** on source pages: in the `authors` frontmatter field,
  and optionally in the body (e.g. a contribution statement).
- Never wikilink a person.
- Entity pages credit work through its **source page** (e.g. "introduced in `[[source-slug]]`"), not
  through a person. Do not use person relations such as `authored-by`.
- **Eponyms are not people:** methods, models, organisms, theorems or metrics named after a person (e.g.
  "Michaelis–Menten kinetics", "Kalman filter") are ordinary entities.

With `PEOPLE_POLICY = person-pages`, add `person` to the allowed categories. Create a person page only if
the person meets §5.2 by their own work in the sources.

### 5.4 Granularity, variants and duplicates
- Prefer one page per concept, with variants as sections or table rows. Split a variant out only if it
  meets §5.2 on its own.
- **Enzyme mutants** are rows in the parent enzyme's `## Variants` table (§6.3): variant name as the
  source writes it, mutations, parent, approach, measured change with conditions, citation. A mutant gets
  its own page only if it has its own name used by ≥ 2 sources, or is itself the product of a source
  (e.g. a commercial enzyme), and then its page links to the parent with `engineered-from`.
- **Strain derivatives** (in `organism-strain`; knockouts, integrations, evolved lineages) are rows in the parent strain's
  `## Variants` table: designation as the source writes it, genotype changes, parent, approach, products
  and titres with conditions, citation. Same promotion rule as for mutants.
- **Enzyme granularity:** one page per enzyme class or common enzyme name (e.g. `beta-galactosidase`);
  organism-specific enzymes are sections, unless one meets §5.2 on its own (then append the organism:
  `beta-galactosidase-aspergillus-oryzae`).
- **Species vs. strain:** one page per species (production organisms, pathogens and spoilage organisms alike); a named strain gets its own page only if it meets §5.2 on
  its own, and its page links to the species with `is-a`.
- Before creating a page, search existing titles **and aliases** for the same thing under another name
  (including old or synonymous species names, e.g. *Pichia pastoris* / *Komagataella phaffii*). An alias
  must belong to only one page.

### 5.5 Category fields and classification
Some categories carry required fields, set in the §0 **Category fields** table, with values from the §0
**Controlled vocabularies** table (the only place values are defined; lint validates both).
- **Frontmatter fields** hold the classification: `model_class`, `validation`,
  `code_or_weights_available`, `engineering_approach`, `approach`. Use an inline list when more than one
  value applies, e.g. `engineering_approach: [Rational design, ML-guided engineering]`. The value covers
  all sources on the page; per-source detail goes in the Profile.
- **Profile rows** hold the descriptive fields (architecture, task, inputs, mutations, library size and
  so on) in the page's `## Profile` table. Every required row is present; write `not stated` or
  `n/a (<reason>)` rather than leaving a row out. Each value carries a citation.
- **The Profile is a summary across all the page's sources, not a list of them.** Each row states the
  combined picture in a sentence or two and cites the sources that determine it by `[[slug]]`. Where
  sources agree, one statement cites them together; where they differ, say how in a clause. Long
  enumerations (every product, every mutation, every titer) go to the Variants and Quantitative Data
  tables or to Key Details, and the row points there ("milk proteins and food enzymes; titres in
  Quantitative Data"). Aim for rows of roughly 300 characters or less.
- **`Sources reviewed` row (pages with two or more sources):** the last Profile row lists every source
  whose content was weighed when the Profile and the classification were last re-derived, e.g.
  `| Sources reviewed | [[wu-2026-food-enzymes]], [[guo-2026-milk-proteins]] |`. A source that adds
  nothing to the Profile still goes here, so the row shows the Profile is current.
  **Adding a slug to this row is not a substitute for re-deriving the rows, and lint no longer accepts
  it as one:** `profile-sources` counts a source as covered only when a *descriptive* row cites it.
  Writing the slug here while leaving the rows as they were is the single most common way a Profile goes
  stale — it happened on 28 pages before 2026-10-26, and the check passed on every one of them because
  it used to count this row. If a source genuinely adds nothing to any descriptive row, say so in the
  row it would most plausibly have touched (e.g. `| Code or weights | not stated in any of the three
  sources; [[slug]] describes no implementation |`), so the reasoning is visible rather than absent.
- **Source wording:** if the source uses its own term (e.g. "AI-assisted semi-rational design"), quote it
  in the `Source wording` row.
- **Classification rationale:** when the class is not obvious (e.g. a transformer used as a feature
  extractor for a gradient-boosted model; a protein language model used for zero-shot scoring), say why
  the chosen values apply, labelled `(ingest inference)`. Otherwise write `unambiguous`.
- **Combined approaches:** list every applicable value and describe how they were combined in the
  `Approach combination` row (order, which step used which approach), e.g. "ML model ranked 5,000
  in-silico variants; top 40 tested by site-directed mutagenesis; best 3 combined (§3.2, p. 6)".
- **Other categories** may carry an `approach` field when a source describes how something was optimized
  or designed (e.g. a food-product formulation optimized by DoE/RSM); use the `approach` vocabulary.

---

## 6. Page Templates

### 6.1 Frontmatter required on every page
```yaml
title:     # human-readable title (quoted string)
type:      # source | entity | meta
aliases:   # list of alternative names/abbreviations; [] if none
sources:   # list of source-page slugs whose content this page draws on; [] for index/log
created:   # YYYY-MM-DD: date the page was created (never changed)
updated:   # YYYY-MM-DD: date of the last content change
```
Entity pages also require `category:` and the category's required fields (§5.5, §0 Category fields).

**Frontmatter format:**
- Keep each value on one line.
- Write lists inline, e.g. `sources: [slug-a, slug-b]` and `aliases: ["Name one", "Name two"]`. Lint
  also accepts block lists (`- item` lines), but the inline form is the standard.
- Field names use letters and underscores only (lint does not read hyphenated keys).
- Avoid ` #` inside values; YAML and lint treat it as the start of a comment.

### 6.2 Source page (`wiki/sources/<source-slug>.md`)
Extra frontmatter:
- **Always:**
  - `source_type` (one of `SOURCE_TYPES`)
  - `raw_file` (the exact filename in `raw/`)
  - `authors` (plain-text list; `[]` if unknown)
  - `year` (as stated in the source; omit if not stated)
- **When available:** `venue`/`publisher`, `doi`, `arxiv`, `url`, `version`, `article_type` (as the
  source labels itself, e.g. "Research paper", "Review").
- **Never guess a missing field.** Omit it, or note "not stated".

```markdown
---
title: "<exact title of the source>"
type: source
source_type: <one of SOURCE_TYPES>
aliases: ["<short name>", "<Surname et al. YEAR>"]
sources: [<this-slug>]                 # a source page lists itself
raw_file: "<exact filename in raw/>"
authors: [First Author, Second Author]   # plain text, never wikilinks
year: <YYYY>
venue: "<as stated in the source>"
created: YYYY-MM-DD
updated: YYYY-MM-DD
---

# <Title>

**One-line summary:** <what it is and its main result/claim, linking the key entities>

**Extraction:** [[extracted/<slug>/fulltext.md|full text]] · [[extracted/<slug>/audit.md|audit]] ·
[[extracted/<slug>/gaps.md|gaps]]

## Overview
2–4 sentences on the problem, approach and main result/claim, with citations. Note what was and wasn't
read (e.g. supplementary material not in raw/).

## Key Contributions
- One bullet per contribution, each cited.

## Experimental System
- **Organisms and strains:** [[organism-a]] (role: production host, starter, pathogen, …), ... — or `n/a (<reason, e.g. review>)`
- **Enzymes and proteins:** [[enzyme-a]] (role), ...
- **Computational models:** [[model-a]] (role), ...
- **Substrates and products:** ...
For a review, list what the review covers substantively and say it reports others' results.

## Conditions & Scale
The scales (`scale` vocabulary) and conditions (temperature, pH, substrate, time, medium, other) under
which the results were obtained, per experiment, each cited. `not stated` where the source omits them.

## Methods            (rename to fit the source, e.g. "Scope & Structure" for a review)
How it works, at the level needed to understand the entities. Link entities.

## Results            (or "Main Claims")
Main qualitative results with citations; numbers go in the table below.

## Quantitative Results
(the quantitative-data table, §7.7; one row per reported number; numbers copied exactly)

## Figures & Tables
One line per figure, table and equation group in the source:
- **Fig. 1** (p. 3): <what it shows>. Read via: <read_via values>. → [[extracted/<slug>/figures/fig-1.md|description]]
- **Table 2** (p. 7): <what it holds>. Read via: <read_via>. → [[extracted/<slug>/tables/table-2.md|table]]
Embed a figure where it helps: `![[extracted/<slug>/figures/fig-1.png]]`.

## Limitations & Open Questions
What the source says about its own limits, plus caveats found during ingest (labelled per §7.5).
Every within-source inconsistency goes here, labelled `(ingest observation)`, and in the extraction's
`gaps.md`; it also goes in the register only if it changes or leaves undecidable what the wiki states
(§7.4).

## Entities
- [[entity-a]]: <category>, <role in this source, e.g. "engineered here">
- ...
Mentioned without a page: <comma-separated plain-text list>

## Relation to Other Sources
How this source builds on, agrees with, or conflicts with other ingested sources, with links to their
source pages and to [[contradictions#<anchor>]] entries. When comparing numbers, state the differences
in conditions and scale (§7.7).
- **Register entries involving this source:** [[contradictions#a]], [[contradictions#b]]   (auto-maintained, §8.1 step 8)
```

### 6.3 Entity page (`wiki/entities/<entity-name>.md`)
```markdown
---
title: "<Canonical Name>"
type: entity
category: <one of ENTITY_CATEGORIES>
aliases: ["<synonym>", "<abbreviation>"]
sources: [<every source slug cited on this page>]
<category fields from §0, e.g. engineering_approach: [Directed evolution]>
created: YYYY-MM-DD
updated: YYYY-MM-DD
---

# <Canonical Name>

**Definition:** One or two sentences, quoted or paraphrased from a source, cited.

## Profile                               (required for categories with Profile rows in §0)
| Field | Value |
|---|---|
| <each required Profile row, in §0 order> | <value with citation, or `not stated` / `n/a (<reason>)`> |

## Key Details
Facts organized by source or subtopic, e.g. "### In <source> ([[slug]])". Every top-level bullet (or its
sub-bullets) carries a citation. When sources describe the entity differently, attribute each
description to its source and add a callout (§7.4).
**Hub pages** (more than 5 sources, typically hosts, general methods and broad concepts): organize Key
Details by theme instead of by source (e.g. "### As a production host", "### Genome editing tools",
"### Reported titres"), with every bullet citing its source by `[[slug]]`. When a page passes 5 sources,
regroup its per-source subsections into themes in the same edit; keep every sourced fact (merge, don't
overwrite) and record the restructuring in the log.

## Variants                              (enzymes and strains with mutants or derivatives, §5.4)
| Variant | Mutations or genotype | Parent | Approach | Measured change | Conditions & scale | Source |
|---|---|---|---|---|---|---|

## Quantitative Data                     (whenever any source gives numbers for this entity)
(the quantitative-data table, §7.7)

## Agreements & Contradictions          (only if the page is named in a register entry)
Register entries that involve this page:
- [[contradictions#<anchor>]]: <type>; status <status>

## Relationships
- **<relation>** [[other-entity]] (optional short note)

## Sources
- [[source-slug]] (`<raw filename>`): <locators used on this page>
```
The `sources` frontmatter list must equal the set of source slugs in the "Sources" section, and must
include every source slug cited anywhere in the body.

**Relations.** Use short typed relations, written from this page's point of view:
- **Food biotech:** `catalyzes` (enzyme → reaction or compound), `expressed-in` (enzyme/protein →
  strain), `substrate-of` (compound or ingredient → enzyme, strain or process), `produces` (strain,
  enzyme or process → compound or product), `engineered-from` (variant or strain → parent),
  `improves` (method or variant → property or metric), `inhibits`, `used-in-process` (enzyme, strain,
  equipment → process), `validated-by` (model or claim → analytical method or experiment),
  `measured-by` (property → metric or analytical method), `regulated-by` (product or ingredient →
  regulatory-safety).
- **General:** `is-a`, `part-of`, `uses`, `used-by`, `introduced-in`, `extends`, `contrasts-with`,
  `successor-of`, `predecessor-of`, `produced-by` (organizations), `trained-on` (computational models →
  data).
Never person relations under `no-person-pages`.

### 6.4 Meta pages

**`wiki/index.md`**
```markdown
---
title: "Wiki Index"
type: meta
aliases: ["catalog"]
sources: []
created: YYYY-MM-DD
updated: YYYY-MM-DD
---

# Wiki Index

A catalog of every page in the wiki. The schema is in `CLAUDE.md` and `.claude/skills/wiki-*`.
Extraction folders (`extracted/`) are not pages and are not listed; each source page links its own.

## Meta
- [[log]]: Append-only record of operations.
- [[contradictions]]: Register of contradictions, tensions and open questions between sources.

## Sources
- [[source-slug]]: *<Title>* (<year>). <one-line summary>     (chronological by source date)

## Entities

### <Category heading, e.g. Enzymes>
- [[entity-name]]: <one-line summary>                  (alphabetical within each category)
```
Every page except `index.md` itself must appear exactly once. Category headings follow
`ENTITY_CATEGORIES`. Omit empty categories.

**`wiki/log.md`**: append-only. Newest entries go at the bottom. The header is the frontmatter (as above,
`title: "Operations Log"`), then `# Operations Log`. Entry formats:
```markdown
## [YYYY-MM-DD] init | Wiki initialized
- schema: CLAUDE.md approved by user (§0 values summarized)
- raw/ baseline (SHA-256, bytes):
  - `<file>`: <sha256>, <bytes>

## [YYYY-MM-DD] extract | <Source title>
- source: <slug> (`raw filename`)             (plain text: the source page may not exist yet)
- raw/ baseline addition: `<file>`: <sha256>, <bytes>        (new files outside a batch; in a batch the baselines are in the batch's opening `update` entry, §10.4 step 1)
- tools: <tool and version for each element type; fallbacks used and why>
- coverage: pages N/N; figures X/Y; tables X/Y; equations X/Y; references N; headings N/N
- image coverage: true page count N; pages rendered: <list + dpi + why>; unreadable: <list or "none">
- gaps: <count, see extracted/<slug>/gaps.md>

## [YYYY-MM-DD] ingest | <Source title>
- source: [[slug]] (`raw filename`)
- created: [[a]], [[b]], ...
- updated: [[c]], [[d]], ...
- contradictions/tensions added: <anchors, or "none">
- image coverage: <as in the extract entry, or "see extract entry of YYYY-MM-DD">
      (sources without pages: "not paginated (<type>); N embedded images inspected (<which>); unreadable: <list or none>",
       or "not applicable (<type>, no images)". Every ingest has this line; lint warns when it is missing.)
- notes: <what was skimmed or not read, and why; delegation details; judgment calls>

## [YYYY-MM-DD] update | <what changed>
- what changed and why; pages created/updated/removed; schema changes; corrections to earlier entries

## [YYYY-MM-DD] lint | <scope>
- found and fixed: ...; remaining (not fixed, with reason): ...; raw/ integrity result

## [YYYY-MM-DD] query | <question>
- pages consulted; page created/updated to save the answer (if any)
```
**Corrections:** never edit or delete a past entry. If an earlier entry was wrong, append an `update` entry
that states the correction. The only exception is when the user explicitly approves a specific edit to
past entries (e.g. unlinking deleted pages); log that approval in the new entry.

**`wiki/contradictions.md`**: frontmatter (`title: "Contradictions, Tensions & Open Questions"`,
`type: meta`, `sources:` all sources involved), then `# Contradictions, Tensions & Open Questions` and a
short header explaining the types, then one entry per item. Write the header as plain text or bullets,
**without `##` headings**: level-2 headings are reserved for entries, because each one is an anchor and
lint reads it as an entry. Entry format:
```markdown
## <anchor-in-lowercase-kebab-case>
- **Type:** contradiction | tension | open question   (+ "(within one source)" and/or "(minor)" / "(uncertain)" if so)
- **Sources:** [[source-a]], [[source-b]]
- **Claim A:** <claim with citation>
- **Claim B:** <claim with citation>         (add Claim C… as needed; for an open question use "Question:" and "Positions:")
- **Conditions:** <for numeric claims: organism, scale and conditions behind each claim (§7.7)>
- **Notes:** <context, reconciliation attempts, ingest labels per §7.5>
- **Update ([[source-c]]):** <evidence from later sources, appended over time>
- **Status:** open | resolved | superseded (+ short reason)
- **Pages affected:** [[page-1]], [[page-2]]
```
The heading text is the anchor used in links: `[[contradictions#<anchor>]]`. Anchors must be unique,
lowercase-kebab-case and stable. Never rename one once it has been linked.

---

## 7. Conventions

### 7.1 File naming
- All wiki filenames are `lowercase-kebab-case.md`, ASCII only, no spaces.
- **Source slug:** `SOURCE_SLUG_PATTERN` (§0), e.g. `vaswani-2017-attention`.
  - Surname: the first listed author's surname, transliterated to ASCII.
  - Short title: 1–3 distinctive words.
  - **Fallbacks:** no author → use the organization or publisher (e.g. `who-2021-...`). No year → `nd`.
  - If two sources would get the same slug, append `-b`, `-c`.
  - The raw filename may be uninformative (e.g. a DOI string). The slug is always built from the
    source's actual metadata.
- **Entity names:** the canonical common name (`precision-fermentation`, `transglutaminase`).
  Abbreviations go in `aliases`, unless the abbreviation *is* the common name (`hplc`, `crispr-cas9`).
  The `title` keeps the proper typography (Greek letters, italics-free species names, primes, subscripts
  written out).
- **Greek letters and symbols** are spelled out in lowercase: α → `alpha`, β → `beta`, γ → `gamma`,
  κ → `kappa`, μ → `mu`; primes become nothing or a word (2′-fucosyllactose → `2-fucosyllactose`); `±`,
  `/`, `(`, `)` and `.` become hyphens, and repeated hyphens collapse. Example: β-galactosidase →
  `beta-galactosidase`.
- **EC numbers** are never the slug. Record them in the Profile row `EC number` and as an alias
  `"EC 3.2.1.23"` only when the page covers exactly that EC class (an alias must be unique).
- **Species:** full binomial, `genus-species` (`saccharomyces-cerevisiae`); the abbreviated form
  ("S. cerevisiae") and former names are aliases. Use the current name if the source gives both, and the
  name the source uses otherwise (the other name becomes an alias when a source supports it).
- **Strain designations:** `genus-species-<designation>`, designation lowercased with punctuation turned
  into hyphens: *Escherichia coli* BL21(DE3) → `escherichia-coli-bl21-de3`; *Fusarium venenatum* A3/5 →
  `fusarium-venenatum-a3-5`. The designation exactly as printed is an alias.
- **Genes and proteins:** one page per gene–protein pair, named after the protein's common name
  (`leghemoglobin`); the gene symbol is an alias. Genetic parts use their common name
  (`aox1-promoter`).
- **Trade vs. generic names:** enzymes, strains, compounds and ingredients use the generic name; trade
  names are aliases, without ™ or ®. A `food-product` page that is about one commercial product uses that
  product's name; a product type uses the generic name (`mycoprotein`).
- **Mutations** never appear in slugs; write them in standard notation in tables (`A123V`, combined
  `A123V/T45S`, deletions `ΔpdcA` as printed).
- Source slugs and entity names must never collide.

### 7.2 Links and embeds
- Link with `[[page-name]]` (filename without `.md`, no folder). Use `[[page-name|display text]]` when
  grammar needs it.
- **Inside markdown tables**, use only plain `[[page-name]]` and path links without display text. The
  `|` in an alias link breaks table cells, and escaping it (`\|`) is not portable.
- Link the first mention of an entity in each section. Don't link every occurrence.
- Every entity page links to at least one source page, and every source page links to all its entities.
- Text inside backtick code spans is not a link. Lint ignores it.
- People are never linked (§5.3).
- **Embeds and path links only into the extraction layer.** Pages may embed a figure
  (`![[extracted/<slug>/figures/fig-2.png]]`) or link an extraction file by its path from `wiki/`
  (`[[extracted/<slug>/tables/table-2.md|Table 2]]`). The path must exist; lint checks it. Nothing else
  may be embedded, and page links never carry folders (`[[entities/x]]` is wrong). An embedded figure
  still needs a text description with a citation; the image is not a substitute for it.

### 7.3 Citations
- **Inline format:** `([[source-slug]] <locator>)`, e.g. `([[vaswani-2017-attention]] §3.2.1, p. 4)`.
  Inside a page section that is already attributed to one source, the locator alone is fine, e.g.
  `(§3.2.1, p. 4)`.
- **Locators** depend on `LOCATOR_STYLE` and source type:
  - **PDF:** `p.` is the **1-based page index in the PDF file**, not the printed page number. Add the
    section (`§4.2`), table (`Table 2`), figure (`Fig. 1b`), equation (`Eq. 3`), appendix (`App. C`) or
    footnote (`fn. 3`) when available.
  - **Web pages and other unpaginated sources:** use heading text or a section anchor (e.g. `#methods`),
    or a paragraph number if the source numbers paragraphs.
  - **Audio and video transcripts:** timestamps `[hh:mm:ss]`.
- **Image-derived content:** if it was read from a rendered image rather than extractable text, add
  `; image`, e.g. `(Fig. 2d, p. 4; image)`. For OCR text, add `; ocr`.
- **Direct quotes:** use quotation marks and keep them verbatim (`…` marks an omission). Check every
  quote against the source text, or against a ≥ 300 dpi rendering for image text.
- **Each page's "Sources" section** repeats the raw filename for every source cited.

### 7.4 Contradictions, tensions and uncertainty
Callouts on the affected page:
```markdown
> [!contradiction] Short label
> [[source-a]] claims X (locator). [[source-b]] claims Y (locator).
> See [[contradictions#short-label]].

> [!tension] Short label
> Different framing, assumptions or conclusions that aren't strictly incompatible.

> [!uncertain] Short label
> The claim is ambiguous, weakly supported, or only inferred during ingest. Say why.
```
- **contradiction:** incompatible factual or empirical claims about the same thing **under comparable
  conditions**. This includes **within one source**, e.g. text vs table, or text vs figure.
- **tension:** different perspectives, emphases or conclusions that aren't strictly incompatible —
  including different numbers for the same quantity obtained under different conditions or scales.
- **open question:** something the sources explicitly leave unresolved.
- **What goes in the register** (§6.4), each with a callout on at least the most relevant page:
  - every contradiction or tension **between sources**;
  - every open question a source states;
  - a **within-source** contradiction or uncertainty only if it **changes, or leaves undecidable, what
    the wiki states**: a number, a unit, the organism or host a result belongs to, an attribution, a
    classification value, or a count the wiki reports (e.g. text and table give different titres; a
    cited study's host differs from the host the text names).
- **What stays out of the register:** minor within-source slips that change no wiki statement, such as
  a citation pointing at the wrong reference for an undisputed fact, typos, figure-label misspellings,
  inconsistent spellings of a name, or an outline that differs from the printed headings. Record each
  in the extraction's `gaps.md` and in the source page's Limitations & Open Questions, labelled
  `(ingest observation)`; a callout on an entity page is optional. If a later source makes the slip
  matter, promote it to a register entry then.
- Register entries made before this rule (2026-10-23) stay as they are.
- Never delete a claim that a later source refines or supersedes. Annotate it:
  `(superseded/qualified by [[newer-source]] <locator>)`.

### 7.5 Labels for the agent's own contributions
Use these exact labels in parentheses whenever text is not a direct statement of a source:
- `(background, not from sources)`: general knowledge. Use sparingly.
- `(ingest observation)`: something the agent noticed, e.g. an inconsistency between a table and the text.
- `(ingest inference)`: a conclusion the agent drew that no source states.
- `(synthesis of the citations above)` or `(synthesis; <locators>)`: a cross-source summary.

**Derived claims: counts, rankings and uniqueness.** A statement the agent *computed* over the corpus —
"17 of the 29 Table 2 rows", "the highest titer in the review", "the only row whose strategy is not
AI-driven", "an order of magnitude above", "fourth of five" — is the most error-prone kind of text in the
wiki, and nothing in the extraction layer can confirm it. Such a claim must carry **both** a §7.5 label
**and** the basis it was derived from, in the same sentence:

```markdown
It carries 17 of the 29 tabulated results, for 12 of the fourteen phenolic acids
(count of Table 2 rows naming the organism, including one co-culture; ingest observation).
```

- State what was counted, not just that something was counted: "rows naming the organism" is checkable,
  "17 of 29" alone is not. A number whose basis is unstated cannot be re-verified by the next session,
  and several such numbers in this wiki were wrong for exactly that reason.
- **A superlative needs the comparison set and the runner-up**, or it is not worth stating:
  "13,600 mg/L — the highest titer of any protein in the review (next is protease at 12,870 mg/L;
  count over Table 1, ingest observation)". A bare "the highest" hides whether anything was compared.
- Prefer not stating a ranking at all over stating one you have not checked against the whole set. The
  review of 2026-10-26 found false superlatives whose comparison set had never been enumerated.
- A superlative **inside a quotation** is the source's claim and needs no label; keep it in the quote.
- Lint's `derived` check flags a ranking, uniqueness claim or count with neither a label nor a basis.
  Where a count is over a named table, `counts` also verifies the denominator mechanically.

### 7.6 Dates
- Use the **current date at the time of the operation** (ISO `YYYY-MM-DD`), read from the system
  (`date`). Never assume or back-date it.
- `created` is set once. Bump `updated` on every content change, including automated ones.

### 7.7 Quantitative data
Every number in the wiki keeps its context. Record numbers in a quantitative-data table, on the source
page (`## Quantitative Results`) and on the entity pages they describe (`## Quantitative Data`):
```markdown
| Quantity | Value | Unit | Organism / strain | Scale | Conditions | Source |
|---|---|---|---|---|---|---|
| Titer of <product> | 12.3 | g/L | [[komagataella-phaffii]] X-33 | bench | 30 °C; pH 5.0; methanol fed-batch; 120 h | [[slug]] Table 2, p. 7 |
| kcat/Km (variant M3) | 4.1 × 10^5 | M^-1 s^-1 | n/a (purified enzyme) | in vitro | 50 °C; pH 6.5; substrate pNPG; not stated | [[slug]] Fig. 3b, p. 9; image |
```
- **Value:** exactly as printed, including ± and the number of digits. Ranges stay ranges. A value read
  from a chart is recorded only if the chart labels it; otherwise write the trend in words.
- **Unit:** always. Dimensionless quantities say so (`dimensionless`, `%`, `fold`, `-fold vs. wild type`).
- **Organism / strain, Scale, Conditions:** never blank; `not stated` for each item the source omits.
  `Scale` uses the §0 `scale` vocabulary. Conditions list temperature, pH, substrate, time, and anything
  else the source gives (medium, feeding, enzyme dose).
- **Source:** citation with locator, plus `; image` / `; ocr` when read that way.
- **Numbers in prose** (Key Details, Results) also carry units and point to their table row; lint warns
  about numbers without units.
- **Comparisons across sources** (in prose, syntheses or the register) state the differences in
  organism, scale and conditions next to the comparison, e.g. "12.3 g/L (bench, fed-batch) vs. 3.1 g/L
  (flask, batch); conditions differ, so not directly comparable". Numbers from different scales or
  conditions are never a contradiction by themselves (§7.4).
