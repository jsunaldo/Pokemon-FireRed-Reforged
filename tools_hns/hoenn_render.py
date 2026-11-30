#!/usr/bin/env python3
"""Pixel-check renderer for the Hoenn port.

Two INDEPENDENT renders of the same map:

  render_emerald(map)  Emerald semantics, straight from Pokemon_Emerald_Legacy files:
                       tile < 512 primary / else secondary[t-512]; palette 0-5 primary, 6-12 secondary.
  render_fr(map)       FireRed semantics, read back from the worktree's *converted* files exactly as the
                       build includes them (hoenn_*.h INCBIN paths, layouts.json, map.bin):
                       tile < 640 primary / else secondary[t-640]; metatile id < 640 primary / else
                       secondary[id-640]; palette 0-6 primary, 7-12 secondary.

Both draw bottom layer (entries 0-3) then top layer (4-7) with index 0 transparent over the backdrop
(palette 0 colour 0), colours truncated to GBA 5 bit.  Usage: hoenn_render.py LittlerootTown Route101
"""
import json, re, struct, sys
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent.parent
EM = ROOT / "Pokemon_Emerald_Legacy"
FR = Path(__file__).resolve().parent.parent
OUT = ROOT / "hoenn_maps/render"          # full-size images live outside the repo; json + samples are copied into docs/hoenn_maps


def read_pal(path):
    t = path.read_text().split()
    n = int(t[2])
    c = [tuple(int(x) >> 3 for x in t[3 + 3 * i:6 + 3 * i]) for i in range(n)]
    return c + [(0, 0, 0)] * (16 - len(c))


