#!/usr/bin/env python3
"""Render source files as small-font, multi-column HTML pages and
screenshot them with macOS Quick Look (`qlmanage`). One image per group
of files (a directory), so the shape of a whole module tree is visible
at once.

Highlighting rules come from languages/<lang>/codeshot_rules.py, picked
by file extension. Files in other languages are laid out without
highlighting.

usage: codeshot.py OUTDIR LABEL file1.rs file2.el ...
"""
import html, importlib.util, os, re, subprocess, sys
from pathlib import Path

OUT, LABEL, FILES = sys.argv[1], sys.argv[2], sys.argv[3:]
COLS = 6
LINES_PER_COL = 150
CHARS = 72

STR = re.compile(r'("(?:[^"\\]|\\.)*")')

# `defn` marks public definitions (gold), `fdef` private ones or other
# top-level forms (green), `err` lines that signal or handle errors (red),
# and `test` starts the test section (dimmed).  A rules file may leave
# any pattern out.
def load_rules():
    by_ext = {}
    for path in sorted(Path(__file__).resolve().parent.parent.glob("languages/*/codeshot_rules.py")):
        spec = importlib.util.spec_from_file_location(path.parent.name, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        lang = {name.lower(): re.compile(getattr(mod, name))
                for name in ("KW", "TYPES", "MACRO", "DEFN", "FDEF", "ERR", "TEST")
                if getattr(mod, name, None)}
        lang["comment"] = mod.COMMENT
        for ext in mod.EXTENSIONS:
            by_ext[ext] = lang
    return by_ext

RULES = load_rules()

def hl(line, in_test, lang):
    s = html.escape(line[:CHARS])
    if lang is None:
        return s
    if line.lstrip().startswith(lang["comment"]):
        return f'<span class="c">{s}</span>'
    s = STR.sub(r'<span class="s">\1</span>', s)
    for key, cls in (("kw", "k"), ("types", "t"), ("macro", "m")):
        if key in lang:
            s = lang[key].sub(rf'<span class="{cls}">\1</span>', s)
    if "defn" in lang and lang["defn"].search(line):
        s = f'<span class="def">{s}</span>'
    elif "fdef" in lang and lang["fdef"].search(line):
        s = f'<span class="fdef">{s}</span>'
    if "err" in lang and lang["err"].search(line):
        s = f'<span class="e">{s}</span>'
    if in_test:
        s = f'<span class="test">{s}</span>'
    return s

# Flatten all files into one stream of rendered lines with file headers.
stream = []  # (html, is_header)
for path in FILES:
    rel = os.path.relpath(path)
    text = open(path, encoding="utf-8", errors="replace").read().split("\n")
    n = len(text)
    stream.append((f'<div class="hdr">▌ {html.escape(rel)}  ({n} lines)</div>', True))
    lang = RULES.get(os.path.splitext(path)[1])
    in_test = False
    for i, line in enumerate(text):
        if lang and "test" in lang and lang["test"].search(line):
            in_test = True
        stream.append((f'<span class="n">{i+1:4d}</span> {hl(line, in_test, lang)}', False))

per_page = COLS * LINES_PER_COL
pages = [stream[i:i + per_page] for i in range(0, len(stream), per_page)]
os.makedirs(OUT, exist_ok=True)
CSS = """
body{margin:0;background:#0d0f12;color:#c9ccd1;font:5.2px/6.4px Menlo,monospace}
.page{display:flex;gap:6px;padding:4px}
.col{flex:1 1 0;min-width:0;overflow:hidden;white-space:pre}
.hdr{color:#ffd166;background:#23262c;font-weight:bold;margin:2px 0 1px 0;padding:0 2px}
.n{color:#3c4149}
.c{color:#5c9a5c}.k{color:#8ab4ff}.t{color:#d7b3ff}.s{color:#e0a86a}.m{color:#7fd3c8}
.def{background:#3a2d12}.fdef{background:#1f2a1f}.e{color:#ff8a80}
.test{opacity:.45}
"""
for pi, page in enumerate(pages):
    cols = [page[i:i + LINES_PER_COL] for i in range(0, len(page), LINES_PER_COL)]
    body = '<div class="page">' + "".join(
        '<div class="col">' + "\n".join(h for h, _ in col) + "</div>" for col in cols) + "</div>"
    name = f"{LABEL}-{pi+1:02d}"
    hp = os.path.join(OUT, name + ".html")
    with open(hp, "w") as f:
        f.write(f"<!doctype html><meta charset=utf-8><style>{CSS}</style>{body}")
    subprocess.run(["qlmanage", "-t", "-s", "2400", "-o", OUT, hp], capture_output=True)
    png = os.path.join(OUT, name + ".html.png")
    if os.path.exists(png):
        os.replace(png, os.path.join(OUT, name + ".png"))
    print(os.path.join(OUT, name + ".png"), len(page), "lines")
