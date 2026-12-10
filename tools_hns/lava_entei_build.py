#!/usr/bin/env python3
"""Mt Mortar Entei chamber lava pools (v3-lava).
Builds secondary tileset data/tilesets/secondary/mt_mortar_entei = Sevii Islands 1-3 metatiles/palettes (the chamber's
existing cave look) + the HGSS/Blackthorn Gym animated lava metatiles (tile art, palette and lava animation are the real
game files, nothing redrawn), then rewrites the chamber map.bin with auto-tiled stepped pools.
Bottom rims / bottom inner corners are the Blackthorn top-rim pieces flipped vertically (metatile-entry flip only).
Palette: Blackthorn pal 12 -> slot 7 with the pale 'land' colour (index 1) set to the chamber sand so the rim has no pale box.
Idempotent: always rebuilds from the source tilesets / tools_hns/lava_entei_orig_map.bin."""
import json, os, shutil, struct
SEV = "data/tilesets/secondary/sevii_islands_123"; BG = "data/tilesets/secondary/hns_blackthorn_gym"; OUT = "data/tilesets/secondary/mt_mortar_entei"
PAL_MAP = {12: 7, 7: 8}
SAND = (208, 192, 128)
# name -> (Blackthorn metatile, vertical flip?)
ROLE = {"TL": (905, 0), "T": (906, 0), "TR": (907, 0), "L": (908, 0), "R": (913, 0), "F": (920, 0), "F2": (912, 0),
        "INW": (910, 0), "INE": (914, 0), "BL": (905, 1), "B": (906, 1), "BR": (907, 1), "ISW": (910, 1), "ISE": (914, 1),
        "ROCK": (917, 0), "ROCK2": (921, 0)}
names = list(ROLE)
base = len(open(SEV + "/metatiles.bin", "rb").read()) // 16
NEW = {n: 640 + base + i for i, n in enumerate(names)}

def flipv(es):
    f = lambda e: e ^ 0x0800
    return [f(es[2]), f(es[3]), f(es[0]), f(es[1]), f(es[6]), f(es[7]), f(es[4]), f(es[5])]

def build_tileset():
    os.makedirs(OUT + "/palettes", exist_ok=True)
    shutil.copy(BG + "/tiles.png", OUT + "/tiles.png")
    for i in range(16):
        src = (BG + "/palettes/12.pal") if i == 7 else (BG + "/palettes/07.pal") if i == 8 else (SEV + "/palettes/%02d.pal" % i)
        shutil.copy(src, OUT + "/palettes/%02d.pal" % i)
    p = OUT + "/palettes/07.pal"; L = open(p).read().split("\n")
    L[4] = "%d %d %d" % SAND                      # colour index 1 (pale land) -> sand
    open(p, "w").write("\n".join(L))
    m = bytearray(open(SEV + "/metatiles.bin", "rb").read()); a = bytearray(open(SEV + "/metatile_attributes.bin", "rb").read())
    bm = open(BG + "/metatiles.bin", "rb").read(); ba = open(BG + "/metatile_attributes.bin", "rb").read()
    for n in names:
        src, fl = ROLE[n]; k = src - 640
        es = list(struct.unpack_from("<8H", bm, k * 16))
        if fl: es = flipv(es)
        es = [(e & 0x0FFF) | (PAL_MAP.get(e >> 12, e >> 12) << 12) for e in es]
        m += struct.pack("<8H", *es); a += ba[k * 4:k * 4 + 4]
    open(OUT + "/metatiles.bin", "wb").write(m); open(OUT + "/metatile_attributes.bin", "wb").write(a)

def rows(spec):  # {y: (x0, x1)} -> set of cells
    return {(x, y) for y, (x0, x1) in spec.items() for x in range(x0, x1 + 1)}

