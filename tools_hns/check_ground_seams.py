#!/usr/bin/env python3
"""check_ground_seams.py - ground-art seam lint for the Johto overworld maps (Python 3.9, read-only; exit 1 on any finding not allowlisted).

For every pair of horizontally / vertically adjacent metatile cells, the 1-px strips on each side of the shared border are compared.  Each
border pixel is classed LIGHT path, DARK grass, or other (trees, buildings, water, the soft anti-aliased edge colour ...).  A border is a SEAM
when a contiguous run of >= MINRUN px is light on one side and dark on the other.  This is exactly the bug from the New Bark move
(planter tile 0x2ff, light-edged, sitting on dark grass where 0x2fd was needed; a path-strip end whose rounded corner was lost).
Colours are calibrated from the real tiles: New Bark light path tiles 0x0bd-0x0cf and grass 0x000/0x001/0x008/0x009 render
light (160,224,192) / dark (112,200,160); Azalea's palette uses dark (112,192,160).
The "hard notch inside one tile" case is NOT checked separately: it was not reliably separable from intended square art, and in practice
the lost corner shows up as a seam against the neighbouring cell (see New Bark (6,22) in the proof).
Allowlist: tools_hns/ground_seams_ignore.json {"ignore":[{"map","x","y","side"(opt: right|down),"reason"}]}; every entry needs a reason.
Usage: check_ground_seams.py [--maps NAME ...] [--png out.png] [-v]      (default = every Johto outdoor map)
       check_ground_seams.py --bin <map.bin> --maps NewBarkTown   (check an alternative block file, for proofs)"""
import json, struct, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "crymap"))
import crylib as C  # noqa: E402

FR = C.FR
IGNORE = HERE / "ground_seams_ignore.json"
LIGHT = [(160, 224, 192)]
DARK = [(112, 200, 160), (112, 192, 160)]
MINRUN = 4
JOHTO_GROUP = "gMapGroup_JohtoHnS"


def classify(img):
    """-> int8 array same HxW: 1 light, 2 dark, 0 other"""
    out = np.zeros(img.shape[:2], np.int8)
    for c in LIGHT: out[np.all(img == c, axis=2)] = 1
    for c in DARK: out[np.all(img == c, axis=2)] = 2
    return out


def runs(a, b):
    """a, b: 1-D class strips. yield (start, end) of runs (len >= MINRUN) where one is light, the other dark"""
    bad = ((a == 1) & (b == 2)) | ((a == 2) & (b == 1))
    i, n = 0, len(bad)
    while i < n:
        if bad[i]:
            j = i
            while j < n and bad[j]: j += 1
            if j - i >= MINRUN: yield i, j
            i = j
        else: i += 1


def render(name, binpath=None):
    j, l, blocks = C.our_load(name)
    if binpath:
        blocks = [v for (v,) in struct.iter_unpack("<H", Path(binpath).read_bytes())]
        img, _ = C.H.build(C.H.sheet(C.H.fr_paths(l["primary_tileset"])), C.H.sheet(C.H.fr_paths(l["secondary_tileset"])), blocks, l["width"], l["height"])
    else:
        img = C.our_render(name)
    return img, l, blocks


def analyse(name, binpath=None):
    """-> list of (x, y, side, a, b, t0, t1, tileA, tileB); (x, y) = the left/top cell, side right|down"""
    img, l, blocks = render(name, binpath)
    W, H = l["width"], l["height"]
    cl = classify(img)
    out = []
    for y in range(H):
        for x in range(W):
            if x + 1 < W:
                a, b = cl[y * 16:y * 16 + 16, x * 16 + 15], cl[y * 16:y * 16 + 16, x * 16 + 16]
                for s, e in runs(a, b): out.append((x, y, "right", s, e, blocks[y * W + x] & 0x3ff, blocks[y * W + x + 1] & 0x3ff))
            if y + 1 < H:
                a, b = cl[y * 16 + 15, x * 16:x * 16 + 16], cl[y * 16 + 16, x * 16:x * 16 + 16]
                for s, e in runs(a, b): out.append((x, y, "down", s, e, blocks[y * W + x] & 0x3ff, blocks[(y + 1) * W + x] & 0x3ff))
    return out, img


def johto_maps():
    names = json.loads((FR / "data/maps/map_groups.json").read_text())[JOHTO_GROUP]
    res = []
    for n in names:
        p = FR / "data/maps" / n / "map.json"
        if p.exists() and json.loads(p.read_text()).get("map_type") in ("MAP_TYPE_ROUTE", "MAP_TYPE_TOWN", "MAP_TYPE_CITY"): res.append(n)
    return res


def load_ignore():
    if not IGNORE.exists(): return []
    rules = json.loads(IGNORE.read_text()).get("ignore", [])
    for r in rules: assert r.get("reason"), "ground_seams_ignore.json entry without a reason: %r" % r
    return rules


def ignored(rules, name, f):
    return any(r["map"] == name and r.get("x") == f[0] and r.get("y") == f[1] and r.get("side", f[2]) == f[2] for r in rules)


def draw_png(img, finds, path):
    from PIL import Image, ImageDraw
    im = Image.fromarray(img).convert("RGB"); d = ImageDraw.Draw(im)
    for (x, y, side, s, e, ta, tb) in finds:
        if side == "right": d.rectangle([x * 16 + 8, y * 16 + s, x * 16 + 24, y * 16 + e - 1], outline=(255, 0, 0))
        else: d.rectangle([x * 16 + s, y * 16 + 8, x * 16 + e - 1, y * 16 + 24], outline=(255, 0, 0))
    im.save(path)


def main(argv):
    maps, png, binp, verbose = [], None, None, "-v" in argv
    i = 0
    while i < len(argv):
        if argv[i] == "--maps":
            i += 1
            while i < len(argv) and not argv[i].startswith("-"): maps.append(argv[i]); i += 1
            continue
        if argv[i] == "--png": png = argv[i + 1]; i += 1
        elif argv[i] == "--bin": binp = argv[i + 1]; i += 1
        i += 1
    maps = maps or johto_maps()
    rules = load_ignore()
    total = 0
    for n in maps:
        finds, img = analyse(n, binp)
        real = [f for f in finds if not ignored(rules, n, f)]
        for f in real:
            print("SEAM %s (%d,%d) %s px %d-%d  tiles 0x%03x | 0x%03x" % ((n,) + f[:3] + (f[3], f[4 - 0] - 1, f[5], f[6])))
        total += len(real)
        if png and (len(maps) == 1): draw_png(img, real, png)
    print("check_ground_seams: %d maps, %d seam(s)%s" % (len(maps), total, "" if total else " - clean"))
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
