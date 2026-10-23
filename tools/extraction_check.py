#!/usr/bin/env python3
"""extraction_check.py - verify an extraction folder against its PDF and against the pages that cite it.

Read-only. It never writes to raw/, to wiki/ or anywhere else; it only reads and reports.

Run it at the end of extraction (CLAUDE.md section 8.1 step 1), before writing any page, and again
after a re-extraction:

    python tools/extraction_check.py                 # every source in wiki/extracted/
    python tools/extraction_check.py <slug> [<slug>] # named sources only
    python tools/extraction_check.py --only hyphens,quotes   # or --only=hyphens,quotes

This complements tools/lint.py, which counts elements (pages, figures, tables, references) but cannot
see inside the text. The checks here catch the three ways a faithful-looking extraction silently
diverges from the printed page:

  hyphens    A word broken across a line ends in a hyphen. Closing that hyphen up is right for a word
             split ("reconstruc-tion"), and wrong for a compound that happens to break there
             ("cell-type-specific"). Each case is decided against the article's OWN unbroken
             occurrences elsewhere in the same PDF - not against a second extraction tool, which
             makes the same mistake on the same words.
  paragraphs A sentence that runs across a column or page break must be joined, with the page break
             marked inline, or it is left hanging and no quotation spanning it can ever be verified.
  quotes     Every quotation on every wiki page citing the source must occur in the extraction of
             one of the sources that page cites (its `sources` list). A page citing several sources
             is reported once, under the first of its sources being checked, so a quotation drawn
             from another cited source is not a false alarm.
  drafts     A folder built by tools/extract.py is a draft until every 'TODO(extract)' marker is
             resolved and every unmapped glyph (U+FFFD) in fulltext.md is restored; each remaining one
             is an error, as is a leftover _work/ folder.

Findings are errors ([!]) or warnings ([?]). Warnings need a human decision and are listed in full so
they can be inspected one by one; the audit should record what was decided. Exit status is 1 if any
error was found, else 0.

PDF reading needs PyMuPDF. Without it the hyphen check is skipped and the rest still runs:
    C:/Users/Tanglab/.wiki-tools/venv/Scripts/python.exe tools/extraction_check.py
"""
from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path

try:                                     # findings quote the source, which is rarely pure ASCII
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):     # pragma: no cover - very old or redirected stdout
    pass

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "raw"
EXTRACTED = ROOT / "wiki" / "extracted"
PAGE_DIRS = [ROOT / "wiki" / "entities", ROOT / "wiki" / "sources"]

ALL_CHECKS = ("hyphens", "paragraphs", "quotes", "artifacts", "drafts")

# Lines that are not running prose, so they are not expected to end in a full stop.
NON_PROSE_PREFIX = ("#", "|", ">", "\u2192", "(extracted", "*", "<", "- ", "[", "**", "!", "```")


# --------------------------------------------------------------------------- helpers

def read(p: Path) -> str:
    return p.read_text(encoding="utf-8-sig", errors="replace")


def raw_file_of(slug: str) -> str | None:
    """The raw filename this extraction declares in audit.md frontmatter."""
    audit = EXTRACTED / slug / "audit.md"
    if not audit.is_file():
        return None
    m = re.search(r'^raw_file:\s*"?([^"\n]+)"?\s*$', read(audit), re.M)
    return m.group(1).strip() if m else None


def body_of(text: str) -> str:
    """fulltext.md without its HTML comments (page markers, provenance notes, the header)."""
    return re.sub(r"<!--.*?-->", " ", text, flags=re.S)


def norm(s: str) -> str:
    """Normalize for comparison: typography, wikilinks, markdown emphasis, whitespace, case."""
    s = unicodedata.normalize("NFKD", s)
    for a, b in (("\u2019", "'"), ("\u2018", "'"), ("\u201c", '"'), ("\u201d", '"'),
                 ("\u2032", "'"), ("\u2212", "-"), ("\u2013", "-"), ("\u2014", "-")):
        s = s.replace(a, b)
    s = re.sub(r"<!--.*?-->", " ", s, flags=re.S)
    s = re.sub(r"\[\[([^\]|]+\|)?([^\]]+)\]\]", r"\2", s)       # [[slug|text]] -> text
    s = re.sub(r"[`*_\[\]]", "", s)
    return re.sub(r"\s+", " ", s).lower().strip()


def drop_ref_markers(s: str) -> str:
    """Drop superscript citation numbers that a text layer leaves inline ('advance. 206 Building')."""
    s = re.sub(r"(?<=[A-Za-z.,)])\s+\d{1,3}(?:[,\u2013-]\d{1,3})*(?=[\s,.])", " ", s)
    return re.sub(r"\s+", " ", s)


