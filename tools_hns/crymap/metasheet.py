#!/usr/bin/env python3
"""Contact sheet of the metatiles a layout uses: python3 metasheet.py MapName out.png [cols]   (labels: id, behaviour hex, T=terrain, c=map collision, count)"""
import sys
from collections import Counter
import numpy as np
from PIL import Image, ImageDraw
import crylib as C

def sheet(name, out, cols=14, zoom=3, ids=None):
    j, l, blocks = C.our_load(name)
    P = C.H.sheet(C.H.fr_paths(l["primary_tileset"])); S = C.H.sheet(C.H.fr_paths(l["secondary_tileset"]))
    cnt = Counter(b & 0x3ff for b in blocks); colc = {}
    for b in blocks: colc.setdefault(b & 0x3ff, Counter())[(b >> 10) & 3] += 1
    C._attr_tables(); at = C._AT or C._attr_tables().Attrs()
    ids = ids or sorted(cnt)
    cw, chh = 16 * zoom + 6, 16 * zoom + 24
    rows = (len(ids) + cols - 1) // cols
    im = Image.new("RGB", (cols * cw, rows * chh), (40, 40, 40)); d = ImageDraw.Draw(im)
    for i, m in enumerate(ids):
        img, errs = C.H.build(P, S, [m], 1, 1)
        t = Image.fromarray(img).resize((16 * zoom, 16 * zoom), Image.NEAREST)
        x, y = (i % cols) * cw, (i // cols) * chh
        im.paste(t, (x + 3, y + 12))
        a = at.get(l, m)
        d.text((x + 2, y), "%d" % m, fill=(255, 255, 255))
        d.text((x + 2, y + 12 + 16 * zoom), "b%02x t%d c%s" % (a & 0x1ff, (a >> 9) & 31, "/".join(str(k) for k in colc.get(m, {0: 0}))), fill=(255, 220, 0))
    im.save(out); return ids

if __name__ == "__main__":
    sheet(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 14)
