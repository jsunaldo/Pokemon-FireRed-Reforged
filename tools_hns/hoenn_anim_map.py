#!/usr/bin/env python3
"""Recover, for every converted Hoenn tileset, which Emerald tile each converted tile came from.

hoenn_batch.py / hoenn_interiors.py prune every secondary to the metatiles the ported maps use, then keep only the
tiles those metatiles reference (sorted ascending, so the map is monotonic).  convert_secondary() adds no duplicate
tiles in this tree (dup_tiles == 0 everywhere), so converted secondary tile i == Emerald secondary tile tl[i].
Primary tilesets (general, int_building) are not pruned: identity.

Returns {fr_dir_name: {"kind", "em_dir", "tl": [em secondary tile idx for converted tile i]}}.
Verified pixel-for-pixel against tiles.png of both sides (assert).
"""
import json, re, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import os
os.environ.setdefault("HOENN_FR", str(Path(__file__).resolve().parent.parent))
import hoenn_port_tilesets as T
import numpy as np

FR, EM = T.FR, T.EM


def layouts_by_id():
    return {l["id"]: l for l in json.loads((EM / "data/layouts/layouts.json").read_text())["layouts"]}


def sec_used_for_layout(l):
    blk = [v for (v,) in struct.iter_unpack("<H", (EM / l["blockdata_filepath"]).read_bytes())]
    brd = [v for (v,) in struct.iter_unpack("<H", (EM / l["border_filepath"]).read_bytes())]
    return {v & 0x3FF for v in blk + brd if (v & 0x3FF) >= 512}


def sym_dirs():
    g = (EM / "src/data/tilesets/graphics.h").read_text() + (EM / "src/graphics.c").read_text()
    import re
    tiles = {m.group(1): (m.group(2), m.group(3)) for m in re.finditer(
        r'gTilesetTiles_(\w+)\[\] = INCBIN_U32\("data/tilesets/(\w+)/(\w+)/tiles\.4bpp(?:\.lz)?"\)', g)}
    h = (EM / "src/data/tilesets/headers.h").read_text()
    out = {}
    for m in re.finditer(r"const struct Tileset (gTileset_\w+) =\s*\{(.*?)\};", h, re.S):
        t = re.search(r"\.tiles = gTilesetTiles_(\w+)", m.group(2))
        if t and t.group(1) in tiles:
            out[m.group(1)] = tiles[t.group(1)]
    return out


def prune_tl(ts, keep):
    ref = set()
    for i in keep:
        for e in ts.metatiles[i]:
            t = e & 0x3FF
            if t >= 512 and t - 512 < len(ts.tiles):
                ref.add(t - 512)
    return sorted(ref)


def fr_symbols():
    """fr secondary dir name -> gTileset_Hoenn<Sym> symbol (from the generated graphics headers)."""
    out = {}
    for fn in ("hoenn_graphics.h", "hoenn_int_graphics.h"):
        t = (FR / "src/data/tilesets" / fn).read_text()
        for m in re.finditer(r'gTilesetTiles_Hoenn(\w+)\[\] = INCBIN_U32\("data/tilesets/(\w+)/hoenn_(\w+)/tiles', t):
            out[m.group(3)] = (m.group(2), "gTileset_Hoenn" + m.group(1))
    return out


def build():
    """{fr_dir: {"kind", "em_dir", "sym", "keep"(secondary metatile idx), "tl"(Emerald secondary tile for converted tile i)}}.
    Reproduces the pruning exactly (reports + htrain/tileset_extras.json) and asserts it against the files on disk."""
    import hoenn_batch as B
    L = layouts_by_id()
    symdir = sym_dirs()
    fsym = fr_symbols()
    extras = json.loads((FR / "tools_hns/htrain/tileset_extras.json").read_text())
    out = {"general": {"kind": "primary", "em_dir": "general"}, "int_building": {"kind": "primary", "em_dir": "building"}}
    rep = {}
    for fn in ("tileset_report.json", "tileset_report_interiors.json"):
        for k, v in json.loads((FR / "docs/hoenn_maps" / fn).read_text())["tilesets"].items():
            if k.startswith("secondary/"):
                rep[k.split("/")[1]] = v
    prim_cache = {}
    for name, v in rep.items():
        kind, em_dir = symdir[v["emerald"]]
        ts = T.Tileset("secondary", em_dir)
        used = set()
        if v.get("maps"):
            for m in v["maps"]:
                mj = json.loads((EM / "data/maps" / m / "map.json").read_text())
                used |= sec_used_for_layout(L[mj["layout"]])
        else:
            for lid in v["layouts"]:
                used |= sec_used_for_layout(L[lid])
        keep = [i - 512 for i in sorted(used or {512})]
        keep += [e - 512 for e in extras.get(fsym[name][1], [])]
        pn = v.get("primary")
        pdir = "general" if pn in (None, "gTileset_General") else symdir[pn][1]
        P = prim_cache.setdefault(pdir, T.Tileset("primary", pdir))
        pruned = B.prune(ts, keep)
        conv = T.convert_secondary(pruned, P)
        disk = FR / "data/tilesets/secondary" / ("hoenn_" + name)
        mb = b"".join(struct.pack("<8H", *m) for m in conv["metatiles"])
        assert mb == (disk / "metatiles.bin").read_bytes(), (name, "metatiles differ from disk: pruning not reproduced")
        tl = prune_tl(ts, keep)
        dtiles = T.read_tiles(disk / "tiles.png")
        for i, o in enumerate(tl):
            assert np.array_equal(dtiles[i], ts.tiles[o]), (name, i, o)
        out[name] = {"kind": "secondary", "em_dir": em_dir, "sym": fsym[name][1], "keep": keep, "tl": tl,
                     "cmap": {e: c for c, e in enumerate(tl)}, "pal_to_fr": conv["info"]["pal_to_fr"]}
    return out


if __name__ == "__main__":
    m = build()
    for k, v in m.items():
        if v["kind"] == "secondary":
            print(k, v["em_dir"], v["sym"], "metatiles", len(v["keep"]), "tiles", len(v["tl"]))
