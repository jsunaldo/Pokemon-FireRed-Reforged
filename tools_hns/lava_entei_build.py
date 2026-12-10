#!/usr/bin/env python3
"""Mt Mortar Entei chamber lava pools (v3-lava).
Builds secondary tileset data/tilesets/secondary/mt_mortar_entei = Sevii Islands 1-3 metatiles/palettes (the chamber's
existing cave look) + the HGSS/Blackthorn Gym animated lava metatiles (tile art, palette and lava animation are the real
game files, nothing redrawn), then rewrites the chamber map.bin.  Idempotent: always rebuilds from the source tilesets."""
import json, os, shutil, struct
SEV = "data/tilesets/secondary/sevii_islands_123"; BG = "data/tilesets/secondary/hns_blackthorn_gym"; OUT = "data/tilesets/secondary/mt_mortar_entei"
PAL_MAP = {12: 7, 7: 8}   # Blackthorn palette -> slot in the new tileset (chamber itself only uses Sevii pal 12)
# Blackthorn metatile -> role (911/918 corner pieces have a stray lava seam outside the gym, so the bottom corners reuse the edge pieces)
ROLE = {"TL": 905, "T": 906, "TR": 907, "L": 908, "R": 913, "B": 909, "F": 920, "F2": 912, "ROCK": 917, "ROCK2": 921}
names = list(ROLE)
base = len(open(SEV + "/metatiles.bin", "rb").read()) // 16          # 285
NEW = {n: 640 + base + i for i, n in enumerate(names)}

def build_tileset():
    os.makedirs(OUT + "/palettes", exist_ok=True)
    shutil.copy(BG + "/tiles.png", OUT + "/tiles.png")
    for i in range(16):
        src = (BG + "/palettes/12.pal") if i == 7 else (BG + "/palettes/07.pal") if i == 8 else (SEV + "/palettes/%02d.pal" % i)
        shutil.copy(src, OUT + "/palettes/%02d.pal" % i)
    m = bytearray(open(SEV + "/metatiles.bin", "rb").read()); a = bytearray(open(SEV + "/metatile_attributes.bin", "rb").read())
    bm = open(BG + "/metatiles.bin", "rb").read(); ba = open(BG + "/metatile_attributes.bin", "rb").read()
    for n in names:
        k = ROLE[n] - 640
        es = list(struct.unpack_from("<8H", bm, k * 16))
        es = [(e & 0x0FFF) | (PAL_MAP.get(e >> 12, e >> 12) << 12) for e in es]
        m += struct.pack("<8H", *es); a += ba[k * 4:k * 4 + 4]
    open(OUT + "/metatiles.bin", "wb").write(m); open(OUT + "/metatile_attributes.bin", "wb").write(a)

def pool(grid, x0, y0, w, h, extras=None):
    """Lava pool (rim pieces on the outside edge, impassable) of w x h blocks."""
    for dy in range(h):
        for dx in range(w):
            top, bot, lef, rig = dy == 0, dy == h - 1, dx == 0, dx == w - 1
            r = ("TL" if lef else "TR" if rig else "T") if top else ("L" if lef else "R" if rig else "B") if bot else ("L" if lef else "R" if rig else "F")
            if r == "F" and (dx + dy) % 5 == 2: r = "F2"
            grid[(x0 + dx, y0 + dy)] = r
    for (dx, dy, r) in (extras or []): grid[(x0 + dx, y0 + dy)] = r

def build_map():
    lay = [l for l in json.load(open("data/layouts/layouts.json"))["layouts"] if l.get("id") == "LAYOUT_MT_MORTAR_ENTEI_CHAMBER"][0]
    W = lay["width"]; p = lay["blockdata_filepath"]
    orig = "tools_hns/lava_entei_orig_map.bin"
    if not os.path.exists(orig): shutil.copy(p, orig)
    b = [v for (v,) in struct.iter_unpack("<H", open(orig, "rb").read())]
    FLOOR = 901
    def put(x, y, mid, coll): b[y * W + x] = (b[y * W + x] & 0xF000) | (coll << 10) | mid
    # 1. real floor row 29 (was floor art with collision)
    for x in range(4, 24): put(x, 29, FLOOR, 0)
    # 2. old shallow-water ponds -> plain floor (they become lava below / are replaced)
    for (x0, x1, ys) in ((17, 23, (14, 15)), (12, 24, (23, 24))):
        for y in ys:
            for x in range(x0, x1 + 1): put(x, y, FLOOR, 0)
    g = {}
    pool(g, 8, 7, 3, 4, [(1, 1, "ROCK")]); pool(g, 18, 7, 3, 4, [(1, 2, "ROCK2")])      # flanking the hall that leads to Entei
    pool(g, 17, 14, 7, 3)                                                                # mid cavern, replaces the pond
    pool(g, 13, 23, 9, 2)                                                                # lower cavern, beside the entrance
    for (x, y), r in g.items(): put(x, y, NEW[r], 1)
    open(p, "wb").write(b"".join(struct.pack("<H", v) for v in b))
    return g

if __name__ == "__main__":
    build_tileset(); g = build_map(); print("ids", NEW, "lava blocks", len(g))
