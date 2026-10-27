#!/usr/bin/env python3
"""
Wiki lint: checks an LLM wiki against the rules in CLAUDE.md and its wiki-* skills (section 8.4 "Lint"
is in the wiki-lint skill).

USAGE (run from anywhere; Python 3.8+, standard library only):
    python tools/lint.py                 # full report
    python tools/lint.py --summary       # one line per check, no details
    python tools/lint.py --only raw,broken-link   # run/print only some checks
    python tools/lint.py --strict        # exit code 1 on warnings too
    python tools/lint.py --root "C:/path/to/other/wiki-project"

The script is READ-ONLY: it never changes raw/, wiki/ or CLAUDE.md. It only reports.

Exit code: 0 = no errors (warnings allowed unless --strict), 1 = errors found, 2 = setup problem.

Settings come from the project itself, so the script works unchanged for a new wiki:
  - CLAUDE.md section 0 settings table: ENTITY_CATEGORIES, SOURCE_TYPES, PEOPLE_POLICY, EXTRACTION_DIR
    (backticked values)
  - CLAUDE.md section 0 "Category fields" table: required frontmatter fields and Profile rows per category
  - CLAUDE.md section 0 "Controlled vocabularies" table: allowed values per field (a field may be
    qualified by category, e.g. "`engineering_approach` (enzyme)")
  - wiki/log.md: the raw/ baseline (lines with a `filename`, a 64-hex SHA-256 and a byte count),
    from the init entry and any "raw/ baseline addition" lines.

CHECKS (severity in brackets; the wiki-lint skill, section 8.4, lists the same checks by name):
  structure         [error]  wiki/ layout: only meta pages + flat sources/ and entities/ + the extraction
                             folder; no stray files, no subfolders, no nested viewer vaults (e.g.
                             entities/.obsidian); wiki/.obsidian and wiki/.trash are tolerated. Inside
                             EXTRACTION_DIR: <slug>/ folders with only the listed files, tables/, figures/
  duplicate-filename[error]  the same page name in two folders (makes [[links]] ambiguous); extraction
                             files are not pages and are exempt
  empty-page        [error]  empty/near-empty notes (e.g. created by clicking a link in a viewer)
  raw               [error]  raw/ files match the baseline hashes and sizes; no unrecorded files;
                             no subfolders in raw/; system files (desktop.ini, Thumbs.db, hidden
                             files, Office "~$" lock files) are ignored
  frontmatter       [error]  required fields, allowed type/category/source_type, raw_file exists,
                             sources lists only existing source slugs, page is in the right folder
  fields            [error]  per-category required fields present with controlled-vocabulary values;
                             Profile table has every required row, none empty
  extracted         [error]  every source has a complete extraction folder whose audit counts balance
                             (or open gaps are listed); tables have CSVs, figures have images; read_via
                             values are in the vocabulary
  quant             [error]  quantitative-data tables have the required columns; Unit, Organism / strain,
                             Scale, Conditions, Source never blank; Scale in the vocabulary
  sources-mismatch  [error]  entity `sources:` equals its Sources section and covers body citations
  broken-link       [error]  [[x]] where x.md doesn't exist (links inside `code spans` ignored); path
                             links and embeds only into EXTRACTION_DIR, and only to existing files
  broken-anchor     [error]  [[x#anchor]] where page x has no such heading
  orphan            [error]  content page with no inbound link from another content page
  dup-alias         [error]  one alias/title on two pages, or an alias equal to another page's name
  index             [error]  index lists exactly the existing pages
  log               [error]  every source page has an ingest entry (and an extract entry when
                             EXTRACTION_DIR is set) in the log
  people            [error]  with PEOPLE_POLICY no-person-pages: no person pages, no links to them
  stale             [warning] pages named in a contradictions entry don't link to it; entries lacking Status
  image-coverage    [warning] a source has no ingest/update log entry with an "- image coverage" line
  uncited           [warning] "Key Details" bullet blocks with no locator and no ingest label (heuristic)
  units             [opt-in]  numbers in prose sections with no unit after them (heuristic; does not
                              run by default, see OPT_IN — use `--only units`)
  extracted-orphan  [warning] an extraction folder with no source page (yet)
  profile-sources   [warning] a multi-source entity page whose Profile never cites one of its sources
                             (the Profile and classification were not updated when that source merged)
  locators          [warning] a quotation followed by a "p. N" locator is not on that page of its
                             source's fulltext.md, judged by the page markers (heuristic)

EDITING: each check is one function named check_<name>. To add a check, write a function that
returns a list of message strings, then register it in CHECKS at the bottom. Never hardcode categories,
fields or vocabulary values here: they belong in the CLAUDE.md section 0 tables.
"""
import argparse
import hashlib
import pathlib
import re
import sys
from collections import defaultdict

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

LINK_RE = re.compile(r"\[\[([^\]|#]+)(?:#([^\]|]+))?(?:\|[^\]]*)?\]\]")
EMBED_RE = re.compile(r"!\[\[([^\]|#]+)")
REQUIRED = ["title", "type", "aliases", "sources", "created", "updated"]
TYPES = {"source", "entity", "meta"}
# a bullet block counts as cited if it contains a locator or one of the section 7.5 labels (wiki-page-format)
CITATION_RE = re.compile(r"p\.\s?\d|pp\.\s?\d|§|App\.|Table|Fig\.|fn\.|\[\d\d:\d\d|#[a-z]|"
                         r"background, not from sources|ingest observation|ingest inference|synthesis")

# extraction layer layout (CLAUDE.md section 4, wiki-ingest section 8.1.1)
EXTRACT_FILES = {"fulltext.md", "equations.md", "audit.md", "gaps.md"}
EXTRACT_DIRS = {"tables": {".csv", ".md"}, "figures": {".md", ".png", ".jpg", ".jpeg", ".webp"}}
AUDIT_KEYS = ["pages_total", "pages_processed", "figures_mentioned", "figures_extracted",
              "tables_mentioned", "tables_extracted", "equations_mentioned", "equations_extracted",
              "references_listed", "references_extracted", "headings_total", "headings_in_fulltext",
              "open_gaps"]
# quantitative-data table columns (wiki-page-format section 7.7), compared in lowercase
QUANT_COLS = ["quantity", "value", "unit", "organism / strain", "scale", "conditions", "source"]
QUANT_NONBLANK = ["unit", "organism / strain", "scale", "conditions", "source"]


# ---------------------------------------------------------------- loading
class Wiki:
    def __init__(self, root):
        self.root = pathlib.Path(root).resolve()
        self.wiki, self.raw = self.root / "wiki", self.root / "raw"
        claude = self.root / "CLAUDE.md"
        for p in (self.wiki, self.raw, claude):
            if not p.exists():
                sys.exit(f"setup error: {p} not found (use --root to point at the project folder)")
        self.config = parse_config(claude.read_text(encoding="utf-8-sig"))
        # the extraction layer (None if EXTRACTION_DIR is not set); its files are not pages
        ed = self.config["extraction_dir"]
        self.extract = (self.root / ed).resolve() if ed else None
        try:
            self.extract_rel = self.extract.relative_to(self.wiki).as_posix() if self.extract else None
        except ValueError:
            self.extract_rel = None  # extraction layer outside wiki/: no path links into it
        # every .md file, skipping hidden folders such as .obsidian and the extraction layer
        self.all_md = sorted(p for p in self.wiki.rglob("*.md")
                             if not any(part.startswith(".") for part in p.relative_to(self.wiki).parts)
                             and not self.in_extract(p))
        # one page per name; if a name is duplicated (check_duplicate_filename reports it), keep the
        # largest file so that the other checks look at the real page, not an empty stub
        self.by_stem = defaultdict(list)
        for p in self.all_md:
            self.by_stem[p.stem].append(p)
        self.pages = {stem: max(paths, key=lambda p: p.stat().st_size) for stem, paths in self.by_stem.items()}
        for meta in ("index", "log", "contradictions"):
            if not (self.wiki / f"{meta}.md").exists():
                sys.exit(f"setup error: wiki/{meta}.md is missing")
            self.pages[meta] = self.wiki / f"{meta}.md"   # the real top-level meta page always wins
        # "utf-8-sig" also accepts files that start with a byte-order mark (Windows PowerShell 5.1 writes one)
        self.text = {k: p.read_text(encoding="utf-8-sig") for k, p in self.pages.items()}
        self.fm = {k: frontmatter(t) for k, t in self.text.items()}
        # a source = a page (after duplicate resolution) that lives in wiki/sources/
        self.sources = {k for k, p in self.pages.items() if p.parent.name == "sources"}
        self.heads = {k: {re.sub(r"\s+", "-", h.strip().lower()) for h in re.findall(r"^#+\s+(.*)$", t, re.M)}
                      for k, t in self.text.items()}

    def in_extract(self, p):
        if not self.extract:
            return False
        try:
            p.resolve().relative_to(self.extract)
            return True
        except ValueError:
            return False


