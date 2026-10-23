#!/usr/bin/env python3
"""extract.py - build a DRAFT extraction folder for one PDF source (wiki-ingest section 8.1.1-8.1.4).

Read-only towards the project: it reads raw/<file> and writes ONLY into --out, which must lie outside
raw/ and outside wiki/ (use the scratchpad, CLAUDE.md section 3). After the manual steps below, the
finished folder is copied into wiki/extracted/<slug>/.

    <TOOLS_ENV python> tools/extract.py "<raw filename>" <slug> --out <scratchpad dir>
        [--no-docling] [--no-ocr] [--dpi 200] [--hi-dpi 300]

What it does mechanically (the same way for every source):
  - page profile: true page count, characters, fonts, images, drawings, rotated text, flags (section 8.1.2)
  - fulltext.md from the PDF text layer (PyMuPDF): page markers with read_via, multi-column reading order,
    running headers/footers and margin stamps removed (listed in the audit), ligatures expanded, the
    text-layer spacing artefacts "word ," and "( x )" closed up, line-break hyphens decided by the
    document's own unbroken occurrences (section 8.1.4), paragraphs joined across column and page breaks
    with '<!-- page N continues this paragraph | read_via: text-layer -->', headings from the PDF outline
    (or font size), captions as '> **Fig. N.** ...', references one per line
  - OCR (RapidOCR) of text-poor pages, inserted with '<!-- read_via: ocr -->' (must be verified visually)
  - every embedded raster exported losslessly, and every flagged page rendered at --dpi and --hi-dpi,
    into _work/ for the image protocol
  - tables: Docling table structure exported to tables/table-<n>.csv + .md, matched to captions by page
  - Docling cross-check of the text layer, per page (words found by one tool and not the other)
  - figures/fig-<n>.md stubs (caption, page, candidate image), equations.md, gaps.md and an audit.md
    with the frontmatter counts lint reads

What it cannot do, and marks with 'TODO(extract)' (tools/extraction_check.py reports every remaining
marker as an error, so an unfinished draft cannot pass):
  - read figures (panels, labels, labelled values) and choose the figure image
  - verify table structure and cells against a render; transcribe image-only tables
  - decide line-break hyphens the document cannot settle; verify OCR text; restore unmapped glyphs
    (left as U+FFFD, which the checker also reports)
  - check headings the outline has but the layout did not show (run-in headings), equations, captions

Exit status 0 on success, 2 on a setup problem.
"""
from __future__ import annotations

import argparse
import collections
import datetime
import json
import re
import shutil
import statistics
import sys
import unicodedata
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

try:
    import pymupdf
except ImportError:                                           # pragma: no cover
    sys.exit("extract.py needs PyMuPDF: run it with the TOOLS_ENV python (CLAUDE.md section 0)")

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "raw"
TODO = "TODO(extract)"
LIGATURES = {"\ufb00": "ff", "\ufb01": "fi", "\ufb02": "fl", "\ufb03": "ffi", "\ufb04": "ffl",
             "\ufb05": "st", "\ufb06": "st"}
SENTENCE_END = re.compile(r"""([.!?:;]["'\u201d\u2019)\]]*|[.!?]\s*\d[\d,\u2013\u2212-]*)\s*$""")
CAPTION = re.compile(r"^(Fig\.|Figure|FIGURE|Fig|Table|TABLE|Scheme|Box)\s*([A-Z]?\d+[a-z]?)\s*[.:|\u2014\u2013-]?\s*")
REF_HEAD = re.compile(r"^\s*(#+\s*)?([^\w\s]\s*)?(References|REFERENCES|Bibliography|BIBLIOGRAPHY|Literature Cited|LITERATURE CITED|References and Notes|REFERENCES AND NOTES)\s*$")
FIG_MENTION = re.compile(r"\b(?:Fig(?:ure)?s?\.?)\s*(\d+)", re.I)
TAB_MENTION = re.compile(r"\bTables?\s*(\d+)", re.I)
SUSPENDED = re.compile(r"^(and|or|to|as well as|nor)\b")
CAPTION_LINE = re.compile(r"(?m)^> \*\*(Fig\.|Figure|FIGURE|Fig|Table|TABLE|Scheme|Box) ([A-Z]?\d+[a-z]?)\.\*\* (.*)$")


def kind_of(printed: str) -> str:
    """'Fig.', 'Figure', 'FIGURE' -> 'Fig'; 'TABLE' -> 'Table'."""
    p = printed.rstrip(".").lower()
    return {"fig": "Fig", "figure": "Fig", "table": "Table", "scheme": "Scheme", "box": "Box"}.get(p, printed)


# --------------------------------------------------------------------------- helpers

def clean(s: str) -> str:
    for a, b in LIGATURES.items():
        s = s.replace(a, b)
    s = s.replace("\u200b", "")                                # zero-width space
    # a soft hyphen marks a discretionary word break: at a line end it is a line-break hyphen
    # (decided like any other), elsewhere it is invisible
    s = re.sub("\u00ad(?=\\s*$)", "-", s)
    return s.replace("\u00ad", "")


def spaced_text(rawline) -> str:
    """Rebuild a line from its characters, inserting a space wherever the gap between two glyphs is wider
    than a letter gap. Used only for lines whose text layer lost its inter-word spaces."""
    out, prev = [], None
    for span in rawline["spans"]:
        size = span["size"] or 10
        for ch in span["chars"]:
            c = ch["c"]
            if prev is not None and c != " " and prev["c"] != " ":
                if ch["bbox"][0] - prev["bbox"][2] > 0.17 * size:
                    out.append(" ")
            out.append(c)
            prev = ch
    return "".join(out)


