#!/usr/bin/env python3
"""Measure every .string line of data/scripts/hoenn_cast.inc (and region_link.inc Hoenn ship text) with the normal font's glyph widths. Message box text area = 208 px (26 tiles)."""
import re, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
src = open(ROOT + "/src/text.c").read()
m = re.search(r"sFontNormalLatinGlyphWidths\[\] =\s*\{(.*?)\};", src, re.S)
W = [int(x) for x in re.findall(r"\d+", m.group(1))]
cm = {}
for l in open(ROOT + "/charmap.txt", encoding="utf-8"):
    mm = re.match(r"'(.+?)'\s*=\s*([0-9A-Fa-f]{2})$", l.strip())
    if mm: cm.setdefault(mm.group(1), int(mm.group(2), 16))
names = {"{PLAYER}": 7 * 6 + 0}
bad = 0
for f in sys.argv[1:] or ["data/scripts/hoenn_cast.inc"]:
    for ln, line in enumerate(open(ROOT + "/" + f, encoding="utf-8"), 1):
        mm = re.match(r'\s*\.string "(.*)"', line)
        if not mm: continue
        s = mm.group(1)
        for seg in re.split(r"\\[nlp]|\$", s):
            w = 0; i = 0
            while i < len(seg):
                if seg.startswith("{PLAYER}", i): w += 7 * 8; i += 8; continue   # worst case 7-letter name, widest letters ~8px
                ch = seg[i]; i += 1
                code = cm.get(ch)
                w += W[code] if code is not None and code < len(W) else 8
            if w > 200:
                bad += 1; print("%s:%d width %d: %s" % (f, ln, w, seg))
print("lines over 200px:", bad)
