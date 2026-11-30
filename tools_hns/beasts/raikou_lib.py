"""raikou_lib: edit_region with per-cell forced domains (fork A helper; lib.py untouched)."""
import sys; sys.path.insert(0, ".")
import lib
from lib import T


def edit_region2(layout_id, region, stamp, forced=None, extra_ids=(), log=lambda *a: None):
    forced = forced or {}
    l, blocks = lib.baseline_blocks(layout_id)
    W, H = l["width"], l["height"]
    pair = (l["primary_tileset"], l["secondary_tileset"])
    P = T.Pair(pair)
    x0, y0, x1, y1 = region
    ids_near = set()
    for y in range(max(0, y0 - 2), min(H, y1 + 3)):
        for x in range(max(0, x0 - 2), min(W, x1 + 3)):
            ids_near.add(blocks[y * W + x] & 0x3FF)
    ids_near |= {b & 0x3FF for b in stamp.values()} | set(extra_ids)
    dom = {}
    cur = {}
    for y in range(H):
        for x in range(W):
            c = blocks[y * W + x] & 0x3FF
            cur[(x, y)] = c
            dom[(x, y)] = sorted(ids_near) if (x0 <= x <= x1 and y0 <= y <= y1) else [c]
    for c, d in forced.items():
        dom[c] = sorted(d)
    for (x, y), r in stamp.items():
        dom[(x, y)] = [r & 0x3FF]
    pref = lambda c, v: 1 if v == cur[c] else 0
    ids = T.solve(P, W, H, dom, border=lib.read_border(l), pref=pref, log=log)
    out = list(blocks)
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            i = y * W + x
            if (x, y) in stamp:
                out[i] = stamp[(x, y)]
            elif ids[(x, y)] != (blocks[i] & 0x3FF):
                mid = ids[(x, y)]
                col, el = lib._guess_attr(P, mid, blocks, W, x, y)
                out[i] = lib.raw(mid, col, el)
    return l, out, blocks