def norm_line(s: str) -> str:
    """Key for recognising running headers/footers: digits and spacing ignored."""
    return re.sub(r"\s+", " ", re.sub(r"\d+", "#", s)).strip().lower()


def words_of(s: str) -> list[str]:
    return re.findall(r"[A-Za-z\u00C0-\u024F\u0370-\u03FF]+(?:-[A-Za-z\u00C0-\u024F\u0370-\u03FF]+)*", s)


class Line:
    __slots__ = ("text", "bbox", "size", "bold", "horizontal", "page")

    def __init__(self, text, bbox, size, bold, horizontal, page):
        self.text, self.bbox, self.size, self.bold, self.horizontal, self.page = \
            text, bbox, size, bold, horizontal, page


class Block:
    __slots__ = ("lines", "bbox", "page", "kind", "text", "level")

    def __init__(self, lines, page):
        self.lines, self.page = lines, page
        xs0 = [l.bbox[0] for l in lines]; ys0 = [l.bbox[1] for l in lines]
        xs1 = [l.bbox[2] for l in lines]; ys1 = [l.bbox[3] for l in lines]
        self.bbox = (min(xs0), min(ys0), max(xs1), max(ys1))
        self.kind, self.text, self.level = "para", "", 0

    @property
    def size(self):
        return statistics.median(l.size for l in self.lines)

    @property
    def bold(self):
        return sum(l.bold for l in self.lines) >= len(self.lines) / 2


# --------------------------------------------------------------------------- page reading

def read_pages(doc):
    """Blocks and lines of every page, plus the page profile (section 8.1.2)."""
    pages, profile = [], []
    for pno, page in enumerate(doc, start=1):
        d = page.get_text("rawdict")
        W, H = page.rect.width, page.rect.height
        blocks, rotated_chars, respaced = [], 0, 0
        for b in d["blocks"]:
            if b.get("type") != 0:
                continue
            lines = []
            for l in b["lines"]:
                text = "".join(c["c"] for s in l["spans"] for c in s["chars"])
                if re.search(r"[A-Za-z]{22,}", text):            # inter-word spaces lost
                    fixed = spaced_text(l)
                    if fixed != text:
                        text, respaced = fixed, respaced + 1
                text = clean(text)
                if not text.strip():
                    continue
                spans = [s for s in l["spans"] if "".join(c["c"] for c in s["chars"]).strip()]
                size = statistics.median(s["size"] for s in spans) if spans else 0
                bold = any("bold" in s["font"].lower() or s["flags"] & 16 for s in spans)
                horizontal = abs(l["dir"][1]) < 0.05 and l["dir"][0] > 0
                if not horizontal:
                    rotated_chars += len(text)
                lines.append(Line(text, l["bbox"], size, bold, horizontal, pno))
            if lines:
                blocks.append(Block(lines, pno))
        text_chars = sum(len(l.text) for b in blocks for l in b.lines)
        images = page.get_images(full=True)
        try:
            drawings = len(page.get_drawings())
        except Exception:                                      # pragma: no cover
            drawings = -1
        fonts = len(page.get_fonts())
        profile.append({"page": pno, "chars": text_chars, "images": len(images), "drawings": drawings,
                        "fonts": fonts, "rotated_chars": rotated_chars, "respaced": respaced,
                        "width": W, "height": H})
        pages.append(blocks)
    return pages, profile


def running_lines(pages, profile, min_share=0.4):
    """Lines repeated near the top or bottom edge of many pages, or vertical margin stamps."""
    n = len(pages)
    counts = collections.Counter()
    for blocks, prof in zip(pages, profile):
        H = prof["height"]
        seen = set()
        for b in blocks:
            for l in b.lines:
                y0, y1 = l.bbox[1], l.bbox[3]
                if l.horizontal and (y1 < H * 0.09 or y0 > H * 0.92):
                    seen.add(norm_line(l.text))
        counts.update(seen)
    need = max(3, int(n * min_share)) if n >= 4 else n + 1
    return {k for k, c in counts.items() if c >= need and k}


def is_margin_stamp(line: Line, prof) -> bool:
    W = prof["width"]
    return (not line.horizontal) and (line.bbox[2] < W * 0.07 or line.bbox[0] > W * 0.93)


def order_blocks(blocks, W):
    """Reading order for one- and multi-column pages: the page is cut into horizontal bands at
    full-width blocks; within a band, left column top-to-bottom, then right column."""
    mid = W / 2
    def full_width(b):
        x0, _, x1, _ = b.bbox
        return x0 < mid - W * 0.08 and x1 > mid + W * 0.08
    fw = sorted([b for b in blocks if full_width(b)], key=lambda b: b.bbox[1])
    cols = [b for b in blocks if not full_width(b)]
    out, prev_y = [], -1e9
    cuts = [b.bbox[1] for b in fw] + [1e9]
    fw_iter = iter(fw)
    for cut in cuts:
        band = [b for b in cols if prev_y <= b.bbox[1] < cut]
        left = sorted([b for b in band if (b.bbox[0] + b.bbox[2]) / 2 < mid], key=lambda b: b.bbox[1])
        right = sorted([b for b in band if (b.bbox[0] + b.bbox[2]) / 2 >= mid], key=lambda b: b.bbox[1])
        out += left + right
        nb = next(fw_iter, None)
        if nb is not None:
            out.append(nb)
            prev_y = nb.bbox[1]
    return out


# --------------------------------------------------------------------------- hyphenation