def section0(claude_text):
    m = re.search(r"^## 0\..*?(?=^## 1\.|\Z)", claude_text, re.M | re.S)
    return m.group(0) if m else claude_text


def table_after(text, marker):
    """Rows (lists of cell strings) of the first markdown table after a line starting with marker."""
    m = re.search(rf"^{re.escape(marker)}.*$", text, re.M)
    if not m:
        return []
    rows, started = [], False
    for line in text[m.end():].splitlines()[1:]:
        if line.startswith("|"):
            started = True
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                rows.append(cells)
        elif started:
            break
    return rows[1:]  # drop the header row


def ticks(cell):
    return re.findall(r"`([^`]+)`", cell)


def parse_config(claude_text):
    """Read the CLAUDE.md section-0 tables: settings, category fields and controlled vocabularies."""
    s0 = section0(claude_text)

    def row(name):
        m = re.search(rf"^\|\s*`{name}`\s*\|([^|]*)\|", s0, re.M)
        return ticks(m.group(1)) if m else []
    cfg = {"categories": set(row("ENTITY_CATEGORIES")),
           "source_types": set(row("SOURCE_TYPES")),
           "people_policy": (row("PEOPLE_POLICY") or ["no-person-pages"])[0],
           "extraction_dir": (row("EXTRACTION_DIR") or [None])[0]}
    if not cfg["categories"]:
        sys.exit("setup error: could not read ENTITY_CATEGORIES from the CLAUDE.md section 0 table")
    if cfg["people_policy"] == "person-pages":
        cfg["categories"].add("person")
    # category -> {"fields": [...], "profile": [...]}
    cfg["cat_fields"] = {}
    for cells in table_after(s0, "**Category fields.**"):
        if len(cells) >= 3 and ticks(cells[0]):
            cfg["cat_fields"][ticks(cells[0])[0]] = {"fields": ticks(cells[1]), "profile": ticks(cells[2])}
    unknown = set(cfg["cat_fields"]) - cfg["categories"]
    if unknown:
        sys.exit(f"setup error: Category fields table names unknown categories {sorted(unknown)}")
    # (field, category or None) -> set of allowed values
    cfg["vocab"] = {}
    for cells in table_after(s0, "**Controlled vocabularies.**"):
        if len(cells) >= 2 and ticks(cells[0]):
            qual = re.search(r"\(([^)]+)\)", cells[0].split("`")[-1])
            cfg["vocab"][(ticks(cells[0])[0], qual.group(1).strip() if qual else None)] = set(ticks(cells[1]))
    for cat, spec in cfg["cat_fields"].items():
        for f in spec["fields"]:
            if (f, cat) not in cfg["vocab"] and (f, None) not in cfg["vocab"]:
                sys.exit(f"setup error: no controlled vocabulary for field '{f}' (category {cat})")
    return cfg


def vocab_for(w, field, category):
    v = w.config["vocab"]
    return v.get((field, category), v.get((field, None)))


