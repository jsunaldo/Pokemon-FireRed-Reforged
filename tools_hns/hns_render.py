#!/usr/bin/env python3
"""Pixel check for the HnS port.  Two independent renders of the same map:
  render_hns(map)  HnS semantics from pokemonHnS's own files (tile<640 primary else secondary[t-640]; palette <7 primary else secondary)
  render_fr(map)   FR semantics read back from wt-hns exactly as the build includes them (hns_*.h INCBIN paths, layouts.json, map.bin)
Usage: hns_render.py NewBarkTown Route29   -> hns_spike/pixeldiff_<map>.png"""
import json, os, re, struct, sys
from pathlib import Path
import numpy as np
from PIL import Image
ROOT = Path(__file__).resolve().parent.parent.parent
os.environ.setdefault("HOENN_FR", str(ROOT / "wt-hns"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hoenn_render as R
HNS, FR, OUT = ROOT / "pokemonHnS", ROOT / "wt-hns", ROOT / "hns_spike"

def hns_dir(sym):
    g = (HNS / "src/data/tilesets/graphics.h").read_text()
    m = re.search(r'gTilesetTiles_%s\[\] = INCBIN_U32\("(data/tilesets/\w+/\w+)/tiles' % sym.replace("gTileset_", ""), g)
    return HNS / m.group(1)

def sheet(d):
    pal = lambda i: R.read_pal(d / "palettes" / ("%02d.pal" % i)) if (d / "palettes" / ("%02d.pal" % i)).exists() else [(0, 0, 0)] * 16
    return R.read_tiles(d / "tiles.png"), (d / "metatiles.bin").read_bytes(), [pal(i) for i in range(16)]

def build(P, S, blocks, W, H):
    pt, pm, pp = P; st, sm, sp = S
    def meta(mid):
        src, i = (pm, mid) if mid < 640 else (sm, mid - 640)
        return struct.unpack_from("<8H", src, i * 16) if (i + 1) * 16 <= len(src) else None
    def tile(t):
        if t < 640: return pt[t] if t < len(pt) else None
        return st[t - 640] if t - 640 < len(st) else None
    color = lambda p, i: (pp[p] if p < 7 else sp[p])[i]
    return R.draw(blocks, W, H, meta, tile, color)

def render_hns(name):
    j = json.loads((HNS / "data/maps" / name / "map.json").read_text())
    l = next(x for x in json.loads((HNS / "data/layouts/layouts.json").read_text())["layouts"] if x["id"] == j["layout"])
    blocks = [v for (v,) in struct.iter_unpack("<H", (HNS / l["blockdata_filepath"]).read_bytes())]
    img, errs = build(sheet(hns_dir(l["primary_tileset"])), sheet(hns_dir(l["secondary_tileset"])), blocks, l["width"], l["height"])
    return img, errs, blocks, l

def fr_paths(sym):
    hdr = (FR / "src/data/tilesets/hns_headers.h").read_text()
    body = re.search(r"const struct Tileset %s =\s*\{(.*?)\};" % sym, hdr, re.S).group(1)
    f = lambda k: re.search(r"\.%s = (\w+)" % k, body).group(1)
    g = (FR / "src/data/tilesets/hns_graphics.h").read_text(); mm = (FR / "src/data/tilesets/hns_metatiles.h").read_text()
    td = re.search(r"%s\[\] = INCBIN_U32\(\"([^\"]+)/tiles" % f("tiles"), g).group(1)
    pd = re.search(r"%s\[\]\[16\] =\s*\{\s*INCBIN_U16\(\"([^\"]+)/palettes/00" % f("palettes"), g).group(1)
    md = re.search(r"%s\[\] = INCBIN_U16\(\"([^\"]+)/metatiles" % f("metatiles"), mm).group(1)
    assert td == pd == md
    return FR / td

def render_fr(name):
    j = json.loads((FR / "data/maps" / name / "map.json").read_text())
    l = next(x for x in json.loads((FR / "data/layouts/layouts.json").read_text())["layouts"] if x.get("id") == j["layout"])
    blocks = [v for (v,) in struct.iter_unpack("<H", (FR / l["blockdata_filepath"]).read_bytes())]
    img, errs = build(sheet(fr_paths(l["primary_tileset"])), sheet(fr_paths(l["secondary_tileset"])), blocks, l["width"], l["height"])
    return img, errs, blocks, l

def compare(name):
    OUT.mkdir(exist_ok=True)
    ei, ee, eb, _ = render_hns(name); fi, fe, fb, _ = render_fr(name)
    diff = np.any(ei != fi, axis=2); n = int(diff.sum()); w = ei.shape[1]
    out = np.zeros((ei.shape[0], w * 3 + 8, 3), dtype=np.uint8)
    out[:, :w] = ei; out[:, w + 4:2 * w + 4] = fi
    d = (ei // 2 + 64).astype(np.uint8); d[diff] = (255, 0, 0); out[:, 2 * w + 8:] = d
    Image.fromarray(out).resize((out.shape[1] * 2, out.shape[0] * 2), Image.NEAREST).save(OUT / ("pixeldiff_%s.png" % name))
    Image.fromarray(ei).save(OUT / ("render_hns_%s.png" % name)); Image.fromarray(fi).save(OUT / ("render_fr_%s.png" % name))
    # block bits: collision+elevation identical, id identical
    blk = sum(1 for a, b in zip(eb, fb) if a != b)
    res = {"map": name, "size_px": [int(w), int(ei.shape[0])], "diff_pixels": n, "render_errors": [ee[:3], fe[:3]], "block_mismatch": blk}
    print(json.dumps(res)); return res

if __name__ == "__main__":
    for m in sys.argv[1:] or ["NewBarkTown", "Route29"]: compare(m)