class Hyphens:
    """Decide line-break hyphens from the document's own unbroken occurrences (section 8.1.4)."""

    def __init__(self, pages):
        self.joined = collections.Counter()
        self.hyph = collections.Counter()
        for blocks in pages:
            for b in blocks:
                for l in b.lines:
                    for w in words_of(l.text[:-1] if l.text.rstrip().endswith("-") else l.text):
                        lw = w.lower()
                        if "-" in lw:
                            self.hyph[lw] += 1
                            self.joined[lw.replace("-", "")] += 0
                        else:
                            self.joined[lw] += 1
        self.decisions = []                                   # (page, form, chose, evidence)

    def join(self, left: str, right: str, page: int) -> str:
        """left ends with '-' (line end); right is the next line's text."""
        m1 = re.search(r"([A-Za-z\u00C0-\u024F\u0370-\u03FF0-9]+)-$", left)
        m2 = re.match(r"([A-Za-z\u00C0-\u024F\u0370-\u03FF]+)", right)
        if not m1 or SUSPENDED.match(right):
            return left + " " + right                       # suspended hyphen or not a word break
        a = m1.group(1)
        if not m2:
            return left + right                              # e.g. "3-" + "fold"? digits handled below
        b = m2.group(1)
        if a[-1].isdigit() or right[:1].isdigit():
            self.decisions.append((page, f"{a}-{b}", "kept hyphen (digit)", "rule"))
            return left + right
        hy, jo = self.hyph[f"{a}-{b}".lower()], self.joined[(a + b).lower()]
        if hy > jo:
            self.decisions.append((page, f"{a}-{b}", "kept hyphen", f"{hy} hyphenated vs {jo} joined"))
            return left + right
        if jo > hy:
            self.decisions.append((page, f"{a}-{b}", "joined", f"{jo} joined vs {hy} hyphenated"))
            return left[:-1] + right
        if b[:1].isupper():
            self.decisions.append((page, f"{a}-{b}", "kept hyphen (uppercase)", f"{TODO}: decide"))
            return left + right
        self.decisions.append((page, f"{a}-{b}", "joined (no evidence)", f"{TODO}: decide"))
        return left[:-1] + right


# --------------------------------------------------------------------------- references

CONT = "\x00cont\x00"
REF_NUM = re.compile(r"^\s*(?:\[\d{1,4}\]|\(\d{1,4}\)|\d{1,4}[.)](?:\s|$)|\d{1,4}\s+[A-Z])")
REF_AUTHOR = re.compile(r"^[A-ZÀ-ɏ][A-Za-zÀ-ɏ'’ -]{1,40},\s*(?:[A-Z]\.|[A-Z][a-z]+\b)")


def split_references(b: Block, state) -> list[str]:
    """Split a references block into entries, line by line. An entry starts at a line with a number
    ('12.', '[12]', '(12)') or, for author-year lists, at a 'Surname, X.' line after a line that ended an
    entry. A first line that continues the previous block's entry is returned prefixed with CONT."""
    lines = [l.text.strip() for l in b.lines]
    entries, cur = [], None
    for t in lines:
        if state["numbered"]:
            # numbered lists run consecutively; this rejects a continuation line that happens to start
            # with "(2022)." or "12. "
            m = REF_NUM.match(t)
            num = int(re.search(r"\d+", m.group(0)).group(0)) if m else None
            new = num is not None and (state["last"] is None or num == state["last"] + 1)
            if new:
                state["last"] = num
        else:
            if cur is None:
                prev = state.get("prev_entry")
            elif cur.startswith(CONT):                         # tail of the previous block's entry
                prev = (state.get("prev_entry") or "") + " " + cur[len(CONT):]
            else:
                prev = cur
            new = bool(REF_AUTHOR.match(t)) and (
                prev is None or (bool(re.search(r"\b(?:19|20)\d{2}[a-z]?\b", prev)) and
                                 bool(re.search(r"(\.|\d|\)|doi\.org/\S+|https?://\S+)$", prev))))
        if new:
            if cur is not None:
                entries.append(cur)
            cur = t
        elif cur is None:                                      # continues the previous block's entry
            cur = CONT + t
        else:
            if cur.endswith("-") and not cur.endswith(" -") and t[:1].islower():
                cur = cur[:-1] + t
            elif cur.endswith(("/", "-")):                         # DOI or URL broken at a line end
                cur = cur + t
            else:
                cur = cur + " " + t
    if cur is not None:
        entries.append(cur)
        state["prev_entry"] = cur.replace(CONT, "")
    return [re.sub(r"\s+", " ", e) for e in entries]


def reference_style(pages) -> bool:
    """True if the reference list is numbered: decided once, from every line after the heading."""
    seen = hits = 0
    started = False
    for blocks in pages:
        for b in blocks:
            for l in b.lines:
                t = l.text.strip()
                if not l.horizontal:
                    continue
                if not started:
                    started = bool(REF_HEAD.match(t) or re.match(r"^(References|REFERENCES)\s+\[?\(?\d", t))
                    continue
                seen += 1
                hits += bool(REF_NUM.match(t))
    return hits >= 5 and hits >= seen / 10


# --------------------------------------------------------------------------- assembling text

def block_text(b: Block, hy: Hyphens) -> str:
    out = ""
    for l in b.lines:
        t = l.text.strip()
        if not out:
            out = t
        elif out.endswith("-") and not out.endswith(" -"):
            out = hy.join(out, t, l.page)
        else:
            out += " " + t
    return out


