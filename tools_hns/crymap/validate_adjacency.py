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

if __name__ == "__main__":
    lid = sys.argv[1] if len(sys.argv) > 1 else "LAYOUT_ROUTE28"
    f = flags(lid)
    for x, y, d, a, b in f: print("(%d,%d) %s  %d -> %d  never seen in originals" % (x, y, d, a, b))
    print("%s: %d unseen adjacent pair(s)" % (lid, len(f)))
    sys.exit(1 if f else 0)
