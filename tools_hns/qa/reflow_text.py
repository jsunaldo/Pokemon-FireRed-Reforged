#!/usr/bin/env python3
"""Reflow Hoenn dialogue paragraphs whose lines overflow the FRLG message box (text clips at ~208 px; the Emerald strings were ported unwrapped).
Only paragraphs containing a line wider than LIMIT are touched; they are re-wrapped greedily at WRAP px (first break \\n, later breaks \\l).
Usage: reflow_text.py [--dry] [files...]   (default: every Hoenn-group map's scripts.inc/text.inc + data/scripts/hoenn_*.inc)"""
import re, sys, os, json, glob
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LIMIT, WRAP = 206, 200
src = open(ROOT + "/src/text.c").read()
W = [int(x) for x in re.findall(r"\d+", re.search(r"sFontNormalLatinGlyphWidths\[\] =\s*\{(.*?)\};", src, re.S).group(1))]
cm = {}
for l in open(ROOT + "/charmap.txt", encoding="utf-8"):
    mm = re.match(r"'(.+?)'\s*=\s*([0-9A-Fa-f]{2})$", l.strip())
    if mm: cm.setdefault(mm.group(1), int(mm.group(2), 16))
TOK = re.compile(r"\{[^}]*\}")
def wid(s):
    w = 0; i = 0
    while i < len(s):
        m = TOK.match(s, i)
        if m:
            t = m.group(0)
            w += 56 if t in ("{PLAYER}", "{RIVAL}") else 60 if t.startswith("{STR_VAR") else 0
            i = m.end(); continue
        c = cm.get(s[i]); w += W[c] if c is not None and c < len(W) else 8; i += 1
    return w
def reflow(par):
    """par: paragraph body text with \\n/\\l separators (no terminator). Returns list of lines."""
    words = [x for x in re.split(r"(?:\\n|\\l|\s)+", par) if x]
    lines = []; cur = ""
    for wd in words:
        t = (cur + " " + wd) if cur else wd
        if wid(t) <= WRAP or not cur: cur = t
        else: lines.append(cur); cur = wd
    if cur: lines.append(cur)
    return lines
def process(text):
    out = []; lines = text.split("\n"); i = 0; changed = 0
    while i < len(lines):
        ln = lines[i]
        if not re.match(r'\s*\.string "', ln): out.append(ln); i += 1; continue
        j = i; blk = []
        while j < len(lines) and re.match(r'\s*\.string "', lines[j]):
            blk.append(re.match(r'\s*\.string "(.*)"\s*$', lines[j]).group(1)); j += 1
        if not blk[-1].endswith("$") or any(('\\' in b and not re.search(r"\\[nlp]$", b) and not b.endswith("$")) for b in blk):
            out.extend(lines[i:j]); i = j; continue
        full = "".join(blk)[:-1]
        pars = full.split("\\p"); new = []
        for k, p in enumerate(pars):
            segs = re.split(r"\\[nl]", p)
            if max(wid(s) for s in segs) > LIMIT:
                new.append(reflow(p)); changed += 1
            else:
                new.append(None)
        if not any(x is not None for x in new): out.extend(lines[i:j]); i = j; continue
        res = []
        for k, p in enumerate(pars):
            if new[k] is None:
                segs = re.split(r"(\\[nl])", p); sub = []
                for q in range(0, len(segs), 2):
                    sub.append((segs[q], segs[q + 1] if q + 1 < len(segs) else ""))
            else:
                L = new[k]; sub = [(L[q], "\\n" if q == 0 else "\\l") if q < len(L) - 1 else (L[q], "") for q in range(len(L))]
            last = k == len(pars) - 1
            for q, (s, sep) in enumerate(sub):
                if q == len(sub) - 1: sep = "$" if last else "\\p"
                res.append('\t.string "%s%s"' % (s, sep))
        out.extend(res); i = j
    return "\n".join(out), changed
def main():
    a = sys.argv[1:]; dry = "--dry" in a; files = [x for x in a if x != "--dry"]
    if not files:
        g = json.load(open(ROOT + "/data/maps/map_groups.json"))
        for k in ("gMapGroup_Hoenn", "gMapGroup_HoennInterior1", "gMapGroup_HoennInterior2", "gMapGroup_HoennInterior3"):
            for n in g[k]:
                for f in ("scripts.inc", "text.inc"):
                    p = "%s/data/maps/%s/%s" % (ROOT, n, f)
                    if os.path.exists(p): files.append(p)
        files += sorted(glob.glob(ROOT + "/data/scripts/hoenn_*.inc"))
    tot = 0; nf = 0
    for f in files:
        t = open(f, encoding="utf-8").read(); n, c = process(t)
        if c:
            tot += c; nf += 1
            if not dry: open(f, "w", encoding="utf-8").write(n)
    print("paragraphs reflowed: %d in %d files%s" % (tot, nf, " (dry run)" if dry else ""))
main()