def tidy(s: str) -> tuple[str, int]:
    """Close up the text-layer spacing artefacts 'word ,' and '( x )'."""
    n = 0
    for pat, rep in ((r"(\S) ([,.;:](?:\s|$))", r"\1\2"), (r"\( ", "("), (r" \)", ")")):
        s, k = re.subn(pat, rep, s)
        n += k
    s, k = re.subn(r"(\d) \u2032", "\\1\u2032", s)
    return s, n + k


def classify(blocks, toc_titles, body_size):
    """Mark headings, captions and the start of the reference list."""
    for b in blocks:
        t = b.text
        key = re.sub(r"\W+", "", t.lower())
        if CAPTION.match(t) and len(t) > 12:
            b.kind = "caption"
            continue
        hit = next((lvl for title, lvl in toc_titles if key == title or (len(title) > 8 and key.startswith(title)
                    and len(key) - len(title) < 4)), None)
        if hit is not None:
            b.kind, b.level = "heading", hit
            continue
        if REF_HEAD.match(t):
            b.kind, b.level = "heading", 1
            continue
        if not toc_titles and len(t) < 120 and not SENTENCE_END.search(t) and (
                b.size > body_size * 1.15 or (b.bold and re.match(r"^(\d+(\.\d+)*\.?|[A-Z]\.)\s+\S", t))):
            b.kind, b.level = "heading", 2 if b.size > body_size * 1.4 else 3


def build_fulltext(pages, profile, hy, toc, ocr_pages, slug, raw_name):
    run = running_lines(pages, profile)
    removed = collections.Counter()
    sizes = [l.size for blocks in pages for b in blocks for l in b.lines if l.horizontal and l.size]
    body_size = statistics.median(sizes) if sizes else 10
    toc_titles = [(re.sub(r"\W+", "", clean(t).lower()), lvl) for lvl, t, _ in toc]
    found_headings = set()
    out = []
    open_para = None             # (index in out of the open paragraph)
    deferred = []                # captions met while a paragraph was open
    in_refs = False
    refs = []
    refs_state = {"numbered": reference_style(pages), "out_idx": None, "last": None}
    spacing_fixes = 0
    rotated_pages = []
    for pno, (blocks, prof) in enumerate(zip(pages, profile), start=1):
        keep = []
        for b in blocks:
            lines, rotated_caption = [], []
            for l in b.lines:
                if is_margin_stamp(l, prof):
                    removed[l.text.strip()[:80] + " [margin stamp]"] += 1
                    continue
                if l.horizontal and norm_line(l.text) in run:
                    removed[l.text.strip()[:80]] += 1
                    continue
                if not l.horizontal:
                    # rotated table/figure text is not re-typed here, except a sideways caption
                    if rotated_caption or CAPTION.match(l.text.strip()):
                        rotated_caption.append(l)
                    continue
                lines.append(l)
            if rotated_caption:
                rb = Block(rotated_caption, pno)
                rb.kind = "rotated-caption"
                keep.append(rb)
            # "References 1. Smith ..." printed on one line: split the heading off
            for i, l in enumerate(lines):
                m = re.match(r"^\s*(References|REFERENCES|Bibliography)\s+(?=\[?\(?\d{1,4}[.)\]]?\s)", l.text)
                if m:
                    lines[i:i + 1] = [Line(m.group(1), l.bbox, l.size, l.bold, True, pno),
                                      Line(l.text[m.end():], l.bbox, l.size, l.bold, True, pno)]
                    break
            # a heading line (outline title or references heading) becomes its own block; a caption that
            # starts inside a block starts a new block
            cur = []
            for l in lines:
                t = l.text.strip()
                key = re.sub(r"\W+", "", t.lower())
                if REF_HEAD.match(t) or any(key == tt for tt, _ in toc_titles if len(tt) > 2):
                    if cur:
                        keep.append(Block(cur, pno)); cur = []
                    keep.append(Block([l], pno))
                    continue
                if cur and CAPTION.match(t) and len(t) > 12:
                    keep.append(Block(cur, pno)); cur = []
                cur.append(l)
            if cur:
                keep.append(Block(cur, pno))
        if prof["rotated_chars"] > 200:
            rotated_pages.append(pno)
        rotated_caps = [b for b in keep if b.kind == "rotated-caption"]
        ordered = order_blocks([b for b in keep if b.kind != "rotated-caption"], prof["width"])
        for b in ordered + rotated_caps:
            b.text, k = tidy(block_text(b, hy))
            spacing_fixes += k
        classify(ordered, toc_titles, body_size)
        for b in rotated_caps:                                 # sideways captions go after the page text
            b.kind = "caption"
        ordered += rotated_caps
        marker = f"<!-- page {pno} | read_via: {'ocr' if pno in ocr_pages else 'text-layer'} -->"
        out.append(marker)
        if pno in ocr_pages:
            out.append(f"<!-- read_via: ocr --> {TODO}: verify this OCR text against a {300} dpi render")
            out.append(ocr_pages[pno])
            open_para = None
            continue
        first_on_page = True
        for b in ordered:
            t = b.text.strip()
            if not t:
                continue
            if b.kind == "heading":
                if open_para is not None:
                    open_para = None
                    out += deferred; deferred = []
                found_headings.add(re.sub(r"\W+", "", t.lower()))
                in_refs = bool(REF_HEAD.match(t))
                out.append("#" * min(6, 1 + max(1, b.level)) + " " + t)
                first_on_page = False
                continue
            if in_refs:
                for entry in split_references(b, refs_state):
                    if entry.startswith(CONT) and not refs:
                        entry = entry[len(CONT):]
                    if entry.startswith(CONT):                 # the previous entry runs on
                        idx = refs_state["out_idx"]
                        prev = refs[-1][1]
                        rest = entry[len(CONT):]
                        merged = (prev[:-1] + rest if prev.endswith("-") and rest[:1].islower()
                                  else prev + ("" if prev.endswith("/") else " ") + rest)
                        refs[-1] = (refs[-1][0], merged)
                        out[idx] = merged
                    else:
                        refs.append((pno, entry))
                        out.append(entry)
                        refs_state["out_idx"] = len(out) - 1
                first_on_page = False
                continue
            if b.kind == "caption":
                cm = CAPTION.match(t)
                line = f"> **{cm.group(1)} {cm.group(2)}.** {t[cm.end():].strip()}"
                if open_para is not None:
                    deferred.append(line)
                else:
                    out.append(line)
                continue
            # running text: join to an open paragraph if it continues it
            if open_para is not None and (t[:1].islower() or t[:1] in ",;)]\u2013\u2014"):
                prev = out[open_para]
                marker = (f" <!-- page {pno} continues this paragraph | read_via: text-layer --> "
                          if first_on_page else "")
                if prev.endswith("-") and not prev.endswith(" -"):
                    # a word hyphenated across the break: decide it on the word pair; at a page break the
                    # marker goes after that word, so the word itself is never split by a comment
                    m = re.match(r"(\S+)(.*)", t, re.S)
                    first, rest = m.group(1), m.group(2)
                    merged = hy.join(prev, first, pno)
                    out[open_para] = merged + (marker + rest.lstrip() if marker else rest)
                else:
                    out[open_para] = prev + (marker if marker else " ") + t
            else:
                if open_para is not None:
                    out += deferred; deferred = []
                out.append(t)
                open_para = len(out) - 1
            first_on_page = False
            if SENTENCE_END.search(out[open_para]) and not out[open_para].rstrip().endswith("-"):
                open_para = None
                out += deferred; deferred = []
        if not ordered:
            out.append(f"{TODO}: page {pno} has no extractable text; see the page profile and the image protocol")
    out += deferred
    header = (f"# Full text \u2014 {slug}\n\n"
              f"Source file: `{raw_name}`. Page markers give the 1-based PDF page index. DRAFT built by "
              f"`tools/extract.py` from the PDF text layer (PyMuPDF {pymupdf.VersionBind}); reading order, "
              f"headings, captions and hyphenation are mechanical and must be checked (see audit.md). "
              f"Removed: running headers, footers and margin stamps listed in the audit. Tables are not "
              f"re-typed here; each caption points to its file.\n")
    body = "\n\n".join(x for x in out if x is not None)
    return header + "\n" + body + "\n", {
        "removed": removed, "found_headings": found_headings, "refs": refs,
        "refs_numbered": refs_state["numbered"],
        "spacing_fixes": spacing_fixes, "rotated_pages": rotated_pages, "body_size": body_size}


