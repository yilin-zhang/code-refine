#!/usr/bin/env python3
"""Render source files as small-font, multi-column HTML pages and
screenshot them with macOS Quick Look (`qlmanage`). One image per group
of files makes the shape of a whole module tree visible at once.

Highlighting rules come from languages/<lang>/codeshot_rules.py, picked
by file extension. Files in other languages render without highlighting.
Rule modules define EXTENSIONS and COMMENT, plus optional regex strings
KEYWORDS, TYPES, MACRO (matched against HTML-escaped text) and
PRIMARY_DEF, SECONDARY_DEF, ERR, TEST (matched against the raw line).

usage: codeshot.py OUTDIR LABEL file1.rs file2.el ...
"""

from dataclasses import dataclass
import html
import importlib.util
from pathlib import Path
import re
import subprocess
import sys

COLS = 6
LINES_PER_COL = 150
MAX_LINE_CHARS = 72
STRING_RE = re.compile(r'("(?:[^"\\]|\\.)*")')

CSS = """
body{margin:0;background:#0d0f12;color:#c9ccd1;font:5.2px/6.4px Menlo,monospace}
.page{display:flex;gap:6px;padding:4px}
.col{flex:1 1 0;min-width:0;overflow:hidden;white-space:pre}
.hdr{color:#ffd166;background:#23262c;font-weight:bold;margin:2px 0 1px 0;padding:0 2px}
.n{color:#3c4149}
.c{color:#5c9a5c}.k{color:#8ab4ff}.t{color:#d7b3ff}.s{color:#e0a86a}.m{color:#7fd3c8}
.primary{background:#3a2d12}.secondary{background:#1f2a1f}.e{color:#ff8a80}
.test{opacity:.45}
"""


@dataclass(frozen=True)
class LangRules:
    comment: str | tuple[str, ...]
    keywords: re.Pattern[str] | None = None
    types: re.Pattern[str] | None = None
    macro: re.Pattern[str] | None = None
    primary_def: re.Pattern[str] | None = None
    secondary_def: re.Pattern[str] | None = None
    err: re.Pattern[str] | None = None
    test: re.Pattern[str] | None = None


def load_rules() -> dict[str, LangRules]:
    by_ext = {}
    root = Path(__file__).resolve().parent.parent
    for path in sorted(root.glob("languages/*/codeshot_rules.py")):
        spec = importlib.util.spec_from_file_location(path.parent.name, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        patterns = {}
        for attr in ("KEYWORDS", "TYPES", "MACRO", "PRIMARY_DEF", "SECONDARY_DEF", "ERR", "TEST"):
            raw = getattr(mod, attr, None)
            if raw:
                patterns[attr.lower()] = re.compile(raw)
        rules = LangRules(comment=mod.COMMENT, **patterns)
        for ext in mod.EXTENSIONS:
            by_ext[ext] = rules
    return by_ext


def highlight_line(line: str, in_test: bool, rules: LangRules | None) -> str:
    rendered = html.escape(line[:MAX_LINE_CHARS])
    if rules is None:
        return rendered
    if line.lstrip().startswith(rules.comment):
        return f'<span class="c">{rendered}</span>'
    rendered = STRING_RE.sub(r'<span class="s">\1</span>', rendered)
    for pattern, css_class in ((rules.keywords, "k"), (rules.types, "t"), (rules.macro, "m")):
        if pattern:
            rendered = pattern.sub(rf'<span class="{css_class}">\1</span>', rendered)
    if rules.primary_def and rules.primary_def.search(line):
        rendered = f'<span class="primary">{rendered}</span>'
    elif rules.secondary_def and rules.secondary_def.search(line):
        rendered = f'<span class="secondary">{rendered}</span>'
    if rules.err and rules.err.search(line):
        rendered = f'<span class="e">{rendered}</span>'
    if in_test:
        rendered = f'<span class="test">{rendered}</span>'
    return rendered


def main() -> None:
    out_dir_arg, label, *file_args = sys.argv[1:]
    out_dir = Path(out_dir_arg)
    rules_by_ext = load_rules()
    cwd = Path.cwd()

    stream = []
    for file_arg in file_args:
        src_path = Path(file_arg)
        rel_path = src_path.resolve().relative_to(cwd, walk_up=True)
        lines = src_path.read_text(encoding="utf-8", errors="replace").split("\n")
        stream.append(f'<div class="hdr">▌ {html.escape(str(rel_path))}  ({len(lines)} lines)</div>')
        rules = rules_by_ext.get(src_path.suffix)
        in_test = False
        for line_no, line in enumerate(lines, 1):
            if rules and rules.test and rules.test.search(line):
                in_test = True
            stream.append(f'<span class="n">{line_no:4d}</span> {highlight_line(line, in_test, rules)}')

    lines_per_page = COLS * LINES_PER_COL
    pages = [stream[i:i + lines_per_page] for i in range(0, len(stream), lines_per_page)]
    out_dir.mkdir(parents=True, exist_ok=True)

    for page_num, page in enumerate(pages, 1):
        cols = [page[i:i + LINES_PER_COL] for i in range(0, len(page), LINES_PER_COL)]
        body = '<div class="page">' + "".join(
            '<div class="col">' + "\n".join(col) + "</div>" for col in cols
        ) + "</div>"
        stem = f"{label}-{page_num:02d}"
        html_path = out_dir / f"{stem}.html"
        html_path.write_text(
            f"<!doctype html><meta charset=utf-8><style>{CSS}</style>{body}",
            encoding="utf-8",
        )
        subprocess.run(
            ["qlmanage", "-t", "-s", "2400", "-o", str(out_dir), str(html_path)],
            capture_output=True,
            check=True,
        )
        raw_png = out_dir / f"{stem}.html.png"
        final_png = out_dir / f"{stem}.png"
        raw_png.replace(final_png)
        print(final_png, len(page), "lines")


if __name__ == "__main__":
    main()
