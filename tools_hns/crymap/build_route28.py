#!/usr/bin/env python3
"""Rebuild Route 28 (layout LAYOUT_ROUTE28) block-for-block from Crystal's Route 28.

Crystal 20x9 blocks = 40x18 steps; one step = one of our metatiles.  The Crystal step grid (terrain classes from crylib.cry_fine) is
turned into HnS metatiles with a small autotiler (grass/sand/tall grass, tree masses, mountain rim, pond rim, ledges) plus two
copied buildings (the celebrity's house and the Reception Gate) taken verbatim from the pre-rebuild layout.
Usage: build_route28.py [--orig ORIG_MAP_BIN]    (rewrites data/layouts/Route28/map.bin and the layout size in layouts.json)"""
import json, struct, sys
from pathlib import Path
import crylib as C

ROOT = C.FR
ORIG = Path(sys.argv[sys.argv.index("--orig") + 1]) if "--orig" in sys.argv else ROOT / "data/layouts/Route28/map.bin"
OW = 67
W, H = 40, 18
HOUSE_DOOR = (7, 3); GATE_DOOR = (33, 5); SIGN = (28, 6); ITEM = (25, 2)


def pack(mid, col, elev): return mid | (col << 10) | (elev << 12)
GROUND = (0, 3)      # collision, elevation
SOLID = (1, 0)
WATER = (0, 1)


def main():
    orig = [v for (v,) in struct.iter_unpack("<H", ORIG.read_bytes())]
    oc = lambda x, y: orig[y * OW + x]
    g, _ = C.cry_fine("Route28")
    g = [row[:] for row in g]
    # ledge face goes on the wall row under the hop row; hop row becomes ground
    for y in range(H - 1):
        for x in range(W):
            if g[y][x] == "ledge" and g[y + 1][x] in ("tree", "rock"):
                g[y][x] = "grass"; g[y + 1][x] = "ledge2"
    for y in range(H):
        for x in range(W):
            if g[y][x] == "door": g[y][x] = "grass"
            if g[y][x] == "ice": g[y][x] = "path"
    g[ITEM[1]][ITEM[0]] = "grass"
    # buildings
    bld = {}
    for dy in range(4):                      # house 5x4, original (19..23, 6..9), door at index 1
        for dx in range(5):
            bld[(HOUSE_DOOR[0] - 1 + dx, HOUSE_DOOR[1] - 3 + dy)] = oc(19 + dx, 6 + dy)
    for dy in range(7):                      # gate 9x7, original (49..57, 7..13), door at index (4, 5)
        for dx in range(9):
            bld[(GATE_DOOR[0] - 4 + dx, GATE_DOOR[1] - 5 + dy)] = oc(49 + dx, 7 + dy)
    for (x, y) in bld: g[y][x] = "bld"
    g[SIGN[1]][SIGN[0]] = "sign"
    # small path bits -> grass
    seen = set()
    for y in range(H):
        for x in range(W):
            if g[y][x] == "path" and (x, y) not in seen:
                comp, st = [], [(x, y)]; seen.add((x, y))
                while st:
                    a, b = st.pop(); comp.append((a, b))
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        n = (a + dx, b + dy)
                        if 0 <= n[0] < W and 0 <= n[1] < H and n not in seen and g[n[1]][n[0]] == "path": seen.add(n); st.append(n)
                if len(comp) < 6:
                    for a, b in comp: g[b][a] = "grass"
    at = lambda x, y: g[y][x] if 0 <= x < W and 0 <= y < H else "rock"
    isopen = lambda c: c in ("grass", "tall", "path", "water", "ledge", "ledge2", "sign")
    out = [0] * (W * H)
    for y in range(H):
        for x in range(W):
            c = g[y][x]; v = None
            if c == "bld": v = oc(0, 0) and None
            elif c == "grass": v = pack((0 if y % 2 else 8) + (x % 2), *GROUND)
            elif c == "tall": v = pack(13, *GROUND)
            elif c == "sign": v = pack(2, *SOLID)
            elif c == "ledge2":
                l, r = at(x - 1, y) != "ledge2", at(x + 1, y) != "ledge2"
                v = pack(176 if l and not r else 177 if r and not l else 135, *SOLID)
            elif c == "path":
                n, s, w, e = (at(x, y - 1) != "path", at(x, y + 1) != "path", at(x - 1, y) != "path", at(x + 1, y) != "path")
                row = 208 if n else 224 if s else 216
                col = 0 if w else 2 if e else 1
                v = pack(row + col, *GROUND)
            elif c == "water":
                n, s, w, e = (at(x, y - 1) != "water", at(x, y + 1) != "water", at(x - 1, y) != "water", at(x + 1, y) != "water")
                t = 432
                if n and w: t = 421
                elif n and e: t = 423
                elif n: t = 422
                elif s and w: t = 429
                elif s and e: t = 431
                elif s: t = 430
                elif w: t = 616
                elif e: t = 617
                v = pack(t, *WATER)
            elif c == "tree":
                a = lambda dx, dy: at(x + dx, y + dy) == "tree"
                xs = x
                while xs > 0 and at(xs - 1, y) == "tree": xs -= 1
                xe = x
                while xe < W - 1 and at(xe + 1, y) == "tree": xe += 1
                k = x - xs; left, right = x == xs, x == xe
                up, up2, dn = a(0, -1), a(0, -2), a(0, 1)
                if not up and not dn: t = 343
                elif not up: t = 26 if k % 2 == 0 else 27
                elif not up2: t = 18 if left else 19 if right else (21 if k % 2 else 20)
                elif not dn: t = 34 if left else 35 if right else (37 if k % 2 else 36)
                else: t = 30 if left else 31 if right else (29 if k % 2 else 28)
                v = pack(t, *SOLID)
            else:   # rock
                n, s, w, e = (isopen(at(x, y - 1)), isopen(at(x, y + 1)), isopen(at(x - 1, y)), isopen(at(x + 1, y)))
                near = any(isopen(at(x + dx, y + dy)) for dx in range(-2, 3) for dy in range(-2, 3))
                tbl = {(1, 0, 0, 0): 105, (0, 1, 0, 0): 121, (0, 0, 1, 0): 112, (0, 0, 0, 1): 114, (1, 0, 0, 1): 106, (1, 0, 1, 0): 104,
                       (0, 1, 0, 1): 122, (0, 1, 1, 0): 120}
                t = tbl.get((int(n), int(s), int(w), int(e)), 124 if near else 113)
                v = pack(t, *SOLID)
            out[y * W + x] = v
    for (x, y), v in bld.items(): out[y * W + x] = v
    (ROOT / "data/layouts/Route28/map.bin").write_bytes(struct.pack("<%dH" % (W * H), *out))
    lj = json.loads((ROOT / "data/layouts/layouts.json").read_text())
    for l in lj["layouts"]:
        if l.get("id") == "LAYOUT_ROUTE28": l["width"], l["height"] = W, H
    (ROOT / "data/layouts/layouts.json").write_text(json.dumps(lj, indent=2) + "\n")
    print("wrote", W, H)


main()
