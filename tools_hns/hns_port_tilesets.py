#!/usr/bin/env python3
"""Heart & Soul (HnS) -> FireRed tileset converter.  v3.0 Johto spike.

Built on hoenn_port_tilesets.py (behaviour table, terrain table, palette/tile IO).  The source root is a
parameter (--source, default pokemonHnS/) and the target worktree is $HOENN_FR (default wt-hns).

HnS is NOT vanilla pokeemerald in the places that matter:
  * primary tileset = 640 tiles / 640 metatiles / 7 palettes (0-6), secondary = 384 tiles / palettes 7-12.
    That is exactly FireRed's geometry (fieldmap.h: NUM_TILES_IN_PRIMARY 640, NUM_PALS_IN_PRIMARY 7), so
    NO tile-index shift, NO metatile-id shift and NO palette renumber are needed (Emerald needed all three).
  * metatile attributes are u16 (behaviour bits 0-7, layer type bits 12-15) as in Emerald; FR wants u32
    with terrain bits 9-13 and encounter bits 24-26 -> converted here.
  * behaviour ids equal Emerald's; HnS adds 12 in formerly-unused slots (sideways/rock stairs 0x49-0x4F,
    headbutt tree 0xA1, fall warp 0xA2, cycling-road pull-down 0xEB/0xEC, water north arrow warp 0xEF).
  * struct Tileset has extra fields (swapPalettes, lightPalettes, customLightColor) for the day/night
    system; the *.pla light-palette files are not carried over (FR has no such system).
  * tile animations: callbacks come from hns_anim_callbacks.json (tools_hns/hoenn_anim_port.py ports them).

Optional --prune drops secondary tiles no metatile references (pixel output is unchanged).
Usage: hns_port_tilesets.py [--source DIR] [--prune] primary/johto_general secondary/new_bark_town
"""
import argparse, json, os, re, struct, sys
from collections import Counter
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent.parent
os.environ.setdefault("HOENN_FR", str(ROOT / "wt-hns"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hoenn_port_tilesets as T

FR = T.FR
HNS = ROOT / "pokemonHnS"
REG = ROOT / "tools_legacy/v3/hns_tilesets.json"
GEN_DIR = FR / "src/data/tilesets"
PRIM_TILES, SEC_TILES = 640, 384

# HnS behaviours that are not in Emerald -> FR behaviour name (anything missing -> MB_NORMAL, reported)
HNS_EXTRA = {
    "MB_SIDEWAYS_STAIRS_RIGHT_SIDE": "MB_NORMAL", "MB_SIDEWAYS_STAIRS_LEFT_SIDE": "MB_NORMAL",
    "MB_SIDEWAYS_STAIRS_RIGHT_SIDE_TOP": "MB_NORMAL", "MB_SIDEWAYS_STAIRS_LEFT_SIDE_TOP": "MB_NORMAL",
    "MB_SIDEWAYS_STAIRS_RIGHT_SIDE_BOTTOM": "MB_NORMAL", "MB_SIDEWAYS_STAIRS_LEFT_SIDE_BOTTOM": "MB_NORMAL",
    "MB_ROCK_STAIRS": "MB_NORMAL", "MB_HEADBUTT_TREE": "MB_NORMAL",
    "MB_FALL_WARP": "MB_FALL_WARP",
    "MB_CYCLING_ROAD_PULL_DOWN": "MB_NORMAL", "MB_CYCLING_ROAD_PULL_DOWN_GRASS": "MB_TALL_GRASS",
    # water arrow warps are the surf-into-warp seams (Route 40 south edge <-> Route 41, HnS metatile behaviours 0x6D / 0xEF); the warp must keep the player surfing on arrival (GetAdjustedInitialTransitionFlags checks
    # MetatileBehavior_IsSurfable), so they get their own FR behaviours instead of collapsing to MB_NORMAL or a plain (non-surfable) arrow warp
    "MB_WATER_NORTH_ARROW_WARP": "MB_WATER_NORTH_ARROW_WARP",   # new FR behaviours 0x73 / 0x72: surfable AND arrow warps
    "MB_WATER_SOUTH_ARROW_WARP": "MB_WATER_SOUTH_ARROW_WARP",
}
EXTRA_NO_EQUIV = {k for k, v in HNS_EXTRA.items() if v == "MB_NORMAL"}


class Source:
    def __init__(self, root):
        self.root = Path(root)
        self.mb = T.parse_defines(self.root / "include/constants/metatile_behaviors.h", "MB_")
        self.name = {v: k for k, v in self.mb.items() if k != "MB_INVALID"}
        src = (self.root / "src/metatile_behavior.c").read_text()
        body = src[src.index("sTileBitAttributes"):src.index("MetatileBehavior_IsATile")]
        self.flags = {}
        for m in re.finditer(r"\[(MB_\w+)\]\s*=\s*([^,]+),", body):
            f = m.group(2)
            if m.group(1) in self.mb:
                self.flags[self.mb[m.group(1)]] = ("TILE_FLAG_HAS_ENCOUNTERS" in f, "TILE_FLAG_SURFABLE" in f)

    def map_behavior(self, beh):
        """-> (fr_behavior_id, status)"""
        name = self.name.get(beh)
        if name is None or name.startswith("MB_UNUSED"):
            return 0, "UNUSED"
        to = HNS_EXTRA.get(name) or T.BEHAVIOR_MAP.get(name)
        if to is None:
            return 0, "NONE"
        fr = T.FR_MB[to]
        if name in EXTRA_NO_EQUIV or name in T.NO_EQUIV:
            return fr, "NONE"
        return fr, ("SAME" if fr == beh and to == name else "REMAP")

    def convert_attr(self, a16):
        beh, layer = a16 & 0xFF, (a16 >> 12) & 0xF
        fr, _ = self.map_behavior(beh)
        has_enc, surf = self.flags.get(beh, (False, False))
        enc = (2 if surf else 1) if has_enc else 0
        terrain = T.fr_terrain_table().get(fr, 0)
        if self.name.get(beh) in ("MB_LONG_GRASS", "MB_ASHGRASS", "MB_CYCLING_ROAD_PULL_DOWN_GRASS"):
            terrain = T.fr_terrain_table().get(T.FR_MB["MB_TALL_GRASS"], 1)
        return fr | (terrain << 9) | (enc << 24) | ((layer & 3) << 29)


PAL_PATHS = {}   # (kind, name) -> 16 .pal paths (batch use: palettes may not live next to tiles.png)


def relocate_palettes(kind, meta, pals):
    """FR has palettes 0-12 only (13-15 belong to text/UI).  HnS interiors use 13-15.  Each such palette is moved into a slot of
    the tileset's own range (primary 0-6, secondary 7-12) that no metatile entry references.  If none is free it is MERGED into
    the closest in-range palette (min squared RGB distance); the distance is reported so the interior phase can review it.
    -> ({orig: new}, {orig: (merged_into, distance)})"""
    lo, hi = (0, 7) if kind == "primary" else (7, 13)
    while len(pals) < 16:
        pals.append([(0, 0, 0)] * 16)
    used = {e >> 12 for m in meta for e in m}
    over = sorted(p for p in used if p > 12)
    if not over:
        return {}, {}
    free = [p for p in range(lo, hi) if p not in used]
    mp, merged = {}, {}
    for p in over:
        if free:
            mp[p] = free.pop(0)
            pals[mp[p]] = pals[p]
        else:
            cand = [(sum((a - b) ** 2 for ca, cb in zip(pals[p], pals[q]) for a, b in zip(ca, cb)), q) for q in range(lo, hi)]
            dist, q = min(cand)
            mp[p] = q
            merged[p] = (q, dist)
    for m in meta:
        for k, e in enumerate(m):
            if (e >> 12) in mp:
                m[k] = (e & 0x0FFF) | (mp[e >> 12] << 12)
    return {p: q for p, q in mp.items() if p not in merged}, merged


def load(src, kind, name):
    d = src.root / "data/tilesets" / kind / name
    tiles = T.read_tiles(d / "tiles.png")
    mb = (d / "metatiles.bin").read_bytes()
    meta = [list(struct.unpack_from("<8H", mb, i * 16)) for i in range(len(mb) // 16)]
    ab = (d / "metatile_attributes.bin").read_bytes()
    attrs = list(struct.unpack("<%dH" % (len(ab) // 2), ab))
    pp = PAL_PATHS.get((kind, name)) or [d / "palettes" / ("%02d.pal" % i) for i in range(16)]
    pals = [T.read_pal(q) if Path(q).exists() else [(0, 0, 0)] * 16 for q in pp]   # HnS ships only the palettes it uses
    return tiles, meta, attrs, pals


def convert(src, kind, name, prune):
    tiles, meta, attrs, pals = load(src, kind, name)
    moved, clamped = relocate_palettes(kind, meta, pals)
    info = {"palette_relocated": {str(k): v for k, v in moved.items()}, "palette_above_12_original": sorted(set(moved) | set(clamped)), "palette_merged_into_nearest": {str(k): v for k, v in clamped.items()}, "tiles_in": len(tiles), "metatiles": len(meta), "palettes_referenced": sorted({e >> 12 for m in meta for e in m})}
    bad_pal = sorted({e >> 12 for m in meta for e in m if (e >> 12) > 12})
    info["palette_entries_above_12"] = bad_pal      # FR has palettes 0-12 only
    if kind == "primary":
        info["primary_entries_using_sec_palette"] = sum(1 for m in meta for e in m if (e >> 12) >= 7)
        info["limit_ok"] = len(tiles) <= PRIM_TILES and len(meta) <= 640
    else:
        info["limit_ok"] = len(tiles) <= SEC_TILES and len(meta) <= 384
        info["entries_using_unsupported_tile_index"] = sum(1 for m in meta for e in m if (e & 0x3FF) >= PRIM_TILES + len(tiles))
        if prune:
            ref = sorted({(e & 0x3FF) - PRIM_TILES for m in meta for e in m if PRIM_TILES <= (e & 0x3FF) < PRIM_TILES + len(tiles)})
            new = {old: i for i, old in enumerate(ref)}
            tiles = [tiles[i] for i in ref]
            for m in meta:
                for k, e in enumerate(m):
                    t = e & 0x3FF
                    if t >= PRIM_TILES and (t - PRIM_TILES) in new:
                        m[k] = (e & ~0x3FF & 0xFFFF) | (PRIM_TILES + new[t - PRIM_TILES])
        info["tiles_out"] = len(tiles)
    behs = Counter(a & 0xFF for a in attrs)
    info["behaviours"] = {src.name.get(b, hex(b)): [hex(src.map_behavior(b)[0]), src.map_behavior(b)[1]] for b in sorted(behs)}
    fr_attrs = [src.convert_attr(a) for a in attrs]
    return {"tiles": tiles, "metatiles": meta, "attrs": fr_attrs, "pals": pals, "info": info}


def write(kind, dirname, conv):
    out = FR / "data/tilesets" / kind / ("hns_" + dirname)
    (out / "palettes").mkdir(parents=True, exist_ok=True)
    T.write_tiles(out / "tiles.png", conv["tiles"])
    for i, p in enumerate(conv["pals"]):
        T.write_pal(out / "palettes" / ("%02d.pal" % i), p)
    (out / "metatiles.bin").write_bytes(b"".join(struct.pack("<8H", *m) for m in conv["metatiles"]))
    (out / "metatile_attributes.bin").write_bytes(b"".join(struct.pack("<I", a) for a in conv["attrs"]))


def headers(entries):
    g, m, h = [], [], []
    cbf = Path(__file__).resolve().parent / "hns_anim_callbacks.json"      # written by hoenn_anim_port.py
    cbs = json.loads(cbf.read_text()) if cbf.exists() else {}
    for e in entries:
        rel = "data/tilesets/%s/hns_%s" % (e["kind"], e["dir"])
        s = e["sym"]
        g.append('const u32 gTilesetTiles_Hns%s[] = INCBIN_U32("%s/tiles.4bpp.lz");\n' % (s, rel))
        g.append("const u16 gTilesetPalettes_Hns%s[][16] =\n{\n" % s)
        g += ['    INCBIN_U16("%s/palettes/%02d.gbapal"),\n' % (rel, i) for i in range(16)]
        g.append("};\n\n")
        m.append('const u16 gMetatiles_Hns%s[] = INCBIN_U16("%s/metatiles.bin");\n' % (s, rel))
        m.append('const u32 gMetatileAttributes_Hns%s[] = INCBIN_U32("%s/metatile_attributes.bin");\n\n' % (s, rel))
        h.append("const struct Tileset gTileset_Hns%s =\n{\n    .isCompressed = TRUE,\n    .isSecondary = %s,\n"
                 "    .tiles = gTilesetTiles_Hns%s,\n    .palettes = gTilesetPalettes_Hns%s,\n"
                 "    .metatiles = gMetatiles_Hns%s,\n    .metatileAttributes = gMetatileAttributes_Hns%s,\n"
                 "    .callback = %s,\n};\n\n" % (s, "TRUE" if e["kind"] == "secondary" else "FALSE", s, s, s, s, cbs.get(e["dir"], "NULL")))
    hdr = "// GENERATED by tools_legacy/v3/hns_port_tilesets.py - do not edit\n"
    (GEN_DIR / "hns_graphics.h").write_text(hdr + "".join(g))
    (GEN_DIR / "hns_metatiles.h").write_text(hdr + "".join(m))
    (GEN_DIR / "hns_headers.h").write_text(hdr + "".join(h))
    for fn, inc in (("graphics.h", "hns_graphics.h"), ("metatiles.h", "hns_metatiles.h"), ("headers.h", "hns_headers.h")):
        p = GEN_DIR / fn
        t = p.read_text()
        line = '#include "%s"\n' % inc
        if line not in t:
            p.write_text(t.rstrip("\n") + "\n" + line)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", default=str(HNS))
    ap.add_argument("--prune", action="store_true")
    ap.add_argument("tilesets", nargs="+")
    a = ap.parse_args()
    src = Source(a.source)
    reg = json.loads(REG.read_text()) if REG.exists() else {}
    for spec in a.tilesets:
        kind, name = spec.split("/")
        conv = convert(src, kind, name, a.prune)
        sym = "".join(w.capitalize() for w in name.split("_"))
        write(kind, name, conv)
        reg[spec] = {"kind": kind, "dir": name, "sym": sym, "info": conv["info"]}
        print(spec, json.dumps({k: v for k, v in conv["info"].items() if k != "behaviours"}))
    REG.write_text(json.dumps(reg, indent=1))
    headers(list(reg.values()))


if __name__ == "__main__":
    main()