def paragraphs(text: str) -> list[str]:
    """Running-prose paragraphs of fulltext.md, with wrapped lines joined."""
    out, cur = [], []
    for line in body_of(text).split("\n"):
        s = line.strip()
        if not s or s.startswith(NON_PROSE_PREFIX):
            if cur:
                out.append(" ".join(cur))
                cur = []
            continue
        cur.append(s)
    if cur:
        out.append(" ".join(cur))
    return out


def ends_sentence(p: str) -> bool:
    return bool(re.search(r"[.?!:;\"\u201d\u2019)\]][\s\d,\u2013]*$", p))


# --------------------------------------------------------------------------- checks

def check_hyphens(slug: str, raw_name: str, full: str) -> tuple[list[str], list[str]]:
    """Decide every line-break hyphen in the PDF against the PDF's own unbroken occurrences."""
    try:
        import pymupdf  # type: ignore
    except ImportError:
        try:
            import fitz as pymupdf  # type: ignore
        except ImportError:
            return [], ["hyphens: skipped (PyMuPDF not available in this interpreter)"]

    pdf = RAW / raw_name
    if not pdf.is_file():
        return [f"hyphens: raw file not found: raw/{raw_name}"], []

    doc = pymupdf.open(pdf)
    lines: list[str] = []
    joins: list[tuple[int, str, str, str, str]] = []   # page, left, right, words before, words after
    for pno, page in enumerate(doc, 1):
        for block in page.get_text("blocks", sort=False):
            ls = [l.strip() for l in block[4].split("\n") if l.strip()]
            lines += ls
            for a, b in zip(ls, ls[1:]):
                m = re.search(r"([A-Za-z][A-Za-z\u2010-]*)-$", a)
                m2 = re.match(r"([A-Za-z][A-Za-z\u2010-]*)", b) if m else None
                if m and m2 and m2.group(1)[:1].islower():
                    before = " ".join(a[:m.start()].split()[-3:])
                    after = " ".join(b[m2.end():].split()[:3])
                    joins.append((pno, m.group(1), m2.group(1), before, after))
    doc.close()

    # Line boundaries become pilcrows, so no occurrence can be created by the break itself.
    intact = " \u00b6 ".join(lines).lower()
    low = body_of(full).lower()

    def count(hay: str, word: str) -> int:
        return len(re.findall(r"(?<![a-z-])" + re.escape(word) + r"(?![a-z-])", hay))

    norm_ft = norm(body_of(full))

    def chosen_at(glued: str, hyph: str, before: str, after: str) -> str:
        """Which form the extraction used AT THIS BREAK, located by its surrounding words."""
        anchors = [a for a in (norm(before), norm(after)) if a]
        for form, name in ((glued, "glued"), (hyph, "hyphen")):
            for anchor in anchors:
                pat = (re.escape(anchor) + r"[\s\W]{0,3}" + re.escape(form) if anchor == norm(before)
                       else re.escape(form) + r"[\s\W]{0,3}" + re.escape(anchor))
                if re.search(pat, norm_ft):
                    return name
        # fall back to document-wide counts when the surrounding words cannot be located
        ft_g, ft_h = count(low, glued), count(low, hyph)
        return ("glued" if ft_g and not ft_h else "hyphen" if ft_h and not ft_g else
                "both forms" if ft_g and ft_h else "absent")

    errors, warnings, undecided = [], [], []
    for pno, a, b, before, after in joins:
        glued, hyph = (a + b).lower(), (a + "-" + b).lower()
        pdf_g, pdf_h = count(intact, glued), count(intact, hyph)
        chose = chosen_at(glued, hyph, before, after)
        if pdf_h and not pdf_g:                      # the article writes it hyphenated elsewhere
            if chose == "glued":
                errors.append(f"hyphens: p.{pno} printed '{hyph}' ({pdf_h}x unbroken in the PDF) "
                              f"but fulltext.md has '{glued}' (…{before} {glued} {after}…)")
        elif pdf_g and not pdf_h:                    # the article writes it as one word elsewhere
            if chose == "hyphen":
                errors.append(f"hyphens: p.{pno} printed '{glued}' ({pdf_g}x unbroken in the PDF) "
                              f"but fulltext.md has '{hyph}' (…{before} {hyph} {after}…)")
        else:
            undecided.append(f"    p.{pno:>4}  {hyph:<34} extraction chose: {chose}")
    if undecided:
        warnings.append(f"hyphens: {len(undecided)} of {len(joins)} line-break hyphens cannot be "
                        f"decided from the PDF; inspect each and record the decisions in audit.md")
        warnings += undecided
    return errors, warnings


