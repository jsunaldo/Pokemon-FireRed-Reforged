#!/usr/bin/env python3
"""Metatile / map renderer for the current tree (FR semantics, Python 3.9).  Shared by check_ladder_direction.py reports.
  from ladder_render import Tilesets, render_map, render_metatile
Tileset graphics paths are read from src/data/tilesets/*graphics.h and *headers.h / *metatiles.h exactly as the build includes them."""
import glob, json, re, struct, sys
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hoenn_render as HR


def _cat(pat):
    return "".join(open(f, errors="replace").read() for f in sorted(glob.glob(str(ROOT / pat))))


class Tilesets:
    def __init__(self):
        self.hdr = _cat("src/data/tilesets/*headers.h")
        self.gfx = _cat("src/data/tilesets/*graphics.h") + _cat("src/graphics.c")
        self.mt = _cat("src/data/tilesets/*metatiles.h")
        self._c = {}

    def dirs(self, sym):
        body = re.search(r"const struct Tileset %s\s*=\s*\{(.*?)\};" % sym, self.hdr, re.S).group(1)
        f = lambda k: re.search(r"\.%s\s*=\s*(\w+)" % k, body).group(1)
        td = re.search(r"%s\[\]\s*=\s*INCBIN_U32\(\"([^\"]+)\"" % f("tiles"), self.gfx).group(1)
        pd = re.search(r"%s\[\]\[16\]\s*=\s*\{\s*INCBIN_U16\(\"([^\"]+)\"" % f("palettes"), self.gfx).group(1)
        md = re.search(r"%s\[\]\s*=\s*INCBIN_U16\(\"([^\"]+)\"" % f("metatiles"), self.mt).group(1)
        ma = re.search(r"%s\[\]\s*=\s*INCBIN_U32\(\"([^\"]+)\"" % f("metatileAttributes"), self.mt).group(1)
        return ROOT / Path(td).parent, ROOT / Path(pd).parent, ROOT / md, ROOT / ma

    def load(self, sym):
        if sym in self._c:
            return self._c[sym]
        td, pd, md, ma = self.dirs(sym)
        pals = []
        for i in range(16):
            p = pd / ("%02d.pal" % i)
            pals.append(HR.read_pal(p) if p.exists() else [(0, 0, 0)] * 16)
        tiles = HR.read_tiles(td / "tiles.png")
        meta = md.read_bytes()
        att = ma.read_bytes()
        beh = [struct.unpack_from("<I", att, i * 4)[0] & 0x1FF for i in range(len(att) // 4)]
        self._c[sym] = (tiles, meta, pals, beh)
        return self._c[sym]

    def behavior(self, prim, sec, mid):
        if mid < 640:
            b = self.load(prim)[3]
            return b[mid] if mid < len(b) else None
        b = self.load(sec)[3]
        return b[mid - 640] if mid - 640 < len(b) else None

    def renderer(self, prim, sec):
        P, S = self.load(prim), self.load(sec)

        def meta(mid):
            src, i = (P[1], mid) if mid < 640 else (S[1], mid - 640)
            return struct.unpack_from("<8H", src, i * 16) if (i + 1) * 16 <= len(src) else None

        def tile(t):
            if t < 640:
                return P[0][t] if t < len(P[0]) else None
            return S[0][t - 640] if t - 640 < len(S[0]) else None

        color = lambda p, i: (P[2][p] if p < 7 else S[2][p])[i]
        return meta, tile, color


def layout_of(map_id_or_name):
    L = {l["id"]: l for l in json.load(open(ROOT / "data/layouts/layouts.json"))["layouts"] if "id" in l}
    return L


def render_blocks(ts, prim, sec, blocks, W, H):
    meta, tile, color = ts.renderer(prim, sec)
    img, errs = HR.draw(blocks, W, H, meta, tile, color)
    return img


def render_map(ts, mapdir, scale=2, mark=None):
    j = json.load(open(ROOT / "data/maps" / mapdir / "map.json"))
    l = layout_of(None)[j["layout"]]
    blocks = [v for (v,) in struct.iter_unpack("<H", (ROOT / l["blockdata_filepath"]).read_bytes())]
    img = render_blocks(ts, l["primary_tileset"], l["secondary_tileset"], blocks, l["width"], l["height"])
    im = Image.fromarray(img)
    if mark:
        from PIL import ImageDraw
        d = ImageDraw.Draw(im)
        for (x, y, col) in mark:
            d.rectangle([x * 16, y * 16, x * 16 + 15, y * 16 + 15], outline=col)
    return im.resize((im.width * scale, im.height * scale), Image.NEAREST)


def render_metatile(ts, prim, sec, mid, scale=6):
    img = render_blocks(ts, prim, sec, [mid], 1, 1)
    return Image.fromarray(img).resize((16 * scale, 16 * scale), Image.NEAREST)
