#!/usr/bin/env python3
"""Seam renderer (Python 3.9).  Renders map A together with its connected neighbour B the way the engine draws it when the player stands on A:
B's blocks are drawn with A's tilesets (the engine only loads the current map's tilesets).  Usage:
  seam_render.py A B SIDE OUT.png [--rows N]      SIDE = direction of the connection on A (up/down/left/right); crops to N tiles around the seam."""
import json, re, struct, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hoenn_render as R
FR = Path(__file__).resolve().parent.parent

def layout(mapname):
    j = json.loads((FR / "data/maps" / mapname / "map.json").read_text())
    l = next(x for x in json.loads((FR / "data/layouts/layouts.json").read_text())["layouts"] if x.get("id") == j["layout"])
    blocks = [v for (v,) in struct.iter_unpack("<H", (FR / l["blockdata_filepath"]).read_bytes())]
    return j, l, blocks

def tsdir(sym):
    for pre in ("hns", "hoenn"):
        hp = FR / ("src/data/tilesets/%s_headers.h" % pre)
        if not hp.exists(): continue
        m = re.search(r"const struct Tileset %s =\s*\{(.*?)\};" % sym, hp.read_text(), re.S)
        if not m: continue
        body = m.group(1); f = lambda k: re.search(r"\.%s = (\w+)" % k, body).group(1)
        g = (FR / ("src/data/tilesets/%s_graphics.h" % pre)).read_text(); mm = (FR / ("src/data/tilesets/%s_metatiles.h" % pre)).read_text()
        td = re.search(r"%s\[\] = INCBIN_U32\(\"([^\"]+)/tiles" % f("tiles"), g).group(1)
        return FR / td, FR / re.search(r"%s\[\] = INCBIN_U16\(\"([^\"]+)/metatiles" % f("metatiles"), mm).group(1)
    raise SystemExit("tileset %s not found" % sym)

def sheet(sym):
    d, md = tsdir(sym)
    pal = [R.read_pal(d / "palettes" / ("%02d.pal" % i)) if (d / "palettes" / ("%02d.pal" % i)).exists() else [(0, 0, 0)] * 16 for i in range(16)]
    return R.read_tiles(d / "tiles.png"), (md / "metatiles.bin").read_bytes(), pal

def render(a, b, side, out, rows=14):
    ja, la, ba = layout(a); jb, lb, bb = layout(b)
    off = next(c["offset"] for c in ja["connections"] if c["map"] == jb["id"] and c["direction"] == side)
    (pt, pm, pp), (st, sm, sp) = sheet(la["primary_tileset"]), sheet(la["secondary_tileset"])
    meta = lambda mid: (lambda src, i: struct.unpack_from("<8H", src, i * 16) if (i + 1) * 16 <= len(src) else None)(*((pm, mid) if mid < 640 else (sm, mid - 640)))
    tile = lambda t: (pt[t] if t < len(pt) else None) if t < 640 else (st[t - 640] if t - 640 < len(st) else None)
    color = lambda p, i: (pp[p] if p < 7 else sp[p])[i]
    # canvas in A's block coords with margin; B placed by connection
    WA, HA, WB, HB = la["width"], la["height"], lb["width"], lb["height"]
    if side == "down": bx0, by0 = off, HA
    elif side == "up": bx0, by0 = off, -HB
    elif side == "right": bx0, by0 = WA, off
    else: bx0, by0 = -WB, off
    x0, y0 = min(0, bx0), min(0, by0); x1, y1 = max(WA, bx0 + WB), max(HA, by0 + HB)
    W, H = x1 - x0, y1 - y0
    blocks = [0x3FF] * (W * H)  # unused -> drawn then masked
    mask = np.zeros((H, W), bool)
    for y in range(HA):
        for x in range(WA): blocks[(y - y0) * W + x - x0] = ba[y * WA + x]; mask[y - y0, x - x0] = 1
    for y in range(HB):
        for x in range(WB): blocks[(y + by0 - y0) * W + x + bx0 - x0] = bb[y * WB + x]; mask[y + by0 - y0, x + bx0 - x0] = 1
    img, errs = R.draw(blocks, W, H, meta, tile, color)
    for y in range(H):
        for x in range(W):
            if not mask[y, x]: img[y*16:y*16+16, x*16:x*16+16] = 0
    # seam crop
    if side in ("down", "up"):
        sy = (HA if side == "down" else 0) - y0
        img = img[max(0, (sy - rows) * 16):(sy + rows) * 16]
    else:
        sx = (WA if side == "right" else 0) - x0
        img = img[:, max(0, (sx - rows) * 16):(sx + rows) * 16]
    Image.fromarray(img).resize((img.shape[1] * 2, img.shape[0] * 2), Image.NEAREST).save(out)
    bad = [e for e in errs if mask[e[1], e[0]]]
    print(out, "errors:", bad[:5], "offset", off, "size", W, H)

if __name__ == "__main__":
    rows = 14
    args = [x for x in sys.argv[1:]]
    if "--rows" in args: i = args.index("--rows"); rows = int(args[i + 1]); del args[i:i + 2]
    render(args[0], args[1], args[2], args[3], rows)