def check_paragraphs(slug: str, full: str) -> tuple[list[str], list[str]]:
    """A body paragraph ending mid-sentence means a column or page break was not joined."""
    bad = [p for p in paragraphs(full) if len(p.split()) > 8 and not ends_sentence(p)]
    if not bad:
        return [], []
    warnings = [f"paragraphs: {len(bad)} paragraph(s) end mid-sentence. Join each one across the "
                f"break, marking it inline as '<!-- page N continues this paragraph | read_via: "
                f"... -->', unless it is front matter printed without punctuation (an author list, "
                f"an affiliation, a 'Cite This' line):"]
    warnings += [f"    ...{p[-90:]}" for p in bad]
    return [], warnings


def check_artifacts(slug: str, full: str) -> tuple[list[str], list[str]]:
    """Leftovers of a line break that was neither joined nor closed up."""
    errors = []
    body = body_of(full)
    # a word may end in a digit ("XPR2- presignal", "αs1- casein"); suspended hyphens are skipped below
    for m in re.finditer(r"[A-Za-z0-9]*[A-Za-z][A-Za-z0-9]*- [a-z][A-Za-z]{2,}", body):
        s = m.group(0)
        if re.match(r"^(and|or|to|of)\b", s.split("- ")[1]):   # suspended hyphen: "genome- and ..."
            continue
        errors.append(f"artifacts: dangling line-break hyphen '{s}' - close it up to the printed "
                      f"compound, or join the word")
    # A prime binds to its digit, so "5 \u2032 UTR" is a text-layer artifact for "5\u2032 UTR".
    # Note that "60 \u00b0C" is NOT an artifact: SI puts a space between the number and \u00b0C.
    n = len(re.findall(r"\d \u2032", body))
    if n:
        errors.append(f"artifacts: {n}x spaced prime, e.g. '5 \u2032 UTR' for '5\u2032 UTR' "
                      f"(a text-layer artifact, not the printed form)")
    return errors, []


_EXTRACTIONS: dict[str, tuple[str, str]] = {}


def extraction_of(slug: str) -> tuple[str, str]:
    """Normalized text of a source's whole extraction folder, with and without citation markers."""
    if slug not in _EXTRACTIONS:
        d = EXTRACTED / slug
        text = "".join(read(f) for f in sorted(d.rglob("*")) if f.suffix in (".md", ".csv")) \
            if d.is_dir() else ""
        src = norm(text).replace('"', "'")
        _EXTRACTIONS[slug] = (src, drop_ref_markers(src))
    return _EXTRACTIONS[slug]


def page_sources(text: str) -> list[str]:
    """The slugs in a page's `sources` frontmatter list, in order."""
    m = re.search(r"^sources:\s*\[([^\]]*)\]", text, re.M)
    return [s.strip() for s in m.group(1).split(",") if s.strip()] if m else []


def check_quotes(slug: str, selected: list[str]) -> tuple[list[str], list[str]]:
    """Every quotation on a page citing this source must occur in the extraction of a source the
    page cites. Each page is checked once, under the first of its sources among `selected`."""
    errors, warnings, checked = [], [], 0
    for d in PAGE_DIRS:
        for p in sorted(d.glob("*.md")):
            text = read(p)
            if slug not in text:
                continue
            cited = [s for s in page_sources(text) if (EXTRACTED / s).is_dir()] or [slug]
            if slug not in cited:
                cited.append(slug)
            owner = next((s for s in cited if s in selected), slug)
            if owner != slug:
                continue                                        # reported under another source
            pool = [extraction_of(s) for s in cited]
            # frontmatter holds titles and aliases in quotes, which are not quotations
            body = re.sub(r"\A---.*?^---", "", text, flags=re.S | re.M)
            for q in re.findall(r'"([^"\n]{30,400})"', body):
                if q != q.strip() or q[0] in ",.;:)":           # text between two quotations
                    continue
                if "\u2026" in q or "..." in q:                 # elided quotation
                    continue
                if len(q.split()) < 4 or len(re.findall(r"[a-z]{3,}", q)) < 3:
                    continue                                    # not running prose
                checked += 1
                # An editorial insertion ("[is]", "[sic]") splits the quotation into fragments that
                # must each occur. A quotation nested inside a quotation is written with single
                # quotes on the page.
                q2 = re.sub(r"\[\[([^\]|]+\|)?([^\]]+)\]\]", r"\2", q)
                parts = [norm(f).replace('"', "'") for f in re.split(r"\[[^\]]*\]", q2)]
                parts = [f for f in parts if len(f) >= 8] or [norm(q2).replace('"', "'")]
                if any(all(f in src or drop_ref_markers(f) in src_norefs for f in parts)
                       for src, src_norefs in pool):
                    continue
                warnings.append(f"    {p.name}: \"{q[:100]}\"")
    if warnings:
        warnings.insert(0, f"quotes: {len(warnings)} of {checked} quotation(s) on pages first citing "
                           f"this source were not found verbatim in the extraction of any source the "
                           f"page cites. Inspect each: a real mismatch is a misquotation or an "
                           f"extraction defect; a common false positive is a hypothetical wording or "
                           f"a term written in quotation marks that is not a quotation")
    return errors, warnings