def read_tiles(path):
    a = np.array(Image.open(path), dtype=np.uint8)
    h, w = a.shape
    return [a[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8] for ty in range(h // 8) for tx in range(w // 8)]


def draw(blocks, W, H, get_meta, get_tile, get_color):
    """Vectorised: per 8x8 tile blit with numpy; index 0 transparent over the backdrop (palette 0 colour 0)."""
    img = np.zeros((H * 16, W * 16, 3), dtype=np.uint8)
    img[:] = np.array(get_color(0, 0)) * 8
    errs = []
    cache = {}
    for by in range(H):
        for bx in range(W):
            mid = blocks[by * W + bx] & 0x3FF
            ents = get_meta(mid)
            if ents is None:
                errs.append((bx, by, "metatile %d missing" % mid))
                continue
            for layer in (0, 1):
                for k in range(4):
                    e = ents[layer * 4 + k]
                    t, hf, vf, p = e & 0x3FF, (e >> 10) & 1, (e >> 11) & 1, e >> 12
                    key = (t, hf, vf, p)
                    if key not in cache:
                        px = get_tile(t)
                        if px is None:
                            cache[key] = None
                        else:
                            px = px[:, ::-1] if hf else px
                            px = px[::-1, :] if vf else px
                            pal = np.array([get_color(p, i) for i in range(16)], dtype=np.uint8) * 8
                            cache[key] = (px != 0, pal[px])
                    c = cache[key]
                    if c is None:
                        errs.append((bx, by, "tile %d missing" % t))
                        continue
                    ox, oy = bx * 16 + (k % 2) * 8, by * 16 + (k // 2) * 8
                    m, rgb = c
                    reg = img[oy:oy + 8, ox:ox + 8]
                    reg[m] = rgb[m]
    return img, errs


def load_layout_emerald(mapname):
    j = json.loads((EM / "data/maps" / mapname / "map.json").read_text())
    for l in json.loads((EM / "data/layouts/layouts.json").read_text())["layouts"]:
        if l["id"] == j["layout"]:
            return l
    raise KeyError(mapname)


def em_dir_for(sym, kind):
    g = (EM / "src/data/tilesets/graphics.h").read_text() + (EM / "src/graphics.c").read_text()
    m = re.search(r'gTilesetTiles_%s\[\] = INCBIN_U32\("data/tilesets/(\w+)/(\w+)/tiles' % sym.replace("gTileset_", ""), g)
    return EM / "data/tilesets" / m.group(1) / m.group(2)


def render_emerald(mapname):
    l = load_layout_emerald(mapname)
    pd, sd = em_dir_for(l["primary_tileset"], "p"), em_dir_for(l["secondary_tileset"], "s")
    ptiles, stiles = read_tiles(pd / "tiles.png"), read_tiles(sd / "tiles.png")
    pm = (pd / "metatiles.bin").read_bytes()
    sm = (sd / "metatiles.bin").read_bytes()
    ppal = [read_pal(pd / "palettes" / ("%02d.pal" % i)) for i in range(16)]
    spal = [read_pal(sd / "palettes" / ("%02d.pal" % i)) for i in range(16)]

    def meta(mid):
        src, i = (pm, mid) if mid < 512 else (sm, mid - 512)
        if (i + 1) * 16 > len(src):
            return None
        return struct.unpack_from("<8H", src, i * 16)

    def tile(t):
        if t < 512:
            return ptiles[t] if t < len(ptiles) else None
        return stiles[t - 512] if t - 512 < len(stiles) else None

    def color(p, i):
        return (ppal[p] if p < 6 else spal[p])[i]

    W, H = l["width"], l["height"]
    blocks = [v for (v,) in struct.iter_unpack("<H", (EM / l["blockdata_filepath"]).read_bytes())]
    img, errs = draw(blocks, W, H, meta, tile, color)
    return img, errs, blocks, l


def fr_tileset_paths(sym):
    """gTileset_X -> dir via the generated headers (what the build actually includes)."""
    hdr = (FR / "src/data/tilesets/hoenn_headers.h").read_text()
    m = re.search(r"const struct Tileset %s =\s*\{(.*?)\};" % sym, hdr, re.S)
    body = m.group(1)
    tiles = re.search(r"\.tiles = (\w+)", body).group(1)
    pals = re.search(r"\.palettes = (\w+)", body).group(1)
    meta = re.search(r"\.metatiles = (\w+)", body).group(1)
    attr = re.search(r"\.metatileAttributes = (\w+)", body).group(1)
    g = (FR / "src/data/tilesets/hoenn_graphics.h").read_text()
    mm = (FR / "src/data/tilesets/hoenn_metatiles.h").read_text()
    td = re.search(r"%s\[\] = INCBIN_U32\(\"([^\"]+)/tiles\.4bpp\.lz\"\)" % tiles, g).group(1)
    pd = re.search(r"%s\[\]\[16\] =\s*\{\s*INCBIN_U16\(\"([^\"]+)/palettes/00" % pals, g).group(1)
    md = re.search(r"%s\[\] = INCBIN_U16\(\"([^\"]+)/metatiles\.bin\"\)" % meta, mm).group(1)
    ad = re.search(r"%s\[\] = INCBIN_U32\(\"([^\"]+)/metatile_attributes\.bin\"\)" % attr, mm).group(1)
    return FR / td, FR / pd, FR / md, FR / ad


def render_fr(mapname):
    j = json.loads((FR / "data/maps" / mapname / "map.json").read_text())
    l = next(x for x in json.loads((FR / "data/layouts/layouts.json").read_text())["layouts"] if x.get("id") == j["layout"])
    P = fr_tileset_paths(l["primary_tileset"])
    S = fr_tileset_paths(l["secondary_tileset"])
    ptiles, stiles = read_tiles(P[0] / "tiles.png"), read_tiles(S[0] / "tiles.png")
    pm = (P[2] / "metatiles.bin").read_bytes()
    sm = (S[2] / "metatiles.bin").read_bytes()
    ppal = [read_pal(P[1] / "palettes" / ("%02d.pal" % i)) for i in range(16)]
    spal = [read_pal(S[1] / "palettes" / ("%02d.pal" % i)) for i in range(16)]

    def meta(mid):
        src, i = (pm, mid) if mid < 640 else (sm, mid - 640)
        if (i + 1) * 16 > len(src):
            return None
        return struct.unpack_from("<8H", src, i * 16)

    def tile(t):
        if t < 640:
            return ptiles[t] if t < len(ptiles) else None
        return stiles[t - 640] if t - 640 < len(stiles) else None

    def color(p, i):
        return (ppal[p] if p < 7 else spal[p])[i]

    W, H = l["width"], l["height"]
    blocks = [v for (v,) in struct.iter_unpack("<H", (FR / l["blockdata_filepath"]).read_bytes())]
    img, errs = draw(blocks, W, H, meta, tile, color)
    return img, errs, blocks, l, (P, S)


def compare(mapname):
    OUT.mkdir(exist_ok=True)
    ei, ee, eb, el = render_emerald(mapname)
    fi, fe, fb, fl, _ = render_fr(mapname)
    diff = np.any(ei != fi, axis=2)
    n = int(diff.sum())
    # where: metatile coordinates
    bad = sorted({(int(x) // 16, int(y) // 16) for y, x in zip(*np.nonzero(diff))})
    out = np.zeros((ei.shape[0], ei.shape[1] * 3 + 8, 3), dtype=np.uint8)
    w = ei.shape[1]
    out[:, :w] = ei
    out[:, w + 4:2 * w + 4] = fi
    d = (ei // 2 + 64).astype(np.uint8)
    d[diff] = (255, 0, 0)
    out[:, 2 * w + 8:] = d
    if n: Image.fromarray(out).save(OUT / ("pixeldiff_%s.png" % mapname))
    Image.fromarray(fi).save(OUT / ("render_fr_%s.png" % mapname))
    Image.fromarray(ei).save(OUT / ("render_emerald_%s.png" % mapname))
    blk_bad = sum(1 for x, y in zip(eb, fb) if (x & 0xFC00) != (y & 0xFC00))
    res = {"map": mapname, "size_px": [int(ei.shape[1]), int(ei.shape[0])], "diff_pixels": n,
           "diff_pct": round(100.0 * n / diff.size, 4), "diff_metatiles": bad,
           "render_errors_em": ee[:5], "render_errors_fr": fe[:5], "block_id_or_bits_mismatch": blk_bad}
    print(json.dumps(res))
    return res


if __name__ == "__main__":
    import hoenn_batch  # noqa: scope list
    res = [compare(m) for m in sys.argv[1:] or hoenn_batch.SCOPE]
    (FR / "docs/hoenn_maps").mkdir(parents=True, exist_ok=True)
    (FR / "docs/hoenn_maps/render_check.json").write_text(json.dumps(res, indent=1))
    print("maps", len(res), "total diff px", sum(r["diff_pixels"] for r in res), "maps with diff", [r["map"] for r in res if r["diff_pixels"]],
          "render errors", sum(len(r["render_errors_fr"]) + len(r["render_errors_em"]) for r in res))
