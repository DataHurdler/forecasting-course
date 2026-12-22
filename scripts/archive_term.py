#!/usr/bin/env python3
"""archive_term.py — freeze a term's published materials under docs/archive/<term>/.

    python3 scripts/archive_term.py 2026fall --tag 2026fall --as-of "December 22, 2026" \\
        --note "<p>…anything a reader of this copy needs to know…</p>"

What is copied (owner decision, September 1, 2026): the book, the workbook, the course documents,
and the rendered labs with their output. The slide decks and the homework pages are not; the book
carries every lecture's slides and narration, and the workbook every lab and assignment, so the
whole-site copy would add mostly the reveal.js runtime each deck embeds. The figures the book
loads from docs/Figures are copied too, and only those, so the archived book shows them.

The copy is made self-contained: a link from an archived page to the live site's book, workbook,
or documents is pointed at the archived copy instead, so the record never shows next term's
version. Links to the course home page stay on the live site.

An archive is a record and is never rewritten: the script refuses if the folder already exists.
It ends by checking that every relative link and image inside the copy resolves, and lists any
that do not, together with whether the same link is broken on the live site.
"""
from __future__ import annotations

import argparse
import html as H
import os
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SITE = "https://www.luozijun.com/forecasting-course/"
PARTS = ("book", "workbook", "files", "labs")          # copied whole, apart from what is skipped
SKIP = re.compile(r"(^|/)(\.DS_Store|code)$")          # files/code is an empty placeholder
LINK = re.compile(r'\b(href|src)="([^"]+)"')


def title_of(page: pathlib.Path) -> str:
    m = re.search(r"<title>(.*?)</title>", page.read_text(encoding="utf-8", errors="ignore"), re.S)
    t = H.unescape(m.group(1)).strip() if m else page.stem
    return re.sub(r"^ECON 8310\s+—\s+", "", t)


def relative_targets(page: pathlib.Path):
    for _, url in LINK.findall(page.read_text(encoding="utf-8", errors="ignore")):
        url = url.split("#")[0].split("?")[0]
        if url and not re.match(r"^[a-z][a-z0-9+.-]*:", url):
            yield url


def index_page(term_label: str, as_of: str, tag: str, note: str, out: pathlib.Path) -> str:
    labs = sorted((out / "labs").glob("*.html"))
    docs = sorted((out / "files").glob("*.html"))
    li = lambda href, text: f'  <li><a href="{href}">{H.escape(text)}</a></li>'
    return "\n".join([
        "<!DOCTYPE html>",
        '<html lang="en">',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>ECON 8310 Business Forecasting: {H.escape(term_label)} archive</title>",
        '<link rel="stylesheet" href="files/docstyle.css">',
        "</head>",
        "<body>",
        f"<h1>ECON 8310 Business Forecasting: {H.escape(term_label)}</h1>",
        f"<p>This is a frozen copy of the course materials as they stood on {H.escape(as_of)}. It is "
        f"not updated. The current course is at <a href=\"{SITE}\">{SITE.split('//')[1].rstrip('/')}</a>, "
        f"and the repository tag <code>{H.escape(tag)}</code> holds the source these pages were built from.</p>",
        note,
        "<h2>The book and the workbook</h2>",
        "<ul>",
        li("book/index.html", "The course book: each lecture's slides with its narration, one chapter per lecture"),
        li("workbook/index.html", "The workbook: the labs and the assignments, as text and code"),
        "</ul>",
        "<h2>The labs, with their output</h2>",
        "<ul>",
        *[li(f"labs/{p.name}", title_of(p)) for p in labs],
        "</ul>",
        "<h2>Course documents</h2>",
        "<ul>",
        *[li(f"files/{p.name}", title_of(p)) for p in docs],
        "</ul>",
        "<p>The slide decks and the assignment pages are not copied here. The book carries every "
        "lecture's slides and narration, and the workbook every lab and assignment.</p>",
        "</body>",
        "</html>",
        "",
    ])


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("term", help="folder name, e.g. 2026fall")
    ap.add_argument("--label", help='heading text, e.g. "Fall 2026" (default: from the folder name)')
    ap.add_argument("--tag", required=True, help="the git tag that marks the source")
    ap.add_argument("--as-of", required=True, help='the date the copy is made, e.g. "December 22, 2026"')
    ap.add_argument("--note", default="", help="an HTML paragraph for readers of this copy")
    a = ap.parse_args()

    m = re.fullmatch(r"(\d{4})(spring|summer|fall)", a.term)
    label = a.label or (f"{m.group(2).title()} {m.group(1)}" if m else a.term)
    out = DOCS / "archive" / a.term
    if out.exists():
        print(f"{out.relative_to(ROOT)} exists. An archive is a record; it is not rewritten.")
        return 1

    copied = []
    for part in PARTS:
        for src in sorted((DOCS / part).rglob("*")):
            rel = src.relative_to(DOCS).as_posix()
            if src.is_dir() or SKIP.search(rel):
                continue
            dst = out / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            copied.append(dst)

    # The figures the archived pages load from docs/Figures, and only those.
    figures = set()
    for page in out.rglob("*.html"):
        for url in relative_targets(page):
            target = os.path.normpath(os.path.join(page.parent.relative_to(out), url)).replace(os.sep, "/")
            if target.startswith("Figures/"):
                figures.add(target)
    for rel in sorted(figures):
        src, dst = DOCS / rel, out / rel
        if src.exists():
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            copied.append(dst)

    # Links from the copy to the live book, workbook, or documents point at the archived copy.
    pointed = 0
    for page in out.rglob("*.html"):
        s = page.read_text(encoding="utf-8")
        depth = len(page.relative_to(out).parts) - 1
        up = "../" * depth

        def to_archive(mm):
            nonlocal pointed
            pointed += 1
            return f'{mm.group(1)}="{up}{mm.group(2)}'

        t = re.sub(r'\b(href|src)="' + re.escape(SITE) + r'((?:book|workbook|files|labs)/)', to_archive, s)
        if t != s:
            page.write_text(t, encoding="utf-8")

    (out / "index.html").write_text(index_page(label, a.as_of, a.tag, a.note, out), encoding="utf-8")

    # Every relative link and image inside the copy should resolve.
    broken = []
    for page in out.rglob("*.html"):
        for url in relative_targets(page):
            if not (page.parent / url).exists():
                live = DOCS / page.relative_to(out).parent / url
                broken.append((page.relative_to(out).as_posix(), url, "broken on the live site too" if not live.exists() else "live link works"))

    size = sum(p.stat().st_size for p in out.rglob("*") if p.is_file())
    print(f"archived {len(copied)} files ({len(figures)} figures) to {out.relative_to(ROOT)}/, "
          f"{size / 1e6:.1f} MB; {pointed} links to the live book, workbook, or documents now point inside the archive")
    for page, url, why in broken:
        print(f"  unresolved: {page} -> {url} ({why})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