def check_drafts(slug: str, full: str) -> tuple[list[str], list[str]]:
    """Unfinished work left by tools/extract.py: TODO(extract) markers, unmapped glyphs, _work/."""
    errors = []
    d = EXTRACTED / slug
    for f in sorted(d.rglob("*.md")):
        n = read(f).count("TODO(extract)")
        if n:
            errors.append(f"drafts: {f.relative_to(d).as_posix()} still has {n} TODO(extract) marker(s)")
    n = full.count("�")
    if n:
        errors.append(f"drafts: fulltext.md has {n} unmapped glyph(s) (U+FFFD); identify each against a "
                      f"400 dpi render and restore it")
    if (d / "_work").exists():
        errors.append("drafts: _work/ was copied into the extraction folder; it belongs in the scratchpad")
    return errors, []


# --------------------------------------------------------------------------- main

def check_source(slug: str, only: set[str], selected: list[str]) -> tuple[int, int]:
    d = EXTRACTED / slug
    full_path = d / "fulltext.md"
    if not full_path.is_file():
        print(f"\n{slug}\n  [!] no fulltext.md in wiki/extracted/{slug}/")
        return 1, 0
    full = read(full_path)
    raw_name = raw_file_of(slug)

    errors: list[str] = []
    warnings: list[str] = []
    if "hyphens" in only:
        if raw_name:
            e, w = check_hyphens(slug, raw_name, full)
        else:
            e, w = [], ["hyphens: skipped (audit.md has no raw_file field)"]
        errors += e
        warnings += w
    if "paragraphs" in only:
        e, w = check_paragraphs(slug, full)
        errors += e
        warnings += w
    if "artifacts" in only:
        e, w = check_artifacts(slug, full)
        errors += e
        warnings += w
    if "quotes" in only:
        e, w = check_quotes(slug, selected)
        errors += e
        warnings += w
    if "drafts" in only:
        e, w = check_drafts(slug, full)
        errors += e
        warnings += w

    print(f"\n{slug}  ({raw_name or 'raw file unknown'})")
    if not errors and not warnings:
        print("  OK")
    for line in errors:
        print(f"  [!] {line}" if not line.startswith("    ") else line)
    for line in warnings:
        print(f"  [?] {line}" if not line.startswith("    ") else line)
    return len(errors), len([w for w in warnings if not w.startswith("    ")])


def main(argv: list[str]) -> int:
    only = set(ALL_CHECKS)
    slugs: list[str] = []
    args = list(argv)
    while args:
        arg = args.pop(0)
        if arg == "--only" or arg.startswith("--only="):
            if "=" in arg:
                value = arg.split("=", 1)[1]
            else:                                   # "--only hyphens,quotes"
                value = args.pop(0) if args else ""
            only = {c.strip() for c in value.split(",") if c.strip() in ALL_CHECKS}
        elif arg.startswith("-"):
            print(__doc__)
            return 0
        else:
            slugs.append(arg)
    if not only:
        print(f"--only takes a comma-separated list of: {', '.join(ALL_CHECKS)}")
        return 2
    if not EXTRACTED.is_dir():
        print(f"no extraction directory at {EXTRACTED}")
        return 2
    if not slugs:
        slugs = sorted(p.name for p in EXTRACTED.iterdir() if p.is_dir())

    print(f"Extraction check: {ROOT}")
    print(f"sources={len(slugs)}  checks={','.join(sorted(only))}")
    errors = warnings = 0
    for slug in slugs:
        e, w = check_source(slug, only, slugs)
        errors += e
        warnings += w
    print(f"\n{errors} error(s), {warnings} warning group(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
