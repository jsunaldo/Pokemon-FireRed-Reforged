#!/usr/bin/env python3
"""Render the 8 Trainer Hill maps the way the GAME composes them (src/field_camera.c DrawMetatile) rather than as a flat bottom+top:
  NORMAL  : BG3 = garbage tile 0x3014 (primary tile 20, palette 3), BG1 = bottom layer, BG2 = top layer
  COVERED : BG3 = bottom layer, BG1 = top layer
  SPLIT   : BG3 = bottom layer, BG2 = top layer
Compose BG3 < BG1 < BG2 over the backdrop (primary palette 0 colour 0).  3 border blocks are drawn around each map.
Pixels where the garbage tile is what ends up on screen are painted solid red and counted.  Output: screens_thill/renders/*.png (2x).
Exit 1 if any garbage pixel is visible."""
import os, sys, json, struct, pathlib
WT = pathlib.Path(__file__).resolve().parent.parent.parent
os.environ["HOENN_FR"] = str(WT)
sys.path.insert(0, str(WT / "tools_hns"))
import hns_render as H
H.FR = WT
import numpy as np
from PIL import Image
LJ = {l["id"]: l for l in json.loads((WT / "data/layouts/layouts.json").read_text())["layouts"] if "id" in l}
OUT = WT / "screens_thill/renders"; OUT.mkdir(parents=True, exist_ok=True)
PAD = 3
total = 0
for n in ("Courtyard", "Entrance", "1F", "2F", "3F", "4F", "Roof", "Elevator"):
    L = LJ["LAYOUT_TRAINER_HILL_" + n.upper()]
    P = H.sheet(H.fr_paths(L["primary_tileset"])); S = H.sheet(H.fr_paths(L["secondary_tileset"]))
    PA = (H.fr_paths(L["primary_tileset"]) / "metatile_attributes.bin").read_bytes(); SA = (H.fr_paths(L["secondary_tileset"]) / "metatile_attributes.bin").read_bytes()
    W, Ht = L["width"], L["height"]
    blocks = struct.unpack("<%dH" % (W * Ht), (WT / L["blockdata_filepath"]).read_bytes())
    border = struct.unpack("<%dH" % (L["border_width"] * L["border_height"]), (WT / L["border_filepath"]).read_bytes())
    def pal(p, i): return (P[2][p] if p < 7 else S[2][p])[i]
    def tile(t): return P[0][t] if t < 640 else S[0][t - 640]
    def meta(mid):
        src, A, i = (P[1], PA, mid) if mid < 640 else (S[1], SA, mid - 640)
        if (i + 1) * 16 > len(src): return None, 0
        return struct.unpack_from("<8H", src, i * 16), (struct.unpack_from("<I", A, i * 4)[0] >> 29) & 3
    GW, GH = W + 2 * PAD, Ht + 2 * PAD
    layers = {k: (np.zeros((GH * 16, GW * 16, 3), np.uint8), np.zeros((GH * 16, GW * 16), bool)) for k in (3, 1, 2)}
    garbage = np.zeros((GH * 16, GW * 16), bool)
    def put(layer, ents, bx, by, isg=False):
        img, m = layers[layer]
        for k, e in enumerate(ents):
            t, hf, vf, p = e & 0x3FF, (e >> 10) & 1, (e >> 11) & 1, e >> 12
            px = tile(t)
            if hf: px = px[:, ::-1]
            if vf: px = px[::-1, :]
            y0, x0 = by * 16 + (k // 2) * 8, bx * 16 + (k % 2) * 8
            for yy in range(8):
                for xx in range(8):
                    ix = int(px[yy, xx])
                    if ix == 0: continue
                    img[y0 + yy, x0 + xx] = np.array(pal(p, ix)) * 8; m[y0 + yy, x0 + xx] = True
                    if isg: garbage[y0 + yy, x0 + xx] = True
    err = 0
    for by in range(GH):
        for bx in range(GW):
            x, y = bx - PAD, by - PAD
            v = blocks[y * W + x] if 0 <= x < W and 0 <= y < Ht else border[(y & 1) * 2 + (x & 1)]
            ents, lt = meta(v & 0x3FF)
            if ents is None: err += 1; continue
            if lt == 0: put(3, [0x3014] * 4, bx, by, True); put(1, ents[:4], bx, by); put(2, ents[4:], bx, by)
            elif lt == 1: put(3, ents[:4], bx, by); put(1, ents[4:], bx, by)
            else: put(3, ents[:4], bx, by); put(2, ents[4:], bx, by)
    out = np.zeros((GH * 16, GW * 16, 3), np.uint8); out[:] = np.array(pal(0, 0)) * 8
    top_is_garbage = np.zeros(out.shape[:2], bool)
    for k in (3, 1, 2):
        img, m = layers[k]
        out[m] = img[m]
        top_is_garbage[m] = garbage[m] if k == 3 else False
    gp = top_is_garbage
    out2 = out.copy(); out2[gp] = (255, 0, 0)
    Image.fromarray(out2).resize((out.shape[1] * 2, out.shape[0] * 2), Image.NEAREST).save(OUT / ("TrainerHill_%s.png" % n))
    ys, xs = np.nonzero(gp)
    where = sorted({(int(x) // 16 - PAD, int(y) // 16 - PAD) for x, y in zip(xs, ys)})[:8]
    print("%-22s map %2dx%-2d (+%d border blocks)  missing metatiles=%d  garbage pixels visible=%d %s" % ("TrainerHill_" + n, W, Ht, PAD, err, int(gp.sum()), where))
    total += int(gp.sum()) + err
print("TOTAL", total)
sys.exit(1 if total else 0)
