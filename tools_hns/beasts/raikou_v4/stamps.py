"""Vanilla stamps (exact ids) and a helper to paint them into a class grid + fixed map."""
import sys; sys.path.insert(0, ".")
import ctxdom as C
from ctxdom import kit
VL = kit.vanilla_layouts()
def grab(lid, x0, y0, w, h):
    l = VL[lid]
    return [[l.blocks[(y0 + j) * l.W + x0 + i] & 0x3FF for i in range(w)] for j in range(h)]
STAMPS = {
    # Route 45 corridor-end stairs: grass corridor (walls 072 | 075) -> step row 0B2 079 089 091 079 07D -> sand below
    "r45_stair": ("v3:LAYOUT_ROUTE45", 6, 24, 6, 4),
    # MtSilver_MountainSide 2x2 stair flight from an E-W upper path down into a corridor
    # Route 45 2-wide grass corridor -> step row 090 089 091 079 079 0B3 -> walled 5-wide lower corridor (right wall 088)
    "r45_stair_b": ("v3:LAYOUT_ROUTE45", 20, 26, 7, 3),
    "ms_stair": ("v3:LAYOUT_MT_SILVER_MOUNTAIN_SIDE", 26, 8, 7, 6),
}
def paint(g, fixed, name, x, y):
    ids = grab(*STAMPS[name])
    for j, row in enumerate(ids):
        for i, m in enumerate(row):
            fixed[(x + i, y + j)] = m
            g[y + j][x + i] = {"#": "#", ".": ".", "g": "g", "S": "S", "L": "L", "d": "d", "D": "D"}.get(C.cls(m), "#")
    return ids
if __name__ == "__main__":
    for n in STAMPS:
        print(n)
        for r in grab(*STAMPS[n]): print("  " + " ".join(f"{m:03X}" for m in r))
