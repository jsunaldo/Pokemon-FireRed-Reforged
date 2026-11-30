#!/usr/bin/env python3
"""Pixel check of the Hoenn INTERIOR maps: Emerald-semantics render vs FR-semantics render of the converted files.
Reuses hoenn_render.py, extended to resolve hoenn_int_*.h tilesets and the Building primary (symbol InsideBuilding in Emerald).
Usage: hoenn_int_render.py [MapName ...]   (default: every interior)"""
import json, os, re, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hoenn_render as R
import hoenn_interiors as I

FR, EM = R.FR, R.EM


def em_dir_for(sym, kind):
    d = I.em_tileset_dirs()
    k, n = d[sym if sym.startswith("gTileset_") else "gTileset_" + sym]
    return EM / "data/tilesets" / k / n


def fr_tileset_paths(sym):
    txt = {}
    for pre in ("hoenn", "hoenn_int"):
        for f in ("headers", "graphics", "metatiles"):
            txt[(pre, f)] = (FR / ("src/data/tilesets/%s_%s.h" % (pre, f))).read_text()
    for pre in ("hoenn", "hoenn_int"):
        m = re.search(r"const struct Tileset %s =\s*\{(.*?)\};" % sym, txt[(pre, "headers")], re.S)
        if m:
            body = m.group(1)
            break
    else:
        raise KeyError(sym)
    tiles = re.search(r"\.tiles = (\w+)", body).group(1)
    pals = re.search(r"\.palettes = (\w+)", body).group(1)
    meta = re.search(r"\.metatiles = (\w+)", body).group(1)
    attr = re.search(r"\.metatileAttributes = (\w+)", body).group(1)
    g, mm = txt[(pre, "graphics")], txt[(pre, "metatiles")]
    td = re.search(r"%s\[\] = INCBIN_U32\(\"([^\"]+)/tiles\.4bpp\.lz\"\)" % tiles, g).group(1)
    pd = re.search(r"%s\[\]\[16\] =\s*\{\s*INCBIN_U16\(\"([^\"]+)/palettes/00" % pals, g).group(1)
    md = re.search(r"%s\[\] = INCBIN_U16\(\"([^\"]+)/metatiles\.bin\"\)" % meta, mm).group(1)
    ad = re.search(r"%s\[\] = INCBIN_U32\(\"([^\"]+)/metatile_attributes\.bin\"\)" % attr, mm).group(1)
    return FR / td, FR / pd, FR / md, FR / ad


R.em_dir_for = em_dir_for
R.fr_tileset_paths = fr_tileset_paths


def main():
    rn = json.loads((FR / "docs/hoenn_maps/interior_scope.json").read_text())
    names = sys.argv[1:] or rn["interiors"]
    res = []
    for n in names:
        fn = rn["renamed"].get(n, n)
        ei, ee, eb, el = R.render_emerald(n)
        fi, fe, fb, fl, _ = R.render_fr(fn)
        diff = np.any(ei != fi, axis=2)
        r = {"map": fn, "emerald_map": n, "size_px": [int(ei.shape[1]), int(ei.shape[0])], "diff_pixels": int(diff.sum()),
             "render_errors": len(ee) + len(fe), "block_bits_mismatch": sum(1 for x, y in zip(eb, fb) if (x & 0xFC00) != (y & 0xFC00))}
        res.append(r)
        if r["diff_pixels"] or r["render_errors"] or r["block_bits_mismatch"]:
            print(json.dumps(r))
    out = {"maps": len(res), "total_diff_px": sum(r["diff_pixels"] for r in res), "maps_with_diff": [r["map"] for r in res if r["diff_pixels"]],
           "render_errors": sum(r["render_errors"] for r in res), "results": res}
    if not sys.argv[1:]:
        (FR / "docs/hoenn_maps/render_check_interiors.json").write_text(json.dumps(out, indent=1))
    print({k: v for k, v in out.items() if k != "results"})


if __name__ == "__main__":
    main()
