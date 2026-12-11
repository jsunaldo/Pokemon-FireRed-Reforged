#!/usr/bin/env python3
"""Tile-adjacency validator: flags every right/down metatile pair in a layout that never occurs in the ORIGINAL layouts that share its tileset(s).
Usage: validate_adjacency.py LAYOUT_ID [--ids file.bin W H] ... prints flagged cells; exit 1 if any.  Originals = every other layout with the same
primary tileset (primary-only pairs) / same primary+secondary (pairs touching a secondary id), plus the pre-rebuild Route 28 for LAYOUT_ROUTE28."""
import struct, sys
from pathlib import Path
import corpus as K, crylib as C

SP = Path("/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/crymap")
OLD28 = SP / "route28_orig_map.bin"

def tables_for(lid):
    L = {l["id"]: l for l in K.layouts()}[lid]
    extra = []
    if lid == "LAYOUT_ROUTE28" and OLD28.exists():
        extra.append((67, 36, [v & 0x3FF for (v,) in struct.iter_unpack("<H", OLD28.read_bytes())]))
    return L, K.learn(lid, L["primary_tileset"], L["secondary_tileset"], extra)

def flags(lid, ids=None):
    L, (right, down) = tables_for(lid)
    W, H = L["width"], L["height"]
    ids = ids or K.read(L)
    out = []
    for y in range(H):
        for x in range(W):
            a = ids[y * W + x]
            if x + 1 < W and (a, ids[y * W + x + 1]) not in right: out.append((x, y, "R", a, ids[y * W + x + 1]))
            if y + 1 < H and (a, ids[(y + 1) * W + x]) not in down: out.append((x, y, "D", a, ids[(y + 1) * W + x]))
    return out

# v5: the v4 "explained" whitelist (49 entries) is gone.  That list is how broken seams (a cliff face running past its own edge, trees against
# facades) got through.  Every unseen pair now fails the run; a pair may only be listed here after the USER has looked at a crop of it and ruled
# on it.  Rectangles are (x0, y0, x1, y1, reason) in layout tiles.
EXPLAINED = {}


def explain(lid, flag):
    x, y, d, a, b = flag
    cells = [(x, y), (x + 1, y) if d == "R" else (x, y + 1)]
    for x0, y0, x1, y1, why in EXPLAINED.get(lid, []):
        if any(x0 <= cx <= x1 and y0 <= cy <= y1 for cx, cy in cells): return why
    return None


if __name__ == "__main__":
    lid = sys.argv[1] if len(sys.argv) > 1 else "LAYOUT_ROUTE28"
    f = flags(lid)
    bad = 0
    for fl in f:
        x, y, d, a, b = fl; why = explain(lid, fl)
        if why: print("(%d,%d) %s  %d -> %d  EXPLAINED: %s" % (x, y, d, a, b, why))
        else: print("(%d,%d) %s  %d -> %d  UNEXPLAINED" % (x, y, d, a, b)); bad += 1
    print("%s: %d unseen adjacent pair(s), %d explained, %d unexplained" % (lid, len(f), len(f) - bad, bad))
    sys.exit(1 if bad else 0)
