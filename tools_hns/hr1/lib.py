"""hr1 helpers: Emerald Legacy script/text readers, text fitting, flag allocation."""
import re, os, json, glob
from pathlib import Path
WT = Path(__file__).resolve().parent.parent.parent
EL = "/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/Pokemon_Emerald_Legacy"
RENAMED = {"HoennVictoryRoad_1F": "VictoryRoad_1F", "HoennSafariZone_North": "SafariZone_North"}

def load_blocks(path):
    blocks = {}; cur = None
    for ln in open(path, encoding="utf-8").read().split("\n"):
        m = re.match(r"^([A-Za-z0-9_]+)(::|:)\s*$", ln)
        if m:
            cur = m.group(1); blocks[cur] = []; continue
        if cur is not None: blocks[cur].append(ln)
    return blocks
_mb = {}
def map_blocks(m):
    m = RENAMED.get(m, m)
    if m not in _mb: _mb[m] = load_blocks("%s/data/maps/%s/scripts.inc" % (EL, m))
    return _mb[m]
_gb = None
def global_blocks():
    global _gb
    if _gb is None:
        _gb = {}
        for f in sorted(glob.glob(EL + "/data/scripts/*.inc") + glob.glob(EL + "/data/text/*.inc") + glob.glob(EL + "/data/*.inc")):
            for k, v in load_blocks(f).items(): _gb.setdefault(k, v)
    return _gb
import sys
sys.path.insert(0, str(WT / "tools_hns/htrain"))
import el as _el
def block(m, label):
    b = map_blocks(m)
    if label in b: return b[label]
    return _el.labels()[label]
def has_label(m, label):
    return label in map_blocks(m) or label in _el.labels()
def string_lines(m, label):
    return [re.match(r'\s*\.string "(.*)"\s*$', l).group(1) for l in block(m, label) if re.match(r'\s*\.string\b', l)]

# ---------------------------------------------------------------- text fitting (same glyph widths as tools_hns/hcast/check_text_width.py)
_src = open(str(WT / "src/text.c")).read()
_W = [int(x) for x in re.findall(r"\d+", re.search(r"sFontNormalLatinGlyphWidths\[\] =\s*\{(.*?)\};", _src, re.S).group(1))]
_cm = {}
for l in open(str(WT / "charmap.txt"), encoding="utf-8"):
    mm = re.match(r"'(.+?)'\s*=\s*([0-9A-Fa-f]{2})$", l.strip())
    if mm: _cm.setdefault(mm.group(1), int(mm.group(2), 16))
def width(seg):
    w = 0; i = 0
    while i < len(seg):
        if seg.startswith("{PLAYER}", i): w += 56; i += 8; continue
        if seg.startswith("{RIVAL}", i): w += 56; i += 7; continue
        if seg.startswith("{KUN}", i): i += 5; continue
        if seg.startswith("{STR_VAR_1}", i): w += 56; i += 11; continue
        ch = seg[i]; i += 1
        code = _cm.get(ch)
        w += _W[code] if code is not None and code < len(_W) else 8
    return w

def parse_pages(content):
    """content = concatenated string body (ends with $). -> list of paragraphs, each a list of line strings (breaks \\n/\\l dropped)"""
    body = content[:-1] if content.endswith("$") else content
    paras = body.split("\\p")
    out = []
    for p in paras:
        lines = re.split(r"\\[nl]", p)
        out.append(lines)
    return out

def fit_text(raw_lines):
    """raw_lines: list of .string bodies (EL). Returns (new_lines, changed). Only paragraphs with a >200px line are re-wrapped."""
    content = "".join(raw_lines)
    paras = parse_pages(content)
    changed = False
    outp = []
    for lines in paras:
        if all(width(l) <= 200 for l in lines):
            outp.append(lines); continue
        changed = True
        joined = ""
        for l in lines:
            joined = (joined + l) if joined.endswith("-") else ((joined + " " + l) if joined else l)
        words = joined.split(" ")
        cur = ""; nl = []
        for w in words:
            t = (cur + " " + w) if cur else w
            if width(t) <= 200: cur = t
            else: nl.append(cur); cur = w
        nl.append(cur)
        outp.append(nl)
    # rebuild preserving EL break codes when unchanged
    if not changed:
        return raw_lines, False
    s = ""
    for pi, lines in enumerate(outp):
        for li, l in enumerate(lines):
            s += l
            if li < len(lines) - 1: s += "\\n" if li == 0 else "\\l"
        if pi < len(outp) - 1: s += "\\p"
    s += "$"
    return split_strings(s), True

def split_strings(s):
    """split a full text body into .string-sized chunks (after each \\n \\l \\p)"""
    parts = re.split(r"(\\[nlp])", s)
    out = []; cur = ""
    for p in parts:
        cur += p
        if re.fullmatch(r"\\[nlp]", p): out.append(cur); cur = ""
    if cur: out.append(cur)
    return out