# --------------------------------------------------------------------------- OCR, images, Docling

def ocr_page(page, dpi, work):
    try:
        from rapidocr import RapidOCR
    except ImportError:
        return None
    png = work / f"ocr-p{page.number + 1}-{dpi}dpi.png"
    page.get_pixmap(dpi=dpi).save(png)
    try:
        res = RapidOCR()(str(png))
        txts = list(getattr(res, "txts", None) or [])
        return " ".join(txts) if txts else None
    except Exception as e:                                     # pragma: no cover
        return f"{TODO}: OCR failed ({e})"


def export_images(doc, profile, captions_by_page, work, dpi, hi_dpi):
    """Embedded rasters losslessly; flagged pages rendered at dpi and hi_dpi."""
    img_dir, ren_dir = work / "images", work / "renders"
    img_dir.mkdir(parents=True, exist_ok=True); ren_dir.mkdir(parents=True, exist_ok=True)
    images, rendered = collections.defaultdict(list), []
    for page in doc:
        pno = page.number + 1
        for info in page.get_images(full=True):
            xref = info[0]
            try:
                x = doc.extract_image(xref)
            except Exception:
                continue
            rects = page.get_image_rects(xref)
            area = max((r.width * r.height for r in rects), default=0)
            p = img_dir / f"p{pno:03d}-xref{xref}.{x['ext']}"
            p.write_bytes(x["image"])
            images[pno].append({"file": p.name, "w": x["width"], "h": x["height"], "area": area})
        prof = profile[pno - 1]
        flagged = (prof["chars"] < 200 or prof["images"] or prof["drawings"] > 50
                   or pno in captions_by_page or prof["rotated_chars"] > 200)
        if flagged:
            for d in (dpi, hi_dpi):
                page.get_pixmap(dpi=d).save(ren_dir / f"p{pno:03d}-{d}dpi.png")
            rendered.append(pno)
    return images, rendered


def run_docling(path, work):
    try:
        from docling.document_converter import DocumentConverter, PdfFormatOption
        from docling.datamodel.base_models import InputFormat
        from docling.datamodel.pipeline_options import PdfPipelineOptions
        import docling
    except ImportError:
        return None
    opts = PdfPipelineOptions()
    opts.do_ocr = False
    opts.do_table_structure = True
    conv = DocumentConverter(format_options={InputFormat.PDF: PdfFormatOption(pipeline_options=opts)})
    res = conv.convert(str(path))
    ddoc = res.document
    (work / "docling.md").write_text(ddoc.export_to_markdown(), encoding="utf-8")
    words = collections.defaultdict(list)
    formulas = 0
    for item, _ in ddoc.iterate_items():
        prov = getattr(item, "prov", None)
        page = prov[0].page_no if prov else 0
        text = getattr(item, "text", "") or ""
        if str(getattr(item, "label", "")).lower().endswith("formula"):
            formulas += 1
        words[page] += [w.lower() for w in words_of(text)]
    tables = []
    for t in ddoc.tables:
        try:
            df = t.export_to_dataframe(doc=ddoc)
        except TypeError:                                      # older docling
            df = t.export_to_dataframe()
        try:
            cap = t.caption_text(ddoc)
        except Exception:
            cap = ""
        page = t.prov[0].page_no if t.prov else 0
        tables.append({"page": page, "caption": cap, "df": df})
    version = getattr(docling, "__version__", None)
    if not version:
        try:
            from importlib.metadata import version as v
            version = v("docling")
        except Exception:
            version = "unknown"
    return {"words": words, "tables": tables, "formulas": formulas, "version": version}


