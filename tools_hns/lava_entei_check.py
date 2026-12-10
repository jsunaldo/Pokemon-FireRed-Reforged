#!/usr/bin/env python3
"""Validator for the Entei-chamber lava pools (exit code 1 on failure).
 1. Every lava-lava neighbour pair in the chamber must exist in the real Blackthorn Gym map (closed under horizontal mirror, vertical
    flip, and identical-pixel equivalence; fills/rocks count as one class)  -> no unseen tile pairs.
 2. Every lava cell side facing non-lava shows no lava pixels on its outer boundary line (no lava touching sand/wall/ledge).
 3. Seam report: worst boundary-pixel mismatch between neighbouring lava tiles.
 4. No plain-sand (901) tile with collision.   5. Every walkable tile is reachable from the entrance and every object/warp is reachable."""
import json, struct, sys
from collections import deque
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import lava_entei_rules as L, lava_entei_build as B
NEWD = Path("data/tilesets/secondary/mt_mortar_entei")
nr = L.renderer("data/tilesets/primary/general", NEWD)
allowed, cls = L.class_allowed()
AL = {(cls(a, fa), cls(b, fb), v) for (a, fa, b, fb, v) in allowed}
lay = {l["id"]: l for l in json.load(open("data/layouts/layouts.json"))["layouts"] if "id" in l}
c = lay["LAYOUT_MT_MORTAR_ENTEI_CHAMBER"]; W, H = c["width"], c["height"]
cb = [v for (v,) in struct.iter_unpack("<H", open(c["blockdata_filepath"], "rb").read())]
sev = len(open("data/tilesets/secondary/sevii_islands_123/metatiles.bin", "rb").read()) // 16
ids = lambda x, y: cb[y * W + x] & 0x3ff
isl = lambda x, y: 0 <= x < W and 0 <= y < H and ids(x, y) >= 640 + sev
rev = {B.NEW[n]: (n, B.ROLE[n]) for n in B.ROLE}
def tcls(mid):
    n, (g, fl) = rev[mid]
    return "F" if n in ("F", "F2", "ROCK", "ROCK2") else cls(g, fl)
bad = []; pairs = 0; worst = 0; cells = 0
def seam(a, b, vert):
    ea, eb = (a[15, :], b[0, :]) if vert else (a[:, 15], b[:, 0])
    return int(((ea != eb).any(axis=1) & ~(L.islava(ea) & L.islava(eb))).sum())
for y in range(H):
    for x in range(W):
        if not isl(x, y): continue
        cells += 1; a = nr(ids(x, y))
        for dx, dy, vert, side in ((1, 0, False, "E"), (0, 1, True, "S"), (-1, 0, False, "W"), (0, -1, True, "N")):
            if isl(x + dx, y + dy):
                if dx > 0 or dy > 0:
                    pairs += 1; b_ = nr(ids(x + dx, y + dy)); worst = max(worst, seam(a, b_, vert))
                    if (tcls(ids(x, y)), tcls(ids(x + dx, y + dy)), vert) not in AL:
                        bad.append(("UNSEEN pair", (x, y), rev[ids(x, y)][0], rev[ids(x + dx, y + dy)][0], "vert" if vert else "horiz"))
            else:
                e = {"N": a[0, :], "S": a[15, :], "W": a[:, 0], "E": a[:, 15]}[side]
                if L.islava(e).any(): bad.append(("lava on outer edge", (x, y), side))
print("%d lava cells, %d lava-lava pairs, worst seam mismatch %d px of 16, problems %d" % (cells, pairs, worst, len(bad)))
for b_ in bad[:25]: print("  ", b_)
sand = [(x, y) for y in range(H) for x in range(W) if ids(x, y) == 901 and (cb[y * W + x] >> 10) & 3]
print("blocked plain-sand tiles:", sand)
m = json.load(open("data/maps/MtMortar_EnteiChamber/map.json"))
pas = lambda x, y: 0 <= x < W and 0 <= y < H and not (cb[y * W + x] >> 10) & 3
seen = {(23, 23)}; q = deque(seen)
while q:
    x, y = q.popleft()
    for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        n = (x + d[0], y + d[1])
        if n not in seen and pas(*n): seen.add(n); q.append(n)
unreach = [(x, y) for y in range(H) for x in range(W) if pas(x, y) and (x, y) not in seen]
tg = [(o["x"], o["y"]) for o in m["object_events"]] + [(o["x"], o["y"]) for o in m["bg_events"]] + [(23, 22)]
badt = [t for t in tg if not any((t[0] + dx, t[1] + dy) in seen or t in seen for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
print("unreachable walkable tiles:", unreach, " unreachable objects/events:", badt)
ok = not bad and not sand and not unreach and not badt
print("OK" if ok else "FAIL"); sys.exit(0 if ok else 1)
