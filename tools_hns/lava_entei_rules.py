"""Allowed lava tile adjacencies, derived from the real Blackthorn Gym map (closed under horizontal mirror + vertical flip)."""
import json, struct, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hoenn_render as R
BGD = Path("data/tilesets/secondary/hns_blackthorn_gym")
HM = {905: 907, 907: 905, 908: 913, 913: 908, 910: 914, 914: 910}
def islava(px): return (px[..., 0] >= 130) & (px[..., 1] <= 80) & (px[..., 2] <= 10)
def _sheet(d):
    pal = lambda i: R.read_pal(d / "palettes" / ("%02d.pal" % i)) if (d / "palettes" / ("%02d.pal" % i)).exists() else [(0, 0, 0)] * 16
    return R.read_tiles(d / "tiles.png"), (d / "metatiles.bin").read_bytes(), [pal(i) for i in range(16)]
def renderer(prim, sec):
    pt, pm, pp = _sheet(Path(prim)); st, sm, sp = _sheet(Path(sec))
    def meta(mid):
        src, i = (pm, mid) if mid < 640 else (sm, mid - 640)
        return struct.unpack_from("<8H", src, i * 16) if (i + 1) * 16 <= len(src) else None
    def tile(t): return pt[t] if t < 640 and t < len(pt) else (st[t - 640] if t >= 640 and t - 640 < len(st) else None)
    col = lambda p, i: (pp[p] if p < 7 else sp[p])[i]
    cache = {}
    def mt(mid):
        if mid not in cache: cache[mid] = R.draw([mid], 1, 1, meta, tile, col)[0]
        return cache[mid]
    return mt
def is_fill(rend, mid):
    a = rend(mid); return all(islava(e).all() for e in (a[0, :], a[15, :], a[:, 0], a[:, 15]))
def mir_h(t): return t if t == "F" else HM.get(t, t)
def close(obs):
    S = set(obs)
    while True:
        add = set()
        for (a, fa, b, fb, vert) in S:
            if vert:
                add.add((mir_h(a), fa, mir_h(b), fb, True)); add.add((b, fb ^ 1, a, fa ^ 1, True))
            else:
                add.add((mir_h(b), fb, mir_h(a), fa, False)); add.add((a, fa ^ 1, b, fb ^ 1, False))
        if add <= S: return S
        S |= add
def allowed_pairs():
    bg = renderer("data/tilesets/primary/hns_johto_building", BGD)
    g = [l for l in json.load(open("data/layouts/layouts.json"))["layouts"] if l.get("id") == "LAYOUT_BLACKTHORN_CITY_GYM"][0]
    W = g["width"]; gb = [v & 0x3ff for (v,) in struct.iter_unpack("<H", open(g["blockdata_filepath"], "rb").read())]
    bm = open(BGD / "metatiles.bin", "rb").read()
    def lava(m):
        if m < 640: return False
        return any(961 <= (e & 0x3ff) <= 964 or (e & 0x3ff) == 996 for e in struct.unpack_from("<8H", bm, (m - 640) * 16))
    sym = lambda m: "F" if is_fill(bg, m) else m
    obs = set()
    for i, v in enumerate(gb):
        for dx, dy, vert in ((1, 0, False), (0, 1, True)):
            j = i + dy * W + dx
            if (i % W) + dx < W and j < len(gb) and lava(v) and lava(gb[j]): obs.add((sym(v), 0, sym(gb[j]), 0, vert))
    return close(obs)

def flipv_entries(es):
    f = lambda e: e ^ 0x0800
    return [f(es[2]), f(es[3]), f(es[0]), f(es[1]), f(es[6]), f(es[7]), f(es[4]), f(es[5])]
def piece_class(rend_bg_meta_draw, gid, flip):
    """pixel-hash class of Blackthorn metatile gid (optionally flipped vertically)"""
    return rend_bg_meta_draw(gid, flip)
def class_allowed():
    """(allowed set of (clsA, clsB, vert) , cls function on (gym id or 'F', flip)) -- identical pixels share a class."""
    bgd = BGD; pt, pm, pp = _sheet(Path("data/tilesets/primary/hns_johto_building")); st, sm, sp = _sheet(bgd)
    col = lambda p, i: (pp[p] if p < 7 else sp[p])[i]
    def tile(t): return pt[t] if t < 640 and t < len(pt) else (st[t - 640] if t >= 640 and t - 640 < len(st) else None)
    cache = {}
    def cls(g, fl):
        if g == "F": return "F"
        k = (g, fl)
        if k not in cache:
            es = list(struct.unpack_from("<8H", sm, (g - 640) * 16))
            if fl: es = flipv_entries(es)
            img = R.draw([0], 1, 1, lambda m: es, tile, col)[0]
            cache[k] = img.tobytes()
        return cache[k]
    return allowed_pairs_raw(), cls
sm = (BGD / "metatiles.bin").read_bytes()
def allowed_pairs_raw(): return allowed_pairs()
