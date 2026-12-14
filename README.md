# GenAI Food Biotech Wiki

A knowledge base on **food biotechnology**, built from research papers and kept up to date by an AI agent.

The wiki covers:
- precision fermentation,
- microbial and cultivated protein,
- enzymes in food processing,
- fermented foods,
- strain and metabolic engineering,
- synthetic biology for food,
- computational and AI-driven biodesign,
- novel-food safety and regulation.

---

## What this project is trying to accomplish

Papers in this field are spread across many journals and use different organisms, scales and
conditions. Reading them one at a time makes it hard to see:

- **what is known about a given thing** (an enzyme, a strain, a model, a process) across all the papers that mention it,
- **how results compare**: a titer in a shake flask is not the same as a titer in a pilot bioreactor,
- **where papers agree, disagree, or leave a question open**, and
- **where exactly a claim comes from**, down to the section and page.

This project solves that with an **LLM-maintained wiki**, following Andrej Karpathy's "LLM wiki" idea.
A person collects the papers, and the AI agent (Claude Code) does the reading and the bookkeeping:

1. It extracts **everything** from each paper: full text, tables, figures and equations. Nothing is lost,
   even when a summary leaves details out.
2. It writes a **summary page** for each paper.
3. It writes an **entity page** for each important thing the papers discuss, and merges new findings into
   it as more papers arrive.
4. It links everything together, records **contradictions and open questions**, and keeps a log of every change.

The result works like a small, self-curating encyclopedia of the literature. Every claim in it can be
traced back to a specific paper and page.

### Principles

- **The papers are the ground truth.** The agent never invents facts or reads values off charts that
  aren't printed on them. Any inference of its own is labelled as such.
- **Numbers keep their context.** Every value is stored with its unit, organism or strain, scale and
  conditions, or with `not stated` where the paper omits them.
- **Disagreement is surfaced.** When papers conflict, both claims are recorded with citations, and neither is silently picked.
- **Content is merged, not overwritten.** New papers add to existing pages and don't replace them.
- **Source files are never modified.** `raw/` is read-only for the agent.

---

## Repository layout

```
CLAUDE.md              Operating manual for the agent: the schema, rules and project settings (§0)
.claude/skills/        One skill per job: init, ingest, query, lint, maintenance, page format, version control
raw/                   Source papers (PDFs), added by a person. Read-only.
tools/
  lint.py              Checks the wiki against the rules (read-only, standard-library Python)
  extraction_check.py  Checks that extracted text faithfully matches the PDF
  extract.py           Builds a first-draft extraction of a PDF (into a scratch folder)
  pre-commit, ...      Git hooks that protect raw/ and run checks
wiki/
  index.md             Catalog of every page with a one-line summary
  log.md               Append-only record of every operation
  contradictions.md    Register of contradictions, tensions and open questions
  sources/             One summary page per paper
  entities/            One page per entity (enzyme, strain, model, process, ...)
  extracted/           Full, lossless extraction of each paper (text, tables, figures, equations)
```

### Entity pages

Each entity page belongs to one of 17 categories: `enzyme`, `organism-strain`, `gene-protein`,
`compound-metabolite`, `substrate-ingredient`, `food-product`, `process`, `pathway`, `equipment`,
`analytical-method`, `metric`, `regulatory-safety`, `organization`, `concept`, `engineering-method`,
`computational-model` and `dataset`.

Some categories carry structured fields with fixed allowed values, so they can be compared across
papers. For example:
- a `computational-model` records its model class (GenAI, deep learning, mechanistic, …), how it was
  validated, and whether code or weights are available;
- an `enzyme` or `organism-strain` records its engineering approach (directed evolution, rational
  design, CRISPR editing, …).

The full definitions are in [CLAUDE.md](CLAUDE.md) §0.

---

## How to use it

### Browsing

Open the **`wiki/` folder itself** as a vault in [Obsidian](https://obsidian.md). Start at
`index.md`, then follow the links. Pages are also readable as plain markdown.

> Open `wiki/` as the vault, not the project root and not `wiki/sources/` or `wiki/entities/` on
> their own. Otherwise cross-folder links break and Obsidian creates empty duplicate notes.

### Working with the agent

Open the project in Claude Code. The agent loads `CLAUDE.md` automatically and uses the matching
skill for each job:

| You want to… | Ask something like… |
|---|---|
| Add a paper | Put the PDF in `raw/`, then ask: "Ingest the new paper in raw/." |
| Ask a question | "Which papers report directed evolution of food enzymes, and what improvements did they measure?" |
| Check the wiki | "Lint the wiki." |
| Fix, merge or rename pages | Ask directly. The agent lists what will change and waits for your approval. |

The agent asks for approval before any deletion, rename, schema change or git action.

### Checking the wiki yourself

```bash
python tools/lint.py            # full report
python tools/lint.py --summary  # one line per check
```

`lint.py` needs only Python 3.8+ and the standard library. It never modifies anything.

---

## Adapting it to another topic

Everything specific to this project (topic, entity categories, required fields, allowed values,
citation style, tool paths) is in **§0 of [CLAUDE.md](CLAUDE.md)**. To start a wiki on another subject:
1. Copy `CLAUDE.md`, `.claude/skills/` and `tools/` into a new folder.
2. Rewrite §0.
3. Ask the agent to initialise the wiki.

---

## Status

As of 2026-12-09 the wiki contains 16 ingested papers and about 440 entity pages. Most of the papers
are from 2024–2026, with one from 2020. See [wiki/index.md](wiki/index.md) for the current catalog and
[wiki/log.md](wiki/log.md) for the full history.
