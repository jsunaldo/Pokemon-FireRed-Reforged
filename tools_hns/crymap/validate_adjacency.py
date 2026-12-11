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

# Explained flags.  A flag is explained only when one of its two cells lies in a rectangle below; each rectangle states why the pair cannot be learned.
# Rectangles are (x0, y0, x1, y1, reason) in layout tiles.  Anything else is an unexplained defect and fails the run.
EXPLAINED = {
    "LAYOUT_ROUTE28": [
        (6, 4, 10, 8, "Celebrity house + flower-bed row, copied verbatim from the original Route 28; its secondary-tileset ids only ever occurred inside the old ring"),
        (29, 4, 37, 11, "Reception Gate (building, bush flanks 343, ground apron/sand block), copied verbatim from the original Route 28; same reason"),
        (28, 10, 28, 10, "Route 28 sign (tile 2) placed beside the gate; the original sign sat inside the old ring"),
        (1, 6, 1, 6, "Crystal has a one-cell tree row above the grass row that fronts a tree group; the single-cell tree (tile 5) over the group's crown fringe (15) never occurs in the originals (HnS trees are 2 cells wide, so a 1-wide tree must use tile 5)"),
        (3, 6, 3, 6, "same: single-cell tree (5) over crown fringe (15)"),
        (23, 6, 23, 6, "same: single-cell tree (5) over crown fringe (15)"),
        (25, 6, 25, 6, "same: single-cell tree (5) over crown fringe (15); this cell also holds the hidden Rare Candy, which Crystal places on a tree cell"),
        (14, 9, 14, 9, "Crystal's one-cell tree row sits directly over the L ledge's vertical lip; tile 5 over lip 131 never occurs (131 only ever sits under a full tree-group bottom)"),
        (20, 11, 20, 11, "Crystal's single-cell tree row sits directly over the small pond's rim; tile 5 over pond corner 421 never occurs"),
        (18, 6, 19, 7, "user ruling: Crystal draws the mountain corner at Crystal (19,3) wrongly; ours keeps the cliff corner with grass, whose neighbour pairs differ from the original layouts"),
        (25, 9, 25, 9, "two of Crystal's tree blocks abut side by side with different vertical extents; HnS has no seam piece between a right-edge canopy (19) and a left-edge canopy (18)"),
        (17, 10, 17, 11, "Crystal's one-cell gravel gap between the two runs of the north ledge: no HnS sand tile is ever placed between two ledge caps, so the ground there is an unseen pair"),
        (30, 12, 31, 13, "Crystal's lone ledge cap sits against gravel on its left and a tree block on its right: ledge cap 176 next to sand (224/217) or canopy 18 never occurs in the originals"),
        (19, 16, 19, 16, "user point 4: Crystal's centre tree block touches the lake; tree group top-right (27) beside pond corner 421 never occurs in the originals"),
        (29, 3, 29, 3, "NW cliff end cap above the gate roof row: neighbours the copied gate roof"),
    ],
}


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