# --------------------------------------------------------------------------- outputs

def write_tables(out, slug, dl, captions, rendered_dpi):
    tdir = out / "tables"
    tdir.mkdir(exist_ok=True)
    made = []
    table_caps = [(n, p, t) for (kind, n), (p, t) in captions.items() if kind == "Table"]
    by_page = collections.defaultdict(list)
    for t in (dl or {}).get("tables", []):
        by_page[t["page"]].append(t)
    for n, page, cap in sorted(table_caps, key=lambda x: (x[1], x[0])):
        cands = by_page.get(page) or by_page.get(page + 1) or []
        t = cands.pop(0) if cands else None
        md = [f"# Table {n} \u2014 {slug}", "",
              f"**Caption (verbatim):** {cap}", "",
              f"**Page:** {page} (PDF page index)",
              f"- read_via: {TODO}: layout-tool and/or visual, after checking against the "
              f"{rendered_dpi} dpi render in _work/renders/",
              f"- tool: Docling table structure (draft)" if t is not None else
              f"- tool: none \u2014 Docling found no table on this page; {TODO}: transcribe from the render",
              ""]
        if t is not None:
            df = t["df"]
            df.to_csv(tdir / f"table-{n}.csv", index=False, encoding="utf-8")
            try:
                md.append(df.to_markdown(index=False))
            except Exception:
                md.append("(markdown rendering needs the 'tabulate' package; see the CSV)")
            md += ["", f"{TODO}: verify every cell, merged cells, units, footnotes and abbreviations "
                       f"against the render; copy footnotes verbatim here."]
        else:
            (tdir / f"table-{n}.csv").write_text("", encoding="utf-8")
        (tdir / f"table-{n}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
        made.append(n)
    return made


def write_figures(out, slug, captions, images):
    fdir = out / "figures"
    fdir.mkdir(exist_ok=True)
    made = []
    for (kind, n), (page, cap) in sorted(captions.items(), key=lambda x: x[1][0]):
        if kind not in ("Fig", "Figure", "FIGURE", "Scheme"):
            continue
        big = [i for i in images.get(page, []) if i["area"] > 0]
        cand = max(big, key=lambda i: i["area"]) if big else None
        note = (f"candidate embedded raster `_work/images/{cand['file']}` ({cand['w']} \u00d7 {cand['h']} px); "
                f"{TODO}: confirm it is the whole figure, else crop a render, and save it as `fig-{n}.png`"
                if cand else f"no embedded raster on this page (vector figure); {TODO}: crop the render "
                             f"`_work/renders/p{page:03d}-300dpi.png` and save it as `fig-{n}.png`")
        md = [f"# Fig. {n} \u2014 {slug}", "",
              f"**Caption (verbatim):** {cap}", "",
              f"**Page:** {page} (PDF page index) \u00b7 **Image file:** `fig-{n}.png`",
              f"- image: {note}",
              f"- read_via: {TODO}: visual (and text-layer for the caption)", "",
              f"{TODO}: read every panel (section 8.1.1): chart type, axes and units, scales, legend, what is "
              f"plotted, trends in words, ONLY labelled values; for schematics every label and arrow in "
              f"reading order. Cross-check against the text (section 8.1.2 step 6)."]
        (fdir / f"fig-{n}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
        made.append(n)
    return made


def census(fulltext_body):
    figs = set(FIG_MENTION.findall(fulltext_body))
    tabs = set(TAB_MENTION.findall(fulltext_body))
    return figs, tabs


def count_references(refs, numbered):
    if numbered:
        nums = []
        for _, t in refs:
            m = REF_NUM.match(t)
            if m:
                nums.append(int(re.search(r"\d+", m.group(0)).group(0)))
        return len(refs), nums
    return len(refs), []


def main(argv=None):
    ap = argparse.ArgumentParser(description="Build a draft extraction folder for one PDF in raw/.")
    ap.add_argument("raw_file", help="filename in raw/ (not a path)")
    ap.add_argument("slug", help="source slug, e.g. smith-2026-yeast-titer")
    ap.add_argument("--out", required=True, help="output directory in the scratchpad")
    ap.add_argument("--no-docling", action="store_true", help="skip the Docling cross-check and tables")
    ap.add_argument("--no-ocr", action="store_true", help="do not OCR text-poor pages")
    ap.add_argument("--dpi", type=int, default=200)
    ap.add_argument("--hi-dpi", type=int, default=300)
    a = ap.parse_args(argv)

    src = RAW / a.raw_file
    if not src.is_file():
        print(f"setup error: raw/{a.raw_file} not found (give the filename only)"); return 2
    out_root = Path(a.out).resolve()
    for forbidden in (RAW.resolve(), (ROOT / "wiki").resolve()):
        if out_root == forbidden or forbidden in out_root.parents:
            print(f"setup error: --out must be outside {forbidden} (use the scratchpad)"); return 2
    out = out_root / a.slug
    if out.exists():
        shutil.rmtree(out)
    work = out / "_work"
    work.mkdir(parents=True)

    doc = pymupdf.open(src)
    pages, profile = read_pages(doc)
    toc = doc.get_toc(simple=True)

    poor = [p["page"] for p in profile if p["chars"] < 200]
    ocr_pages = {}
    if not a.no_ocr:
        for pno in poor:
            txt = ocr_page(doc[pno - 1], a.hi_dpi, work)
            if txt:
                ocr_pages[pno] = txt

    hy = Hyphens(pages)
    fulltext, info = build_fulltext(pages, profile, hy, toc, ocr_pages, a.slug, a.raw_file)

    # captions: first occurrence per (kind, number)
    captions = {}
    for m in re.finditer(CAPTION_LINE, fulltext):
        page = int(re.findall(r"<!-- page (\d+)", fulltext[:m.start()])[-1])
        captions.setdefault((kind_of(m.group(1)), m.group(2)), (page, m.group(3)))
    captions_by_page = {p for p, _ in captions.values()}

    images, rendered = export_images(doc, profile, captions_by_page, work, a.dpi, a.hi_dpi)
    dl = None if a.no_docling else run_docling(src, work)

    # captions point to their files
    def add_paths(m):
        kind, n = kind_of(m.group(1)), m.group(2)
        f = f"figures/fig-{n}.md" if kind in ("Fig", "Scheme") else f"tables/table-{n}.md" if kind == "Table" else ""
        return m.group(0) + (f" \u2192 `{f}`" if f else "")
    fulltext = re.sub(CAPTION_LINE, add_paths, fulltext)
    (out / "fulltext.md").write_text(fulltext, encoding="utf-8")

    tables = write_tables(out, a.slug, dl, captions, a.dpi)
    figures = write_figures(out, a.slug, captions, images)
    body = re.sub(r"<!--.*?-->", " ", fulltext, flags=re.S)
    refs_start = body.lower().find("\n## references")
    main_text = body[:refs_start] if refs_start > 0 else body
    fig_m, tab_m = census(main_text)
    n_refs, ref_nums = count_references(info["refs"], info["refs_numbered"])
    toc_keys = {re.sub(r"\W+", "", clean(t).lower()): (lvl, t) for lvl, t, _ in toc}
    missing_heads = [t for k, (lvl, t) in toc_keys.items()
                     if not any(k == f or (len(k) > 8 and f.startswith(k)) for f in info["found_headings"])]
    headings_total = len(toc_keys) if toc_keys else len(info["found_headings"])

    eq_n = dl["formulas"] if dl else 0
    (out / "equations.md").write_text(
        f"# Equations \u2014 {a.slug}\n\n"
        + (f"{TODO}: Docling labelled {eq_n} formula element(s); transcribe every display equation in LaTeX "
           f"with number, page, read_via and symbol definitions, or write `none` if they are inline only.\n"
           if eq_n else f"{TODO}: no formula found by the draft tools; confirm visually and write `none`.\n"),
        encoding="utf-8")
    gaps = [f"# Gaps \u2014 {a.slug}", "",
            f"{TODO}: list every discrepancy or loss not resolved (illegible cells, missing panels, "
            f"material referenced but not in raw/, count mismatches), one bullet each with page and reason, "
            f"or write `none`."]
    (out / "gaps.md").write_text("\n".join(gaps) + "\n", encoding="utf-8")

    # Docling cross-check per page
    cross = []
    if dl:
        tl_words = collections.defaultdict(list)
        cur = 0
        for part in re.split(r"(<!-- page \d+[^>]*-->)", fulltext):
            m = re.match(r"<!-- page (\d+)", part)
            if m:
                cur = int(m.group(1)); continue
            tl_words[cur] += [w.lower() for w in words_of(re.sub(r"<!--.*?-->", " ", part))]
        for p in range(1, len(doc) + 1):
            a_set, b_set = collections.Counter(tl_words.get(p, [])), collections.Counter(dl["words"].get(p, []))
            only_dl = sum((b_set - a_set).values()); only_tl = sum((a_set - b_set).values())
            cross.append((p, sum(a_set.values()), sum(b_set.values()), only_tl, only_dl))

    today = datetime.date.today().isoformat()
    undecided = [d for d in hy.decisions if TODO in d[3]]
    fm = {
        "source": a.slug, "raw_file": a.raw_file, "extracted": today,
        "pages_total": len(doc), "pages_processed": len(doc),
        "figures_mentioned": len(fig_m | {n for (k, n) in captions if k in ("Fig", "Scheme")}),
        "figures_extracted": len(figures),
        "tables_mentioned": len(tab_m | {n for (k, n) in captions if k == "Table"}),
        "tables_extracted": len(tables),
        "equations_mentioned": eq_n, "equations_extracted": 0,
        "references_listed": n_refs, "references_extracted": n_refs,
        "headings_total": headings_total,
        "headings_in_fulltext": headings_total - len(missing_heads),
        "text_poor_pages": poor, "open_gaps": 0,
    }
    lines = ["---"] + [f"{k}: {json.dumps(v) if isinstance(v, (list, str)) and k != 'extracted' else v}"
                       for k, v in fm.items()] + ["---", "",
             f"# Extraction audit \u2014 {a.slug} (DRAFT from tools/extract.py)", "",
             f"{TODO}: finish this audit, then delete every {TODO} line. The counts above are mechanical: "
             f"re-check them, especially references and equations.", "",
             (f"- references: numbered list, {n_refs} entries, numbers "
              f"{'1–' + str(max(ref_nums)) + ' without gaps' if ref_nums and ref_nums == list(range(1, max(ref_nums) + 1)) else TODO + ': not a gapless 1..N sequence; check the split'}"
              if info["refs_numbered"] else
              f"- references: author-year list, {n_refs} entries split at 'Surname, X.' lines; {TODO}: "
              f"spot-check the split (entries running together or split in two)"), "",
             "## Tools", "", "| Element | Tool | Notes |", "|---|---|---|",
             f"| Page count, page profile, rendering, body text | PyMuPDF {pymupdf.VersionBind} | text layer, "
             f"multi-column reading order by `tools/extract.py` |",
             f"| Tables, cross-check | {'Docling ' + str(dl['version']) + ' (OCR off)' if dl else 'not run'} | "
             f"table structure to CSV; per-page word comparison below |",
             f"| OCR of text-poor pages | {'RapidOCR' if ocr_pages else 'not needed' if not poor else 'not run'} | "
             f"pages {sorted(ocr_pages) or '-'} |", "",
             "## Per-page coverage", "",
             "| Page | Chars | Images | Drawings | Fonts | Rotated chars | read_via | Rendered |",
             "|---|---|---|---|---|---|---|---|"]
    for p in profile:
        rv = "ocr" if p["page"] in ocr_pages else "text-layer"
        r = f"{a.dpi}, {a.hi_dpi} dpi" if p["page"] in rendered else "-"
        lines.append(f"| {p['page']} | {p['chars']} | {p['images']} | {p['drawings']} | {p['fonts']} | "
                     f"{p['rotated_chars']} | {rv} | {r} |")
    lines += ["", "## Removed running text", ""]
    lines += [f"- {c}\u00d7 `{t}`" for t, c in info["removed"].most_common()] or ["- none"]
    lines += ["", "## Caption census", "",
              f"- figures mentioned in text: {sorted(fig_m, key=lambda x: int(re.sub(r'\D', '', x) or 0))}",
              f"- tables mentioned in text: {sorted(tab_m, key=lambda x: int(re.sub(r'\D', '', x) or 0))}",
              f"- captions found: " + (", ".join(f"{k} {n} (p. {p})" for (k, n), (p, _) in
                                               sorted(captions.items(), key=lambda x: x[1][0])) or "none"),
              f"- {TODO}: every mentioned figure/table has a caption and a file, and vice versa "
              f"(or the difference is in gaps.md)."]
    lines += ["", "## Headings", ""]
    if toc:
        lines += [f"- [{'x' if t not in missing_heads else ' '}] {'  ' * (lvl - 1)}{t}" for lvl, t, _ in toc]
        if missing_heads:
            lines.append(f"- {TODO}: {len(missing_heads)} outline heading(s) not found as heading blocks "
                         f"(often run-in headings); add them to fulltext.md at the right place.")
    else:
        lines.append(f"- no PDF outline; {len(info['found_headings'])} heading(s) detected by font. "
                     f"{TODO}: check them against the printed headings and set headings_total.")
    lines += ["", "## Line-break hyphens", "",
              f"{len(hy.decisions)} decided at line ends; {len(undecided)} need a decision "
              f"(the document never prints the word unbroken)."]
    lines += [f"- p. {p}: `{f}` \u2192 {c} ({e})" for p, f, c, e in undecided]
    lines += ["", "## Text-layer clean-up", "",
              f"- spacing artefacts closed up ('word ,', '( x', 'x )', spaced primes): {info['spacing_fixes']}",
              f"- unmapped glyphs (U+FFFD) left in place: {fulltext.count(chr(0xFFFD))}"
              + (f" \u2014 {TODO}: identify each against a 400 dpi render and restore it" if chr(0xFFFD) in fulltext else ""),
              f"- pages with rotated text (tables or figures printed sideways; not re-typed): "
              f"{info['rotated_pages'] or 'none'}"]
    if cross:
        lines += ["", "## Docling cross-check (words per page)", "",
                  "| Page | Text layer | Docling | Only in text layer | Only in Docling |", "|---|---|---|---|---|"]
        lines += [f"| {p} | {t} | {d} | {ot} | {od} |" for p, t, d, ot, od in cross]
        lines += ["", f"{TODO}: inspect pages where either side has many unique words (dropped text, "
                      f"reordered columns, text in images)."]
    lines += ["", "## Image protocol", "",
              f"- rendered pages: {rendered or 'none'} (into `_work/renders/`, not part of the wiki)",
              f"- embedded rasters exported losslessly: {sum(len(v) for v in images.values())} (into `_work/images/`)",
              f"- {TODO}: read every figure panel and every rendered page; record the image-coverage line "
              f"for the log (section 8.1.2 step 8)."]
    (out / "audit.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    todo_count = sum(p.read_text(encoding="utf-8").count(TODO) for p in out.glob("**/*.md")
                     if "_work" not in p.parts)
    print(f"draft extraction: {out}")
    print(f"  pages {len(doc)} (text-poor {poor or 'none'}; OCR {sorted(ocr_pages) or 'none'}), "
          f"captions {len(captions)}, figure stubs {len(figures)}, tables {len(tables)}, references {n_refs}")
    print(f"  hyphens decided {len(hy.decisions)}, undecided {len(undecided)}; "
          f"headings {headings_total - len(missing_heads)}/{headings_total}; "
          f"docling {'v' + str(dl['version']) if dl else 'skipped'}")
    print(f"  {todo_count} {TODO} marker(s) to resolve before the folder is copied into wiki/extracted/;")
    print(f"  _work/ (renders, rasters, docling.md) stays in the scratchpad and is never copied.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