def frontmatter(text):
    m = re.match(r"---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not m:
        return None
    fields, key = {}, None
    for line in m.group(1).splitlines():
        km = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
        if km:
            key = km.group(1)
            fields[key] = re.sub(r"\s+#.*$", "", km.group(2)).strip()
            continue
        # block-style list item ("  - value") under a key with no inline value: store as "[a, b]"
        im = re.match(r"^\s*-\s+(.*)$", line)
        if im and key and (fields[key] == "" or fields[key].startswith("[")):
            item = re.sub(r"\s+#.*$", "", im.group(1)).strip()
            prev = fields[key][1:-1] if fields[key] else ""
            fields[key] = "[" + (prev + ", " if prev else "") + item + "]"
    fields["_end"] = m.end()
    return fields


def as_list(value):
    value = (value or "").strip()
    if not value.startswith("["):
        return []
    # split on commas, but not inside "double" or 'single' quoted items (aliases may contain commas)
    items = re.findall(r"\s*(\"[^\"]*\"|'[^']*'|[^,]+)", value[1:-1])
    return [i.strip().strip('"').strip("'").strip() for i in items if i.strip().strip("\"'").strip()]


def values(value):
    """A frontmatter value as a list: inline list items, or the single scalar."""
    value = (value or "").strip()
    if value.startswith("["):
        return as_list(value)
    value = value.strip('"').strip("'").strip()
    return [value] if value else []


def links(text):
    """Yield (target, anchor) for wikilinks, ignoring those inside inline code spans."""
    for m in LINK_RE.finditer(re.sub(r"`[^`\n]*`", "", text)):
        yield m.group(1).strip(), (m.group(2) or "").strip()


def section(body, name):
    """Text of the '## <name>' section (up to the next level-2 heading), or None."""
    m = re.search(rf"^## {re.escape(name)}[^\n]*\n(.*?)(?=^## |\Z)", body, re.M | re.S)
    return m.group(1) if m else None


def tables(text):
    """Markdown tables in text, each as (header cells, [row cells]) with cells stripped."""
    out, cur = [], []
    for line in text.splitlines() + [""]:
        if line.strip().startswith("|"):
            cur.append([c.strip() for c in line.strip().strip("|").split("|")])
        elif cur:
            rows = [r for r in cur if not all(re.fullmatch(r":?-+:?", c) for c in r)]
            if rows:
                out.append((rows[0], rows[1:]))
            cur = []
    return out


def log_entries(w):
    return re.split(r"\n## \[", w.text["log"])


# ---------------------------------------------------------------- checks
META_PAGES = {"index.md", "log.md", "contradictions.md"}
ALLOWED_TOP_DIRS = {"sources", "entities"}
TOLERATED_TOP = {".obsidian", ".trash"}  # viewer settings and the viewer's own trash folder are fine
# files the operating system or sync tools create by themselves; never treated as sources
SYSTEM_FILES = {"desktop.ini", "thumbs.db", "ehthumbs.db"}


def is_system_file(p):
    return p.name.lower() in SYSTEM_FILES or p.name.startswith(".") or p.name.startswith("~$")


def check_structure(w):
    """wiki/ layout matches CLAUDE.md section 4: flat sources/ and entities/, meta pages at top level,
    the extraction folder, nothing else (no stray files, no subfolders, no nested viewer vaults)."""
    out = []
    extract_top = w.extract_rel.split("/")[0] if w.extract_rel else None
    allowed = ALLOWED_TOP_DIRS | TOLERATED_TOP | ({extract_top} if extract_top else set())
    for p in sorted(w.wiki.iterdir()):
        if p.is_dir() and p.name not in allowed:
            out.append(f"wiki/{p.name}/: unexpected folder")
        elif p.is_file() and p.name not in META_PAGES:
            out.append(f"wiki/{p.name}: unexpected file at wiki/ top level")
    for name in sorted(META_PAGES):
        if not (w.wiki / name).exists():
            out.append(f"wiki/{name}: required meta page is missing")
    for sub in sorted(ALLOWED_TOP_DIRS):
        d = w.wiki / sub
        if not d.is_dir():
            out.append(f"wiki/{sub}/: required folder is missing")
            continue
        for p in sorted(d.iterdir()):
            rel = f"wiki/{sub}/{p.name}"
            if p.is_dir():
                hint = " (a nested Obsidian vault: open wiki/ as ONE vault)" if p.name == ".obsidian" else ""
                out.append(f"{rel}/: subfolder not allowed (folders must be flat){hint}")
            elif p.suffix != ".md":
                out.append(f"{rel}: non-markdown file in a page folder")
    for p in w.all_md:
        rel = p.relative_to(w.wiki).as_posix()
        if "/" not in rel and p.name not in META_PAGES:
            pass  # reported above as unexpected top-level file
        elif rel.count("/") > 1:
            out.append(f"wiki/{rel}: page nested too deep")
    if w.extract and w.extract.is_dir():
        base = w.extract.relative_to(w.root).as_posix()
        for d in sorted(w.extract.iterdir()):
            if is_system_file(d):
                continue
            if not d.is_dir():
                out.append(f"{base}/{d.name}: stray file (only <source-slug>/ folders belong here)")
                continue
            for p in sorted(d.iterdir()):
                rel = f"{base}/{d.name}/{p.name}"
                if is_system_file(p):
                    continue
                if p.is_dir():
                    if p.name not in EXTRACT_DIRS:
                        out.append(f"{rel}/: unexpected folder (allowed: {', '.join(sorted(EXTRACT_DIRS))})")
                        continue
                    for q in sorted(p.iterdir()):
                        if is_system_file(q):
                            continue
                        if q.is_dir():
                            out.append(f"{rel}/{q.name}/: subfolder not allowed")
                        elif q.suffix.lower() not in EXTRACT_DIRS[p.name]:
                            out.append(f"{rel}/{q.name}: file type not allowed in {p.name}/")
                elif p.name not in EXTRACT_FILES:
                    out.append(f"{rel}: unexpected file (allowed: {', '.join(sorted(EXTRACT_FILES))})")
    elif w.extract:
        out.append(f"{w.config['extraction_dir']}/: required extraction folder is missing")
    return out


def check_duplicate_filename(w):
    """Links use bare filenames, so the same name in two folders makes links ambiguous (section 4)."""
    out = []
    for stem, paths in sorted(w.by_stem.items()):
        if len(paths) > 1:
            desc = ", ".join(f"{p.relative_to(w.wiki).as_posix()} ({p.stat().st_size} bytes)" for p in paths)
            out.append(f"'{stem}' exists {len(paths)} times: {desc}")
    return out


def check_empty_page(w):
    """Empty or near-empty notes, typically created by clicking a link in a viewer that couldn't resolve it."""
    out = []
    for p in w.all_md:
        body = p.read_text(encoding="utf-8-sig").strip()
        if len(body) < 40:
            out.append(f"{p.relative_to(w.wiki).as_posix()}: empty or near-empty ({p.stat().st_size} bytes)")
    return out


def check_raw(w):
    baseline = {}
    for line in w.text["log"].splitlines():
        m = re.search(r"`([^`]+)`[^\n]*?\b([0-9a-f]{64})\b[^\n]*?\b(\d{2,})\b", line)
        if m:
            baseline[m.group(1)] = (m.group(2), int(m.group(3)))
    if not baseline:
        return ["no raw/ baseline found in wiki/log.md (expected `file`: <sha256>, <bytes> lines)"]
    out = [f"{p.name}/: subfolder in raw/ (raw/ must be flat; ask the user to move its files up)"
           for p in sorted(w.raw.iterdir()) if p.is_dir() and not p.name.startswith(".")]
    present = {p.name for p in w.raw.iterdir() if p.is_file() and not is_system_file(p)}
    for name in sorted(present - set(baseline)):
        out.append(f"{name}: in raw/ but not in the log baseline (new file? record it at ingest)")
    for name in sorted(set(baseline) - present):
        out.append(f"{name}: in the log baseline but missing from raw/")
    for name in sorted(present & set(baseline)):
        p = w.raw / name
        sha, size = baseline[name]
        digest = hashlib.sha256(p.read_bytes()).hexdigest()
        if digest != sha or p.stat().st_size != size:
            out.append(f"{name}: CHANGED since baseline (hash or size differs)")
    return out


def check_frontmatter(w):
    out = []
    for k, f in w.fm.items():
        if f is None:
            out.append(f"{k}: no YAML frontmatter")
            continue
        out += [f"{k}: missing '{r}'" for r in REQUIRED if r not in f]
        t = f.get("type")
        if t not in TYPES:
            out.append(f"{k}: type '{t}' not in {sorted(TYPES)}")
        if t == "entity":
            if f.get("category") not in w.config["categories"]:
                out.append(f"{k}: category '{f.get('category')}' not in {sorted(w.config['categories'])}")
            if w.pages[k].parent.name != "entities":
                out.append(f"{k}: entity page is not in wiki/entities/")
        if t == "source":
            if w.pages[k].parent.name != "sources":
                out.append(f"{k}: source page is not in wiki/sources/")
            raw_file = f.get("raw_file", "").strip('"')
            if not raw_file or not (w.raw / raw_file).exists():
                out.append(f"{k}: raw_file '{raw_file}' missing or not found in raw/")
            st = f.get("source_type")
            if w.config["source_types"] and st not in w.config["source_types"]:
                out.append(f"{k}: source_type '{st}' not in {sorted(w.config['source_types'])}")
        out += [f"{k}: sources lists unknown slug '{s}'" for s in as_list(f.get("sources")) if s not in w.sources]
    return out


def check_fields(w):
    """Category fields (CLAUDE.md section 0, wiki-page-format section 5.5): required frontmatter fields
    with controlled-vocabulary values, and the required Profile rows."""
    out = []
    vocab_fields = {f for f, _ in w.config["vocab"]}
    for k, f in w.fm.items():
        if not f or f.get("type") != "entity":
            continue
        cat = f.get("category")
        spec = w.config["cat_fields"].get(cat, {"fields": [], "profile": []})
        for field in spec["fields"]:
            if field not in f:
                out.append(f"{k}: missing required field '{field}' for category {cat}")
            elif not values(f[field]):
                out.append(f"{k}: required field '{field}' is empty (use 'Not stated' if the sources don't say)")
        for field in sorted(vocab_fields & set(f)):
            allowed = vocab_for(w, field, cat)
            if allowed is None:
                out.append(f"{k}: field '{field}' has no vocabulary for category {cat}")
                continue
            out += [f"{k}: {field} value '{v}' not in the vocabulary" for v in values(f[field]) if v not in allowed]
        if spec["profile"]:
            prof = section(w.text[k][f["_end"]:], "Profile")
            if prof is None:
                out.append(f"{k}: no '## Profile' section (required for category {cat})")
                continue
            rows = {}
            for _, body_rows in tables(prof):
                for r in body_rows:
                    rows[r[0].strip("* ").lower()] = r[1] if len(r) > 1 else ""
            for name in spec["profile"]:
                if name.lower() not in rows:
                    out.append(f"{k}: Profile row '{name}' missing")
                elif not rows[name.lower()].strip():
                    out.append(f"{k}: Profile row '{name}' is empty (write 'not stated' or 'n/a (<reason>)')")
    return out


def check_extracted(w):
    """Every source has a complete, balanced extraction folder (wiki-ingest section 8.1.1)."""
    if not w.extract:
        return []
    out = []
    read_via = vocab_for(w, "read_via", None)
    base = w.extract.relative_to(w.root).as_posix()
    for s in sorted(w.sources):
        d = w.extract / s
        if not d.is_dir():
            out.append(f"{s}: no extraction folder {base}/{s}/")
            continue
        missing = [n for n in sorted(EXTRACT_FILES) if not (d / n).is_file()]
        missing += [n + "/" for n in sorted(EXTRACT_DIRS) if not (d / n).is_dir()]
        if missing:
            out.append(f"{s}: extraction folder lacks {', '.join(missing)}")
        if not (d / "audit.md").is_file():
            continue
        a = frontmatter((d / "audit.md").read_text(encoding="utf-8-sig")) or {}
        nums = {}
        for key in AUDIT_KEYS:
            if not re.fullmatch(r"\d+", a.get(key, "")):
                out.append(f"{s}: audit.md frontmatter lacks a number for '{key}'")
            else:
                nums[key] = int(a[key])
        if a.get("source", "").strip('"') != s:
            out.append(f"{s}: audit.md 'source' is '{a.get('source', '')}', expected '{s}'")
        raw_page = w.fm[s].get("raw_file", "").strip('"') if w.fm.get(s) else ""
        if a.get("raw_file", "").strip('"') != raw_page:
            out.append(f"{s}: audit.md raw_file differs from the source page's raw_file")
        if len(nums) == len(AUDIT_KEYS):
            gaps_needed = []
            if nums["pages_processed"] != nums["pages_total"]:
                gaps_needed.append(f"pages {nums['pages_processed']}/{nums['pages_total']}")
            for kind in ("figures", "tables", "equations"):
                if nums[f"{kind}_extracted"] < nums[f"{kind}_mentioned"]:
                    gaps_needed.append(f"{kind} {nums[kind + '_extracted']}/{nums[kind + '_mentioned']}")
            if nums["references_extracted"] != nums["references_listed"]:
                gaps_needed.append(f"references {nums['references_extracted']}/{nums['references_listed']}")
            if nums["headings_in_fulltext"] != nums["headings_total"]:
                gaps_needed.append(f"headings {nums['headings_in_fulltext']}/{nums['headings_total']}")
            gaps_text = (d / "gaps.md").read_text(encoding="utf-8-sig") if (d / "gaps.md").is_file() else ""
            gap_items = len(re.findall(r"^\s*[-*] ", gaps_text, re.M))
            if gaps_needed and nums["open_gaps"] == 0:
                out.append(f"{s}: audit does not balance ({'; '.join(gaps_needed)}) and open_gaps is 0")
            if nums["open_gaps"] != gap_items:
                out.append(f"{s}: audit open_gaps={nums['open_gaps']} but gaps.md lists {gap_items} item(s)")
            figs = [p for p in (d / "figures").glob("fig-*.md")] if (d / "figures").is_dir() else []
            tabs = [p for p in (d / "tables").glob("table-*.md")
                    if "-part" not in p.stem] if (d / "tables").is_dir() else []
            if len(figs) != nums["figures_extracted"]:
                out.append(f"{s}: audit figures_extracted={nums['figures_extracted']} but figures/ has {len(figs)} fig-*.md")
            if len(tabs) != nums["tables_extracted"]:
                out.append(f"{s}: audit tables_extracted={nums['tables_extracted']} but tables/ has {len(tabs)} table-*.md")
        if (d / "tables").is_dir():
            for p in sorted((d / "tables").glob("table-*.md")):
                if not p.with_suffix(".csv").is_file():
                    out.append(f"{s}: tables/{p.name} has no {p.stem}.csv")
        if (d / "figures").is_dir():
            for p in sorted((d / "figures").glob("fig-*.md")):
                pat = re.compile(rf"^{re.escape(p.stem)}(?:[a-z]|-[a-z0-9]+)?\.(png|jpe?g|webp)$", re.I)
                if not any(pat.match(q.name) for q in (d / "figures").iterdir()):
                    out.append(f"{s}: figures/{p.name} has no image ({p.stem}.png)")
        # provenance tags: present on every table and figure description; values from the vocabulary
        described = sorted((d / "tables").glob("*.md")) + sorted((d / "figures").glob("*.md")) \
            if (d / "tables").is_dir() and (d / "figures").is_dir() else []
        for p in described:
            if "read_via:" not in p.read_text(encoding="utf-8-sig"):
                out.append(f"{s}: {p.parent.name}/{p.name} has no read_via tag")
        if read_via:
            for p in described + [d / "fulltext.md"]:
                if not p.is_file():
                    continue
                for m in re.finditer(r"read_via:\s*([^\n|]*?)\s*(?:-->|$)", p.read_text(encoding="utf-8-sig"), re.M):
                    for v in re.split(r"[,;]", m.group(1)):
                        v = v.strip().strip("`*").strip()
                        if v and v not in read_via:
                            out.append(f"{s}: {p.relative_to(d).as_posix()}: read_via '{v}' not in the vocabulary")
    return out


def check_quant(w):
    """Quantitative-data tables (wiki-page-format section 7.7): required columns, no blank context cells,
    Scale from the vocabulary."""
    out = []
    scale = vocab_for(w, "scale", None)
    for k, f in w.fm.items():
        if not f or f.get("type") not in ("entity", "source"):
            continue
        body = w.text[k][f["_end"]:]
        for name in ("Quantitative Data", "Quantitative Results"):
            sec = section(body, name)
            if sec is None:
                continue
            for header, rows in tables(sec):
                head = [h.lower() for h in header]
                miss = [c for c in QUANT_COLS if c not in head]
                if miss:
                    out.append(f"{k} ({name}): table lacks column(s) {miss}")
                    continue
                for r in rows:
                    cell = dict(zip(head, r + [""] * (len(head) - len(r))))
                    label = (cell["quantity"] or "?")[:50]
                    blank = [c for c in QUANT_NONBLANK if not cell[c].strip()]
                    if blank:
                        out.append(f"{k} ({name}): row '{label}' has blank {blank} (write 'not stated')")
                    if scale and cell["scale"].strip() and cell["scale"].strip() not in scale:
                        out.append(f"{k} ({name}): row '{label}' scale '{cell['scale']}' not in the vocabulary")
    return out


def check_sources_mismatch(w):
    out = []
    for k, f in w.fm.items():
        if not f or f.get("type") != "entity":
            continue
        body = w.text[k][f["_end"]:]
        listed = set(as_list(f.get("sources")))
        section_text = body.split("\n## Sources")[-1] if "\n## Sources" in body else ""
        in_section = {t for t, _ in links(section_text) if t in w.sources}
        in_body = {t for t, _ in links(body) if t in w.sources}
        if listed != in_section:
            out.append(f"{k}: frontmatter sources {sorted(listed)} != Sources section {sorted(in_section)}")
        if in_body - listed:
            out.append(f"{k}: body cites {sorted(in_body - listed)} but they are not in frontmatter sources")
    return out


def path_link_ok(w, target):
    """A link with a folder path is allowed only into the extraction layer, and must exist."""
    if not w.extract_rel or not target.startswith(w.extract_rel + "/"):
        return False
    p = w.wiki / target
    return p.is_file() or p.with_name(p.name + ".md").is_file()


def check_broken_link(w):
    out = []
    for k, txt in w.text.items():
        for t, _ in links(txt):
            if "/" in t:
                if not path_link_ok(w, t):
                    out.append(f"{k}: [[{t}]] (path links are allowed only to existing files in the extraction folder)")
            elif t not in w.pages:
                out.append(f"{k}: [[{t}]]")
        for m in EMBED_RE.finditer(re.sub(r"`[^`\n]*`", "", txt)):
            t = m.group(1).strip()
            if "/" not in t:
                out.append(f"{k}: ![[{t}]] (embeds are allowed only from the extraction folder, by path)")
    return out


def check_broken_anchor(w):
    return [f"{k}: [[{t}#{a}]]" for k, txt in w.text.items() for t, a in links(txt)
            if a and t in w.pages and a.lower() not in w.heads[t]]


def check_orphan(w):
    inbound = defaultdict(set)
    for k, txt in w.text.items():
        for t, _ in links(txt):
            if t != k:
                inbound[t].add(k)
    out = []
    for k, f in w.fm.items():
        if k == "index":
            continue
        is_meta = bool(f) and f.get("type") == "meta"
        allowed = inbound[k] - ({"log"} if is_meta else {"index", "log"})
        if not allowed:
            out.append(f"{k}: no inbound links" + ("" if is_meta else " from content pages"))
    return out


def check_dup_alias(w):
    names = defaultdict(set)
    for k, f in w.fm.items():
        if not f:
            continue
        for a in as_list(f.get("aliases")) + [f.get("title", "").strip('"')]:
            if a:
                names[a.lower()].add(k)
    out = [f"'{a}' used by {sorted(ks)}" for a, ks in names.items() if len(ks) > 1]
    out += [f"alias '{a}' of {sorted(ks)} equals the page name of another page"
            for a, ks in names.items() if a in w.pages and a not in ks]
    return out


def check_index(w):
    listed = {t for t, _ in links(w.text["index"]) if "/" not in t}
    out = [f"{k}: page exists but is not in index.md" for k in w.pages if k != "index" and k not in listed]
    out += [f"{k}: listed in index.md but page does not exist" for k in listed if k not in w.pages]
    return out


def check_log(w):
    out = [f"{s}: no '## [date] ingest | ...' entry with '- source: [[{s}]]' in log.md"
           for s in sorted(w.sources)
           if not re.search(rf"\] ingest \|.*\n- source: \[\[{re.escape(s)}\]\]", w.text["log"])]
    if w.extract:
        out += [f"{s}: no '## [date] extract | ...' entry with '- source: {s}' in log.md"
                for s in sorted(w.sources)
                if not re.search(rf"\] extract \|.*\n- source: (?:\[\[)?{re.escape(s)}\b", w.text["log"])]
    return out


def check_people(w):
    if w.config["people_policy"] != "no-person-pages":
        return []
    out, person_pages = [], set()
    for k, f in w.fm.items():
        if f and f.get("category") == "person":
            out.append(f"{k}: category person (not allowed under no-person-pages)")
            person_pages.add(k)
        if w.pages[k].parent.name == "entities" and re.search(
                r"^\*\*Definition:\*\*.*\b(first|first-listed|lead) author\b|researcher who", w.text[k], re.M):
            out.append(f"{k}: definition appears to describe an individual")
    for k, txt in w.text.items():
        out += [f"{k}: links person page [[{t}]]" for t in sorted({t for t, _ in links(txt)} & person_pages)]
    return out


def check_stale(w):
    out = []
    for sec in re.split(r"\n## ", w.text["contradictions"])[1:]:
        anchor = sec.split("\n")[0].strip()
        if not re.search(r"\*\*(Type|Sources|Status|Pages affected):\*\*", sec):
            continue  # a heading in the page header, not a register entry
        if not re.search(r"\*\*Status:\*\*\s*\w+", sec):
            out.append(f"contradictions#{anchor}: no Status line")
        # The field wraps onto continuation lines, so read to the next "- **" or the end of the
        # entry. Reading only the first line hid pages named on a second line (fixed 2026-10-26).
        pa = re.search(r"Pages affected:\*\*(.*?)(?=\n- \*\*|\Z)", sec, re.S)
        for page, _ in links(pa.group(1) if pa else ""):
            if page in w.text and page != "contradictions" and f"contradictions#{anchor}" not in w.text[page]:
                out.append(f"{page}: named in contradictions#{anchor} but does not link to it")
    return out


def check_image_coverage(w):
    out = []
    for s in sorted(w.sources):
        covered = any(f"[[{s}]]" in e and not re.match(r"[^\]]*\] lint", e)
                      and re.search(r"^- image coverage[ :(]", e, re.M) for e in log_entries(w))
        if not covered:
            out.append(f"{s}: no ingest/update log entry with an '- image coverage' line (image pass pending)")
    return out


def check_uncited(w):
    out = []
    for k, f in w.fm.items():
        if not f or f.get("type") != "entity":
            continue
        body = w.text[k][f["_end"]:]
        if "## Key Details" not in body:
            continue
        details = body.split("## Key Details", 1)[1].split("\n## ")[0]
        blocks, cur, head = [], [], ""
        for line in details.split("\n"):
            if line.startswith("#"):
                if cur:
                    blocks.append((head, cur)); cur = []
                head = line
            elif re.match(r"^(- |\d+\. )", line):
                if cur:
                    blocks.append((head, cur))
                cur = [line]
            elif line.strip():
                cur.append(line)
        if cur:
            blocks.append((head, cur))
        for head, block in blocks:
            joined = " ".join(block)
            if len(joined) > 60 and not CITATION_RE.search(head + " " + joined):
                out.append(f"{k}: {block[0].strip()[:110]}")
    return out


# heuristic for check_units: what may follow a number, and what may precede it, for it to be "unitless-ok"
UNIT_AFTER = re.compile(
    r"^\s?(%|‰|°|℃|K\b|[kmµμn]?g\b|[kmµμn]?L\b|[mµμnp]?M\b|[kmµμn]?mol\b|U\b|kDa\b|Da\b|Å|[nµμmck]?m\b|"
    r"[nµμmck]?m[23]\b|h\b|hr?s?\b|min\b|s\b|ms\b|d\b|rpm\b|vvm\b|bar\b|[kM]?Pa\b|psi\b|ppm\b|ppb\b|"
    r"[kM]?J\b|kcal\b|W\b|CFU\b|log\b|bp\b|kb\b|nt\b|aa\b|dpi\b|px\b|-?fold\b|×|x\b|\^|e[-+]?\d|/)", re.I)
# words that end a count's noun phrase: function words and prepositions ("0.5 across 15 …" is not a count)
NOT_A_NOUN = {"and", "or", "to", "the", "of", "in", "at", "with", "than", "vs", "versus", "from", "by",
              "for", "on", "was", "were", "is", "are", "a", "an", "as", "per", "when", "which", "that",
              "across", "between", "among", "over", "under", "into", "after", "before", "during", "within",
              "without", "about", "above", "below", "against", "toward", "towards", "through", "via", "has",
              "its", "this", "thus", "less", "unless", "plus", "minus", "whereas", "always", "perhaps"}
# words ending in "s" that are not plural nouns
NOT_PLURAL = {"analysis", "basis", "synthesis", "hypothesis", "bias", "process", "class", "mass", "gas", "glass",
              "loss", "stress", "success", "access", "various", "numerous", "previous", "continuous", "famous",
              "virus", "status", "corpus", "genus", "consensus", "focus", "bonus", "nexus", "serious"}
CHAIN = r"(?:[-−]?\d+(?:[.,]\d+)?(?:\s?[–-]\s?\d+)?\s*(?:\([^()]*\))?\s*(?:,|and|or|&)\s*)*"
SKIP_BEFORE = re.compile(r"(?:pH|EC|Fig\.|Figs\.|Table|Tables|§|Eq\.|p\.|pp\.|App\.|fn\.|Ref\.|Refs\.|step|Step|"
                         r"round|Round|version|v|n\s?[=≥≤<>]|N\s?[=≥≤<>]|Phase|phase|generation|top|"
                         r"[Rr]eferences?|[Ii]tems?|[Ee]ntry|[Ee]ntries|[Ss]ection|[Cc]hapter)\s*" + CHAIN + r"$")
# unitless metrics: a number right after one of these (optionally "of", "=", "above" …) needs no unit
METRIC_BEFORE = re.compile(r"(?:R²|R\^?2|r²|AUC|F1(?:[- ]score)?|LogP|logP|log P|ρ|κ|MCC|Q3|pLDDT|RMSD)"
                           r"\s*(?:of|from|=|≈|~|>|<|≥|≤|above|below|exceeding|over|under|was|is|were|reached)?\s*"
                           r"(?:about|approximately|around)?\s*" + CHAIN + r"$")
# an acronym- or CamelCase-style name just before the number: a version or designation (SignalP 6.0, MEGA 11)
NAME_BEFORE = re.compile(r"(?<![\w-])(?=[A-Za-z]*[A-Z][a-z0-9]*[A-Z])[A-Za-z][A-Za-z0-9]*\s+$")
# a second number after a range or arrow; the unit follows that number ("85 → 92 °C", "1.4- to 2.3-fold")
RANGE_TAIL = re.compile(r"^\s*-?\s*(?:→|->|–|-|to)\s*(?:about|approximately|~)?\s*[-−]?\d+(?:[.,]\d+)?")
UNIT_SECTIONS = ("Overview", "Key Contributions", "Results", "Main Claims", "Key Details")
NUM_RE = re.compile(r"(?<![\w.\-/′'^:−+])[-−±]?\d+(?:[.,]\d+)?(?:\s?(?:–|-|to)\s?\d+(?:[.,]\d+)?)?"
                    r"(?![\w′']|[.,:]\d)")


def count_noun_follows(rest):
    """True if a plural noun follows within a few words: '250 commercially available beers',
    '1,000 volatile and 53 nonvolatile metabolites'. Stops at punctuation and at function words."""
    toks = re.findall(r"[A-Za-z][A-Za-z\-]*|\d+(?:[.,]\d+)?|[^\sA-Za-z\d]", rest)[:6]
    prev = ""
    for tok in toks:
        low = tok.lower()
        if tok[0].isdigit():
            if prev not in ("and", "or", "to"):
                return False
        elif not tok[0].isalpha():
            return False
        elif low in ("and", "or", "to"):
            pass
        elif low in NOT_A_NOUN:
            return False
        elif low.endswith("s") and len(low) > 3 and low not in NOT_PLURAL and not low.endswith("ss"):
            return True
        prev = low
    return False


def check_units(w):
    out = []
    for k, f in w.fm.items():
        if not f or f.get("type") not in ("entity", "source"):
            continue
        body = w.text[k][f["_end"]:]
        for name in UNIT_SECTIONS:
            sec = section(body, name)
            if not sec:
                continue
            # join wrapped lines so that a bullet or paragraph is checked as one unit
            items, cur = [], ""
            for line in sec.splitlines():
                if not line.strip() or line.lstrip().startswith(("|", "#", ">")):
                    if cur:
                        items.append(cur)
                    cur = ""
                elif re.match(r"\s*(?:[-*]|\d+\.)\s", line):
                    if cur:
                        items.append(cur)
                    cur = line
                else:
                    cur = (cur + " " + line.strip()) if cur else line
            if cur:
                items.append(cur)
            for line in items:
                t = re.sub(r"`[^`\n]*`|\[\[[^\]]*\]\]|\$[^$\n]*\$", " ", line)
                t = re.sub(r"\([^()]*(?:p\.|§|Fig\.|Table|Eq\.|ingest|synthesis|background)[^()]*\)", " ", t)
                t = re.sub(r"^\s*(?:[-*]|\d+\.)\s+", "", t)
                for m in NUM_RE.finditer(t):
                    num = m.group(0)
                    if re.fullmatch(r"(1[5-9]|20)\d\d", num):
                        continue  # a year
                    before = t[:m.start()]
                    if SKIP_BEFORE.search(before) or METRIC_BEFORE.search(before):
                        continue  # a locator or cross-reference, or a unitless metric (R², AUC, F1 …)
                    rest = t[m.end():]
                    if NAME_BEFORE.search(before) and not UNIT_AFTER.match(rest):
                        continue  # a version or designation after a name (SignalP 6.0, MEGA 11)
                    tail = RANGE_TAIL.match(rest)
                    if tail:
                        rest = rest[tail.end():]  # judge a range or arrow by the unit after its last number
                    if UNIT_AFTER.match(rest):
                        continue
                    if re.match(r"-[^\W\d_]", rest):
                        continue  # part of a hyphenated compound ("90-day", "7-page", "4,6-α-glucanotransferase")
                    if re.match(r"\s*\)", rest) and re.search(r"\(\s*$", before):
                        continue  # a bare count in parentheses ("bitter (12)")
                    if re.match(r"\s*of\s+[-−]?\d", rest):
                        continue  # "7 of 12 panelists": the second number carries the noun
                    nxt = re.match(r"\s?([A-Za-z][A-Za-z\-]*)", rest)
                    word = nxt.group(1).lower() if nxt else ""
                    if word and word not in NOT_A_NOUN and num == "1":
                        continue  # "1 round"
                    if count_noun_follows(rest):
                        continue  # a count followed by a plural noun ("3 rounds", "250 commercial beers")
                    out.append(f"{k} ({name}): '{num}' without a unit: …{t[max(0, m.start() - 30):m.end() + 20].strip()}…")
    return out


def check_extracted_orphan(w):
    if not w.extract or not w.extract.is_dir():
        return []
    return [f"{d.name}: extraction folder without a source page (ingest pending?)"
            for d in sorted(w.extract.iterdir()) if d.is_dir() and d.name not in w.sources]


def check_profile_sources(w):
    """On an entity page with a required Profile and two or more sources, every source is cited by
    [[slug]] inside the Profile: a later source merged into the page must update the Profile and the
    classification too (wiki-ingest section 8.1 step 4), not only add a Key Details subsection."""
    out = []
    for k, f in w.fm.items():
        if not f or f.get("type") != "entity":
            continue
        if not w.config["cat_fields"].get(f.get("category"), {}).get("profile"):
            continue
        srcs = as_list(f.get("sources"))
        if len(srcs) < 2:
            continue
        prof = section(w.text[k][f["_end"]:], "Profile") or ""
        # The 'Sources reviewed' row only records that a source was weighed; it is not evidence that
        # the descriptive rows were re-derived with it, which is what section 5.5 asks for. Counting
        # it let a Profile that had never been rewritten pass this check.
        prof = "\n".join(ln for ln in prof.splitlines()
                         if not re.match(r"\s*\|\s*Sources reviewed\s*\|", ln, re.I))
        cited = {t for t, _ in links(prof)}
        out += [f"{k}: Profile never cites [[{s}]], one of the page's sources (re-derive the Profile rows "
                f"and classification with it, then list it in the 'Sources reviewed' row)" for s in srcs if s not in cited]
    return out


# A ranking, uniqueness or count claim in the page's own voice: something the agent worked out over
# the corpus rather than copied from a source, so nothing in the extraction layer can confirm it.
# "the most <adjective>" is left out unless the adjective is a corpus word, because "the most potent
# peptide" is usually a source's finding while "the most restrictive of the four" is the agent's.
_DERIVED = re.compile(
    r"\b(?:the\s+(?:only|first|last|sole)\b"
    r"|the\s+(?:most|least)\s+(?:restrictive|developed|repeated|complete|detailed|frequent\w*\s+report"
    r"|widely\s+used\s+in\s+this|common\s+in\s+this)"
    r"|the\s+(?:highest|lowest|largest|smallest|biggest|best|worst|weakest|strongest|densest)\b"
    r"|(?:more|fewer|less)\s+than\s+any\b"
    r"|\border(?:s)?\s+of\s+magnitude\b"
    # A count over the corpus or over a table is derived; a count of experimental units is usually
    # the source's own measured result, copied. Hence the noun list: "4 of the 16 sources" is the
    # agent's arithmetic, while "24 of 24 designs" and "7 of 12 panelists" are the paper's. Measured
    # against the known-bad corpus: restricting the digit branch this way instead of allowing any
    # noun drops 13 false positives on the live wiki (20 findings to 7) and loses 5 on the corpus.
    r"|\b\d+\s+of\s+(?:the\s+)?\d+\s+"
    r"(?:sources?|papers?|studies|study|reviews?|rows?|Tables?|tabulated|jurisdictions?"
    r"|entries|criteria|criterion|benchmarks?|cases?|columns?|sections?|pages?|of\s+the)\b"
    # Spelled-out numerals, which the digit branch could never match: "three of the four sources".
    r"|\b(?:two|three|four|five|six|seven|eight|nine|ten)\s+of\s+(?:the\s+)?"
    r"(?:two|three|four|five|six|seven|eight|nine|ten|\d+)\b"
    r"|the\s+most\s+(?:widely|commonly|frequently|often)\s+"
    r"(?:used|reported|studied|cited|applied)\b"
    r"|\bonly\s+(?:one|two)\s+(?:source|paper|study|review|row|entry|of\s+the)\b)", re.I)

# Accounted for when the sentence carries a section 7.5 label (anywhere, including inside a longer
# parenthetical) or says what it was derived from.
_DERIVED_OK = re.compile(
    r"background, not from sources|ingest observation|ingest inference|synthesis"
    r"|\bcount (?:of|over)\b|\bby Table\b|\branking\b"
    # An explicitly attributed claim is the source's, not the agent's: "the review reports X is the
    # highest" needs no label, because the citation already carries the responsibility.
    r"|\b(?:the\s+)?(?:paper|review|article|source|authors|study|table|figure|caption)\s+"
    r"(?:itself\s+)?(?:report\w*|state\w*|call\w*|describ\w*|present\w*|say\w*|name\w*|"
    r"record\w*|claim\w*|attribut\w*|single\w*\s+out|keep\w*|select\w*|choos\w*|chose)\b"
    r"|\baccording to\b|\bin the (?:review|article|paper)'s (?:own )?(?:words|terms)\b", re.I)

# "the first" and "the last" are usually ordinals pointing into a list the sentence itself sets up
# ("the first is X, the second Y"; "the first-stage generator"; "the first of the four obstacles"),
# not rankings over the corpus. Measured: dropping these removes 13 false positives from 148 with no
# loss of recall against the known-bad corpus.
_DERIVED_ORDINAL = re.compile(
    r"the\s+(?:first|last)\s*-\s*\w"
    r"|the\s+(?:first|last)\s+(?:is|was|are|were|gives|gave|reach\w*|gets)\b"
    r"|the\s+(?:first|last)\s+of\s+the\s+(?:two|three|four|five|six)\b"
    r"|the\s+(?:first|last)\s+(?:missed|correctly|equality|and)\b"
    r"|the\s+(?:first|last)\s+(?:two|three|four|few)\b"
    r"|\bthe\s+(?:second|third|other)\b", re.I)

# Superlatives used as fixed technical phrases rather than rankings over the corpus: a sole carbon
# source, a dilution series tasted from the lowest concentration, the best clones of a screening round,
# a threshold defined as the lowest detectable amount. Measured: 4 of 93 findings.
_DERIVED_IDIOM = re.compile(
    r"\bsole\s+(?:carbon|nitrogen|energy|phosphorus)\s+source\b"
    r"|\bthe\s+(?:lowest|highest)\s+(?:concentration|dilution|dose)\b"
    r"|\bthe\s+best\s+(?:clones?|variants?|candidates?|hits?|performing)\b"
    r"|\bthe\s+lowest\s+(?:concentration|amount|level)\s+(?:of|at)\b"
    r"|\b(?:except|only)\s+as\s+orders?\s+of\s+magnitude\b"
    r"|geometric\s+mean\s+of\s+the\s+lowest\b", re.I)


def check_derived(w):
    """Rankings, uniqueness claims and counts in a page's own voice carry a section 7.5 label or say
    what they were derived from. These are the statements the agent computes rather than copies, so
    the extraction layer cannot confirm them, and a wrong one reads exactly like a sourced fact."""
    out = []
    for k, f in w.fm.items():
        if not f or f.get("type") not in ("entity", "source"):
            continue
        # Strip quoted spans from the whole body first: a superlative inside a quotation is the
        # source's claim. Stripping after sentence-splitting leaves half-quotes that look like prose.
        body = re.sub(r'"[^"]*"', " … ", w.text[k][f["_end"]:])
        # Join hard-wrapped lines into whole bullets and paragraphs first. Splitting on every newline
        # separates a superlative at the start of a wrapped sentence from its §7.5 label at the end,
        # which reported labelled claims as unlabelled — the same wrapping trap as `locators` and
        # `stale`, hit here by this check itself.
        units = []
        for block in re.split(r"\n\s*\n|\n(?=\s*[-*|#>]|\s*\d+\. )", body):
            units.append(re.sub(r"\s+", " ", block).strip())
        for raw in [s2 for u in units for s2 in re.split(r"(?<=[.!?])\s+(?=[A-Z(\[*])", u)]:
            flat = re.sub(r"\s+", " ", raw).strip()
            if not flat or flat.startswith(("|", "> ", "- [[contradictions")):
                continue                       # table rows are governed by `quant`; callouts quote
            m = _DERIVED.search(flat)
            if m and re.match(r"the\s+(first|last)", m.group(0), re.I) \
                    and _DERIVED_ORDINAL.search(flat):
                continue                       # an ordinal into a list, not a ranking
            if m and _DERIVED_IDIOM.search(flat):
                continue                       # a fixed technical phrase, not a ranking
            if m and not _DERIVED_OK.search(flat):
                out.append(f"{k}: derived claim \"{m.group(0)}\" with no §7.5 label or stated basis: "
                           f"…{flat[max(0, m.start() - 40):m.start() + 70]}…")
    return out


def check_counts(w):
    """A claim of the form "N of the M Table K rows" matches the real row count of that table in the
    extraction. Conservative: reported only when no source listed on the page has a table-K with M
    data rows, so a page citing several sources is not flagged for picking the wrong one."""
    if not w.extract:
        return []
    out = []
    for k, f in w.fm.items():
        if not f or f.get("type") not in ("entity", "source"):
            continue
        srcs = [k] if f.get("type") == "source" else as_list(f.get("sources"))
        flat = re.sub(r"\s+", " ", w.text[k][f["_end"]:])
        for m in re.finditer(r"(\d+)\s+of\s+(?:the\s+)?(\d+)\s+Table\s+(\d+)", flat):
            num, den, tab = int(m.group(1)), int(m.group(2)), int(m.group(3))
            counts = {}
            for s in srcs:
                csv = w.extract / s / "tables" / f"table-{tab}.csv"
                if csv.is_file():
                    rows = [r for r in csv.read_text(encoding="utf-8-sig").split("\n")[1:] if r.strip()]
                    counts[s] = len(rows)
            if counts and den not in counts.values():
                where = ", ".join(f"{s} table-{tab}: {n}" for s, n in counts.items())
                out.append(f"{k}: claims 'of the {den} Table {tab}' but no cited source's table has "
                           f"{den} data rows ({where})")
            elif counts and num > max(counts.values()):
                out.append(f"{k}: claims '{num} of the {den}' for Table {tab}, more rows than any "
                           f"cited source's table has ({max(counts.values())})")
    return out


_NUMWORD = {"either": 2, "both": 2, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6,
            "seven": 7, "eight": 8, "nine": 9, "ten": 10}


def check_source_count(w):
    """A phrase like "in either source" or "any of the three sources" agrees with the page's own
    `sources` list. These go stale silently when a later source is merged into a page (§8.1 step 4)."""
    out = []
    for k, f in w.fm.items():
        if not f or f.get("type") != "entity":
            continue
        n = len(as_list(f.get("sources")))
        if not n:
            continue
        flat = re.sub(r"\s+", " ", w.text[k][f["_end"]:])
        for m in re.finditer(r"\b(?:in|by|of|across|among)\s+(?:any\s+of\s+)?(?:the\s+|all\s+)?"
                             r"(either|both|two|three|four|five|six|seven|eight|nine|ten)"
                             r"\s+sources?\b", flat, re.I):
            said = _NUMWORD[m.group(1).lower()]
            if said != n:
                out.append(f"{k}: says '{m.group(1)} source(s)' but the page lists {n}")
    return out


def check_rationale_values(w):
    """Every value in a page's classification frontmatter is accounted for in the `Classification
    rationale` row (§5.5): a value no rationale mentions is one nothing on the page supports. An
    acronym of the value counts, since rationales often abbreviate."""
    fields = ("engineering_approach", "approach", "model_class", "validation",
              "code_or_weights_available")
    out = []
    for k, f in w.fm.items():
        if not f or f.get("type") != "entity":
            continue
        prof = section(w.text[k][f["_end"]:], "Profile") or ""
        rat = ""
        for line in prof.splitlines():
            if re.match(r"\s*\|\s*Classification rationale\s*\|", line):
                rat = line.lower()
        if not rat:
            continue
        for fld in fields:
            vals = as_list(f.get(fld))
            if len(vals) < 2:
                continue                       # a single value needs no picking apart
            for v in vals:
                acronym = "".join(w0[0] for w0 in re.findall(r"[A-Za-z]+", v))
                if v.lower() in rat:
                    continue
                if len(acronym) > 2 and acronym.lower() in re.sub(r"[^a-z ]", "", rat).split():
                    continue
                out.append(f"{k}: {fld} lists `{v}` but the Classification rationale never mentions it")
    return out


def check_register_upkeep(w):
    """Register bookkeeping that goes stale as sources are added: a source page claiming no entries
    when the register names it, the preamble's source count, and `Status` printed before a later
    `Update` block instead of after every one (§6.4)."""
    out = []
    reg = w.text.get("contradictions", "")
    for k, f in w.fm.items():
        if f and f.get("type") == "source" and f"[[{k}]]" in reg:
            if re.search(r"Register entries involving this source:\*\*\s*none", w.text[k], re.I):
                out.append(f"{k}: 'Register entries involving this source: none', but "
                           f"contradictions.md names [[{k}]]")
    m = re.search(r"With\s+(\w+)\s+sources?\s+ingested", reg)
    if m:
        said = _NUMWORD.get(m.group(1).lower())
        if said and said != len(w.sources):
            out.append(f"contradictions: preamble says 'With {m.group(1)} sources ingested' but the "
                       f"wiki has {len(w.sources)} source pages")
    for sec in re.split(r"\n## ", reg)[1:]:
        anchor = sec.split("\n")[0].strip()
        order = re.findall(r"^- \*\*(Status|Update)", sec, re.M)
        if "Status" in order and order.index("Status") < len(order) - 1:
            out.append(f"contradictions#{anchor}: Status is printed before a later Update block; it "
                       f"states the entry's current standing, so it belongs after every Update")
    return out


def check_organism_column(w):
    """The `Organism / strain` column of a quantitative-data table holds an organism, not the enzyme
    or model being measured (§7.7). `not stated` or `n/a (<reason>)` is right when a source gives no
    host; the enzyme's identity belongs in the Quantity column, where it already is."""
    wrong = {k.replace("-", " "): (k, f.get("category"))
             for k, f in w.fm.items()
             if f and f.get("category") in ("enzyme", "computational-model")}
    out = []
    for k, f in w.fm.items():
        if not f or f.get("type") not in ("entity", "source"):
            continue
        for line in w.text[k][f["_end"]:].splitlines():
            cells = [c.strip() for c in line.split("|")]
            if len(cells) < 8 or cells[1] in ("Quantity", "Field") or set(cells[1]) <= {"-", ":"}:
                continue
            cell = cells[4].lower().strip("[]* ")
            hit = wrong.get(cell) or wrong.get(cell.replace("-", " "))
            if hit:
                out.append(f"{k}: Organism / strain cell is '{cells[4][:38]}', which is a "
                           f"{hit[1]} page, not an organism")
    return out


def check_gaps_coverage(w):
    """Every numbered item in a source's `gaps.md` is referenced **by its number** from somewhere in
    the wiki — normally the source page's Limitations & Open Questions, or a register entry, or an
    entity page (§7.4). An item recorded in the extraction and never carried onto a page is a known
    problem with the source that no reader of the pages can see.

    Item numbers are collected across the whole paragraph that links to the gaps file, because pages
    cite a run of them after one link ("in [[…/gaps.md|gaps]]: … (item 1); … (item 2)"), and ranges
    ("items 1-3") are expanded. Describing an item without its number does not count: the number is
    what makes the mapping checkable, so add it to the existing mention.

    Both numbering styles in use are recognised (`- **(1)** …` and `- 1. **…`). A gaps.md with
    findings but no numbering at all is reported, rather than skipped: an unnumbered file cannot be
    checked, and silently passing it is how the blind checks of 2026-10-26 came about."""
    if not w.extract:
        return []
    out = []
    paras = []
    for t in w.text.values():
        paras += re.split(r"\n\s*\n", t)
    for slug in sorted(w.sources):
        gaps = w.extract / slug / "gaps.md"
        if not gaps.is_file():
            continue
        text = gaps.read_text(encoding="utf-8-sig")
        # No "none" shortcut here: the word turns up inside findings (wu's data-availability note
        # begins "None. The article states …"), and matching it skipped that entire file in silence.
        # A file with no findings simply yields no items and no numbered bullets, which is handled below.
        items = {int(n) for n in re.findall(r"^\s*[-*]\s*\*\*\((\d+)\)", text, re.M)}
        items |= {int(n) for n in re.findall(r"^\s*[-*]\s*(\d+)\.\s*\*\*", text, re.M)}
        if not items:
            bullets = len(re.findall(r"^\s*[-*]\s*\*\*", text, re.M))
            if bullets:
                out.append(f"{slug}: gaps.md lists {bullets} finding(s) but numbers none of them, so "
                           f"coverage cannot be checked — number them `- 1. **…` and cite each by "
                           f"number from the page that carries it")
            continue
        cited = set()
        for para in paras:
            if f"{slug}/gaps.md" not in para:
                continue
            flat = re.sub(r"\s+", " ", para)
            for m in re.finditer(r"\bitems?\s+([\d]+(?:\s*(?:,|and|[–-])\s*\d+)*)", flat):
                for a, b in re.findall(r"(\d+)(?:\s*[–-]\s*(\d+))?", m.group(1)):
                    cited.update(range(int(a), int(b or a) + 1))
        missing = sorted(items - cited)
        if missing:
            out.append(f"{slug}: gaps.md item(s) {', '.join(map(str, missing))} of {len(items)} are "
                       f"not referenced by number from any page (carry each into the source page's "
                       f"Limitations & Open Questions, or the register if it changes a wiki statement; "
                       f"if a page already describes one, add its item number)")
    return out


def _norm_text(s):
    """Normalize for quotation matching: typography, comments, wikilinks, emphasis, case, whitespace."""
    import unicodedata
    s = unicodedata.normalize("NFKD", s)
    for a, b in (("’", "'"), ("‘", "'"), ("“", "'"), ("”", "'"), ('"', "'"),
                 ("′", "'"), ("−", "-"), ("–", "-"), ("—", "-")):
        s = s.replace(a, b)
    s = re.sub(r"<!--.*?-->", " ", s, flags=re.S)
    s = re.sub(r"\[\[([^\]|]+\|)?([^\]]+)\]\]", r"\2", s)
    s = re.sub(r"[`*_\[\]]", "", s)
    s = re.sub(r"(?<=[A-Za-z.,)])\s+\d{1,3}(?:[,–-]\d{1,3})*(?=[\s,.])", " ", s)  # citation numbers
    return re.sub(r"\s+", " ", s).lower().strip()


def _page_chunks(w, slug):
    """fulltext.md of a source split at its page markers: (normalized text, [(start, end, page)])."""
    cache = w.__dict__.setdefault("_page_chunks", {})
    if slug not in cache:
        cache[slug] = None
        full = w.extract / slug / "fulltext.md" if w.extract else None
        if full and full.is_file():
            parts = re.split(r"<!--\s*page\s+(\d+)[^>]*-->", full.read_text(encoding="utf-8-sig"))
            spans, text, page = [], "", None
            for i, part in enumerate(parts):
                if i % 2:
                    page = int(part)
                    continue
                n = _norm_text(part)
                if n:
                    if text:
                        text += " "
                    spans.append((len(text), len(text) + len(n), page))
                    text += n
            cache[slug] = (text, spans)
    return cache[slug]


def check_locators(w):
    """A quotation followed by a page locator is found on that page of its source's fulltext.md, judged
    by the page markers (wiki-page-format section 7.3). Quotations not found in fulltext.md (tables,
    figures, misquotations) are left to tools/extraction_check.py."""
    if not w.extract:
        return []
    out = []
    for k, f in w.fm.items():
        if not f or f.get("type") not in ("entity", "source"):
            continue
        # Pages are hard-wrapped, so most quotations and their citations span a line break: scanning
        # the raw text sees only the minority that fit on one line (58% were invisible before this).
        body = re.sub(r"\s+", " ", w.text[k][f["_end"]:])
        own = [k] if f.get("type") == "source" else as_list(f.get("sources"))
        for m in re.finditer(r'"([^"]{25,600})"', body):
            q = m.group(1)
            if q != q.strip() or q[0] in ",.;:)" or len(re.findall(r"[a-z]{3,}", q)) < 4:
                continue
            after = body[m.end():m.end() + 260]
            # the citation must follow the quotation directly ("…" (§3, p. 5)); a gap holding its own
            # clause or locator ("…", while §5.2 (p. 14) …) belongs to another claim
            cm = re.match(r'([^"(]{0,60}?)\(([^()]*(?:\([^()]*\)[^()]*)*)\)', after)
            if not cm or not re.search(r"\bpp?\.\s*\d", cm.group(2)):
                continue
            if re.search(r"[.;§]|\b(while|whereas|but|and|or|than|versus|vs)\b", cm.group(1)):
                continue
            cite = cm.group(2)
            if re.search(r"\b(Table|Fig|Figs)\.?\s*\d|reference list|ref\.", cite):
                continue                                   # table, figure or reference-list locator
            slugs = [t for t, _ in links(cite) if t in w.sources]
            if not slugs:
                heads = [h for h in re.finditer(r"^#{2,4} .*\[\[([^\]|#]+)", body[:m.start()], re.M)
                         if h.group(1) in w.sources]
                slugs = [heads[-1].group(1)] if heads else (own if len(own) == 1 else [])
            if len(slugs) != 1:
                continue
            chunks = _page_chunks(w, slugs[0])
            if not chunks:
                continue
            text, spans = chunks
            cited = set()
            for run in re.findall(r"\bpp?\.\s*(\d+(?:\s*(?:,|and|[–-])\s*\d+)*)", cite):
                for a, b in re.findall(r"(\d+)(?:\s*[–-]\s*(\d+))?", run):   # "pp. 3, 7", "pp. 10-12"
                    cited.update(range(int(a), int(b or a) + 1))
            frags = [x for x in (_norm_text(p) for p in re.split(r"\[[^\]]*\]", q)) if len(x) >= 12]
            if not frags:
                continue
            found = []
            pos = text.find(frags[0])
            while pos != -1:
                end = pos + len(frags[0])
                found.append({p for s, e, p in spans if s < end and e > pos})
                pos = text.find(frags[0], pos + 1)
            if not found:
                continue                                   # not in fulltext.md: extraction_check's job
            if not any(pages & cited for pages in found):
                where = sorted(set().union(*found))
                out.append(f"{k}: quotation \"{q[:60]}…\" cited to p. {', '.join(map(str, sorted(cited)))} "
                           f"of {slugs[0]} but found on p. {', '.join(map(str, where))}")
    return out


# name: (function, severity)
CHECKS = {
    "structure": (check_structure, "error"),
    "duplicate-filename": (check_duplicate_filename, "error"),
    "empty-page": (check_empty_page, "error"),
    "raw": (check_raw, "error"),
    "frontmatter": (check_frontmatter, "error"),
    "fields": (check_fields, "error"),
    "extracted": (check_extracted, "error"),
    "quant": (check_quant, "error"),
    "sources-mismatch": (check_sources_mismatch, "error"),
    "broken-link": (check_broken_link, "error"),
    "broken-anchor": (check_broken_anchor, "error"),
    "orphan": (check_orphan, "error"),
    "dup-alias": (check_dup_alias, "error"),
    "index": (check_index, "error"),
    "log": (check_log, "error"),
    "people": (check_people, "error"),
    "stale": (check_stale, "warning"),
    "image-coverage": (check_image_coverage, "warning"),
    "uncited": (check_uncited, "warning"),
    "units": (check_units, "warning"),
    "extracted-orphan": (check_extracted_orphan, "warning"),
    "profile-sources": (check_profile_sources, "warning"),
    "locators": (check_locators, "warning"),
    "derived": (check_derived, "warning"),
    "counts": (check_counts, "error"),
    "source-count": (check_source_count, "error"),
    "rationale-values": (check_rationale_values, "warning"),
    "register-upkeep": (check_register_upkeep, "warning"),
    "organism-column": (check_organism_column, "warning"),
    "gaps-coverage": (check_gaps_coverage, "warning"),
}

# Checks that exist but do not run by default, because their false-positive rate is high enough that
# including them trains a reader to skip the whole warning category. Run one deliberately with
# `--only <name>` when its specific question is being asked. Retired from the default set, with the
# user's approval, on 2026-10-26:
#   units  219-220 findings on four consecutive full-wiki lints with no true positive among them, and
#          more than half of all warning volume. It cannot distinguish a measured magnitude missing
#          its unit from a number that correctly has none (a GRAS notice or reference number, a
#          patent, a count, a ratio, a model version, a page range), because that needs to know what
#          the number refers to. Quantitative tables, where units are mandatory, are covered by
#          `quant`, which is exact.
OPT_IN = {"units"}


def main():
    ap = argparse.ArgumentParser(description="Lint an LLM wiki against CLAUDE.md.")
    ap.add_argument("--root", default=pathlib.Path(__file__).resolve().parent.parent,
                    help="project folder containing CLAUDE.md, raw/ and wiki/ (default: parent of tools/)")
    ap.add_argument("--summary", action="store_true", help="print counts only")
    ap.add_argument("--only", help="comma-separated check names to run")
    ap.add_argument("--strict", action="store_true", help="exit 1 on warnings as well as errors")
    args = ap.parse_args()

    w = Wiki(args.root)
    selected = args.only.split(",") if args.only else [c for c in CHECKS if c not in OPT_IN]
    unknown = [c for c in selected if c not in CHECKS]
    if unknown:
        sys.exit(f"unknown check(s): {unknown}. Available: {', '.join(CHECKS)}")

    n_ent = sum(1 for f in w.fm.values() if f and f.get("type") == "entity")
    print(f"Wiki lint: {w.root}")
    print(f"pages={len(w.pages)}  sources={len(w.sources)}  entities={n_ent}  "
          f"categories={sorted(w.config['categories'])}  people_policy={w.config['people_policy']}  "
          f"extraction={w.config['extraction_dir'] or 'off'}\n")

    errors = warnings = 0
    for name in selected:
        fn, severity = CHECKS[name]
        found = fn(w)
        mark = "OK  " if not found else ("FAIL" if severity == "error" else "WARN")
        print(f"[{mark}] {name:<17} {len(found):>3}  ({severity})")
        if found and not args.summary:
            for msg in found:
                print(f"         - {msg}")
        if severity == "error":
            errors += len(found)
        else:
            warnings += len(found)

    print(f"\n{errors} error(s), {warnings} warning(s).")
    sys.exit(1 if errors or (args.strict and warnings) else 0)


if __name__ == "__main__":
    main()