# stepped pools (shapes found by search: every neighbouring tile pair exists in the Blackthorn Gym, see lava_entei_check.py)
HALL_L = {7: (8, 10), 8: (8, 11), 9: (8, 11), 10: (9, 11)}
HALL_R = {y: (28 - x1, 28 - x0) for y, (x0, x1) in HALL_L.items()}      # mirrored about x=14, the Entei approach
MID = {14: (18, 20), 15: (17, 20), 16: (17, 20), 17: (17, 19)}
SW = {24: (4, 6), 25: (4, 7), 26: (4, 8), 27: (5, 8), 28: (6, 8)}
POOLS = [HALL_L, HALL_R, MID, SW]
ROCKS = {(9, 8): "ROCK", (19, 8): "ROCK2", (18, 16): "ROCK2", (6, 26): "ROCK"}     # lava rocks, only on fill cells

def autotile(cells):
    out = {}
    for (x, y) in sorted(cells):
        lv = lambda dx, dy: (x + dx, y + dy) in cells
        N, S, W, E = (not lv(*d) for d in ((0, -1), (0, 1), (-1, 0), (1, 0)))
        nw, ne, sw, se = (not lv(*d) for d in ((-1, -1), (1, -1), (-1, 1), (1, 1)))
        key = (N, S, W, E)
        tbl = {(1, 0, 0, 0): "T", (0, 1, 0, 0): "B", (0, 0, 1, 0): "L", (0, 0, 0, 1): "R", (1, 0, 1, 0): "TL", (1, 0, 0, 1): "TR",
               (0, 1, 1, 0): "BL", (0, 1, 0, 1): "BR"}
        if key == (0, 0, 0, 0):
            d = [n for n, v in (("INW", nw), ("INE", ne), ("ISW", sw), ("ISE", se)) if v]
            if len(d) > 1: raise ValueError("pool cell %s has several inner corners %s" % ((x, y), d))
            r = d[0] if d else "F"
        else:
            r = tbl.get(tuple(map(int, key)))
            if r is None: raise ValueError("pool cell %s has unsupported edge combo %s" % ((x, y), key))
            # corner-of-a-step guards: an edge piece also needs the diagonals on its own side to be sane
            if r == "T" and (sw or se) and not (W or E): raise ValueError("cell %s: T with a land diagonal on the far side" % ((x, y),))
        out[(x, y)] = r
    return out

def build_map():
    lay = [l for l in json.load(open("data/layouts/layouts.json"))["layouts"] if l.get("id") == "LAYOUT_MT_MORTAR_ENTEI_CHAMBER"][0]
    W = lay["width"]; p = lay["blockdata_filepath"]
    b = [v for (v,) in struct.iter_unpack("<H", open("tools_hns/lava_entei_orig_map.bin", "rb").read())]
    FLOOR = 901
    def put(x, y, mid, coll): b[y * W + x] = (b[y * W + x] & 0xF000) | (coll << 10) | mid
    for x in range(4, 24): put(x, 29, FLOOR, 0)           # real floor row 29 (was floor art with collision)
    for (x0, x1, ys) in ((17, 23, (14, 15)), (12, 24, (23, 24))):   # old shallow-water ponds -> plain floor
        for y in ys:
            for x in range(x0, x1 + 1): put(x, y, FLOOR, 0)
    g = {}
    for pool in POOLS: g.update(autotile(rows(pool)))
    for c, r in ROCKS.items():
        assert g[c] == "F", (c, g[c]); g[c] = r
    for (x, y), r in g.items(): put(x, y, NEW[r], 1)
    open(p, "wb").write(b"".join(struct.pack("<H", v) for v in b))
    return g

if __name__ == "__main__":
    build_tileset(); g = build_map(); print("ids", NEW, "lava blocks", len(g))
    print("C repair rows:", ", ".join("{%d,%d,%d}" % (y, min(x for (x, yy) in g if yy == y), max(x for (x, yy) in g if yy == y)) for y in sorted({y for _, y in g})))
