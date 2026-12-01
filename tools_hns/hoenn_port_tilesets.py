#!/usr/bin/env python3
"""Convert Emerald (Legacy) tilesets to FireRed tileset format.  v3.0 Hoenn port.

What it does, per tileset (Emerald is the source, FireRed worktree the target):

  * tile indices   secondary tiles 512+n -> 640+n   (FR primary = 640 tiles, EM = 512)
  * metatile ids   handled by hoenn_port_maps.py (secondary 512+n -> 640+n); the
                   metatiles.bin / metatile_attributes.bin of a secondary are stored
                   from index 0 in both games, so only the *map* ids move.
  * attributes     u16 -> u32; behavior remapped through BEHAVIOR_MAP (by name);
                   FR terrain bits + encounter-type bits derived (FR wild encounters
                   read attribute bits 24-26, Emerald reads the behavior)
  * palettes       Emerald primary 0-5 + secondary 6-12  ->  FR primary 0-6 + secondary 7-12.
                   Primary keeps 0-5 (slot 6 blank).  A secondary with <=6 used palettes
                   is renumbered; with 7 it is merged 7 -> 6 (see merge_palettes()).
  * output         data/tilesets/{primary,secondary}/hoenn_<name>/ (tiles.png, palettes,
                   metatiles.bin, metatile_attributes.bin) + generated C headers.

Usage:
  hoenn_port_tilesets.py --stats                      # analyse all Emerald tilesets
  hoenn_port_tilesets.py primary/general secondary/petalburg   # convert
"""
import argparse, json, re, struct, sys
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent.parent
EM = ROOT / "Pokemon_Emerald_Legacy"
EM_VANILLA = ROOT / "pokeemerald"
import os as _os
FR = Path(_os.environ.get("HOENN_FR", str(ROOT / "wt-hoenn")))   # generalised: HNS tools point this at wt-hns

EM_PRIMARY_TILES = 512
FR_PRIMARY_TILES = 640
FR_SECONDARY_TILES = 384
FR_SECONDARY_METATILES = 384
import os
PAL_LIMIT = int(os.environ.get("HOENN_PAL_LIMIT", "6"))   # FR secondary palette slots (test hook: lower it to force a merge)
EM_FIRST_SEC_PAL = 6
FR_FIRST_SEC_PAL = 7

# --------------------------------------------------------------------------- behaviours
def parse_defines(path, prefix):
    d = {}
    for m in re.finditer(r"#define\s+(%s\w+)\s+(0x[0-9A-Fa-f]+|\d+)" % prefix, path.read_text()):
        d[m.group(1)] = int(m.group(2), 0)
    return d

EM_MB = parse_defines(EM / "include/constants/metatile_behaviors.h", "MB_")
FR_MB = parse_defines(FR / "include/constants/metatile_behaviors.h", "MB_")
EM_MB_NAME = {v: k for k, v in EM_MB.items() if k != "MB_INVALID"}


def em_tile_flags():
    """sTileBitAttributes of Emerald: behavior -> (has_encounters, surfable)."""
    src = (EM / "src/metatile_behavior.c").read_text()
    body = src[src.index("sTileBitAttributes"):src.index("MetatileBehavior_IsATile")]
    out = {}
    for m in re.finditer(r"\[(MB_\w+)\]\s*=\s*([^,]+),", body):
        f = m.group(2)
        out[EM_MB[m.group(1)]] = ("TILE_FLAG_HAS_ENCOUNTERS" in f, "TILE_FLAG_SURFABLE" in f)
    return out

EM_FLAGS = em_tile_flags()

# Emerald behaviour name -> FireRed behaviour name.  Anything absent maps to MB_NORMAL.
# NOTE: several Emerald IDs collide with *different* FR behaviours (0x11, 0x1A, 0x1B, 0x20,
# 0x23, 0x2A, 0x2B, 0x6C-0x6F, 0x71, 0x84, 0x87, 0x89, 0x8A, 0x8B, 0x8D, 0x8E, 0xA0, 0xD0, 0xD1),
# so the table is by name and never passes an ID through unchecked.
_SAME = """NORMAL TALL_GRASS CAVE INDOOR_ENCOUNTER MOUNTAIN_TOP POND_WATER DEEP_WATER WATERFALL OCEAN_WATER
PUDDLE SHALLOW_WATER SEAWEED SAND THIN_ICE CRACKED_ICE HOT_SPRINGS
IMPASSABLE_EAST IMPASSABLE_WEST IMPASSABLE_NORTH IMPASSABLE_SOUTH IMPASSABLE_NORTHEAST IMPASSABLE_NORTHWEST
IMPASSABLE_SOUTHEAST IMPASSABLE_SOUTHWEST JUMP_EAST JUMP_WEST JUMP_NORTH JUMP_SOUTH
WALK_EAST WALK_WEST WALK_NORTH WALK_SOUTH SLIDE_EAST SLIDE_WEST SLIDE_NORTH SLIDE_SOUTH TRICK_HOUSE_PUZZLE_8_FLOOR
EASTWARD_CURRENT WESTWARD_CURRENT NORTHWARD_CURRENT SOUTHWARD_CURRENT
LADDER EAST_ARROW_WARP WEST_ARROW_WARP NORTH_ARROW_WARP SOUTH_ARROW_WARP UP_ESCALATOR DOWN_ESCALATOR
COUNTER PC REGION_MAP TELEVISION QUESTIONNAIRE""".split()
BEHAVIOR_MAP = {"MB_" + n: "MB_" + n for n in _SAME}
BEHAVIOR_MAP.update({
    # renames / equivalents
    "MB_NO_RUNNING": "MB_RUNNING_DISALLOWED",
    "MB_INTERIOR_DEEP_WATER": "MB_DEEP_WATER",           # EM 0x11 == deep water; FR 0x11 is FAST_WATER
    "MB_ICE": "MB_ICE",                                  # EM 0x20 -> FR 0x23
    "MB_NON_ANIMATED_DOOR": "MB_CAVE_DOOR",              # FR 0x60 is the non-animated door
    "MB_ANIMATED_DOOR": "MB_WARP_DOOR",
    "MB_NO_SURFACING": "MB_UNDERWATER_BLOCKED_ABOVE",
    "MB_SEAWEED_NO_SURFACING": "MB_SEAWEED",
    "MB_CRACKED_FLOOR_HOLE": "MB_FALL_WARP",
    "MB_MT_PYRE_HOLE": "MB_FALL_WARP",
    "MB_AQUA_HIDEOUT_WARP": "MB_REGULAR_WARP",
    "MB_MOSSDEEP_GYM_WARP": "MB_REGULAR_WARP",
    "MB_LAVARIDGE_GYM_B1F_WARP": "MB_REGULAR_WARP",
    "MB_LAVARIDGE_GYM_1F_WARP": "MB_LAVARIDGE_1F_WARP",
    "MB_BATTLE_PYRAMID_WARP": "MB_REGULAR_WARP",
    # FR has one grass; Hoenn long/ash grass become tall grass (loses long-grass field effect)
    "MB_LONG_GRASS": "MB_TALL_GRASS",
    "MB_ASHGRASS": "MB_TALL_GRASS",
    "MB_SHORT_GRASS": "MB_NORMAL",
    "MB_LONG_GRASS_SOUTH_EDGE": "MB_NORMAL",
    "MB_DEEP_SAND": "MB_SAND",
    "MB_FOOTPRINTS": "MB_SAND",
    "MB_SOOTOPOLIS_DEEP_WATER": "MB_DEEP_WATER",         # no dive / Sootopolis rules yet
    "MB_UNUSED_SOOTOPOLIS_DEEP_WATER": "MB_DEEP_WATER",
    "MB_UNUSED_SOOTOPOLIS_DEEP_WATER_2": "MB_DEEP_WATER",
    # interior furniture: nearest FR "talk to it" behaviours
    "MB_PICTURE_BOOK_SHELF": "MB_BOOKSHELF", "MB_BOOKSHELF": "MB_BOOKSHELF",
    "MB_POKEMON_CENTER_BOOKSHELF": "MB_BOOKSHELF",
    "MB_TRASH_CAN": "MB_TRASH_BIN", "MB_SHOP_SHELF": "MB_POKEMART_SHELF", "MB_BLUEPRINT": "MB_BLUEPRINTS",
    "MB_VASE": "MB_CABINET",
    "MB_CABLE_BOX_RESULTS_1": "MB_BATTLE_RECORDS", "MB_CABLE_BOX_RESULTS_2": "MB_BATTLE_RECORDS",
    "MB_WIRELESS_BOX_RESULTS": "MB_CABLE_CLUB_WIRELESS_MONITOR",
    "MB_PLAYER_ROOM_PC_ON": "MB_PC",
    # FR has no bridge behaviours (bridges stay MB_NORMAL; logged as a mechanics gap).  v3 Hoenn maps job
    "MB_DEEP_SOUTH_WARP": "MB_SOUTH_ARROW_WARP",
    # no FR equivalent -> MB_NORMAL (listed here so the report can show them explicitly)
    "MB_IMPASSABLE_SOUTH_AND_NORTH": "MB_NORMAL", "MB_IMPASSABLE_WEST_AND_EAST": "MB_NORMAL",
    # diagonal ledge ends: FR only has the four cardinal jumps; keep the N/S hop (approximation)
    "MB_JUMP_NORTHEAST": "MB_JUMP_NORTH", "MB_JUMP_NORTHWEST": "MB_JUMP_NORTH",
    "MB_JUMP_SOUTHEAST": "MB_JUMP_SOUTH", "MB_JUMP_SOUTHWEST": "MB_JUMP_SOUTH",
})
NO_EQUIV = {"MB_IMPASSABLE_SOUTH_AND_NORTH", "MB_IMPASSABLE_WEST_AND_EAST"}
# FR terrain-attribute value (bits 9-13) by FR behaviour, harvested from FR's own tilesets
_FR_TERRAIN = {}

def fr_terrain_table():
    if _FR_TERRAIN:
        return _FR_TERRAIN
    seen = defaultdict(Counter)
    for p in (FR / "data/tilesets").glob("*/*/metatile_attributes.bin"):
        if "hoenn_" in str(p):
            continue
        b = p.read_bytes()
        for (v,) in struct.iter_unpack("<I", b[:len(b) // 4 * 4]):
            seen[v & 0x1FF][(v >> 9) & 0x1F] += 1
    for beh, c in seen.items():
        _FR_TERRAIN[beh] = c.most_common(1)[0][0]
    return _FR_TERRAIN


def map_behavior(em_beh):
    """-> (fr_behavior, status) status in SAME / REMAP / NONE (fell back to MB_NORMAL)."""
    name = EM_MB_NAME.get(em_beh)
    if name is None or name.startswith("MB_UNUSED"):
        return 0, "UNUSED"
    to = BEHAVIOR_MAP.get(name)
    if to is None:
        return 0, "NONE"
    fr = FR_MB[to]
    if fr == 0 and em_beh != 0 and name in NO_EQUIV:
        return 0, "NONE"
    return fr, ("SAME" if fr == em_beh and to == name else "REMAP")


def convert_attr(a16):
    em_beh = a16 & 0xFF
    layer = (a16 >> 12) & 0xF
    fr_beh, _ = map_behavior(em_beh)
    has_enc, surf = EM_FLAGS.get(em_beh, (False, False))
    enc = (2 if surf else 1) if has_enc else 0
    terrain = fr_terrain_table().get(fr_beh, 0)
    if em_beh in (EM_MB["MB_LONG_GRASS"], EM_MB["MB_ASHGRASS"]):
        terrain = fr_terrain_table().get(FR_MB["MB_TALL_GRASS"], 1)
    return fr_beh | (terrain << 9) | (enc << 24) | ((layer & 3) << 29)


# --------------------------------------------------------------------------- file io
def read_pal(path):
    lines = path.read_text().split()
    n = int(lines[2])
    cols = [tuple(int(x) for x in lines[3 + 3 * i:6 + 3 * i]) for i in range(n)]
    return cols + [(0, 0, 0)] * (16 - len(cols))


def write_pal(path, cols):
    path.write_text("JASC-PAL\r\n0100\r\n16\r\n" + "".join("%d %d %d\r\n" % c for c in cols))


def read_tiles(path):
    im = Image.open(path)
    assert im.mode == "P", path
    a = np.array(im, dtype=np.uint8)
    h, w = a.shape
    tiles = []
    for ty in range(h // 8):
        for tx in range(w // 8):
            tiles.append(a[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8].copy())
    return tiles


def write_tiles(path, tiles, ref_palette=None):
    n = len(tiles)
    cols = 16
    rows = (n + cols - 1) // cols
    a = np.zeros((rows * 8, cols * 8), dtype=np.uint8)
    for i, t in enumerate(tiles):
        ty, tx = divmod(i, cols)
        a[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8] = t
    im = Image.fromarray(a).convert("P") if False else Image.fromarray(a)
    pal = []
    for i in range(16):
        pal += [i * 17] * 3
    im.putpalette(pal)
    im.save(path, bits=4, optimize=False)


class Tileset:
    """Emerald tileset as loaded from disk."""
    def __init__(self, kind, name, root=EM):
        self.kind, self.name = kind, name
        d = root / "data/tilesets" / kind / name
        self.dir = d
        self.tiles = read_tiles(d / "tiles.png")
        mb = (d / "metatiles.bin").read_bytes()
        self.metatiles = [list(struct.unpack_from("<8H", mb, i * 16)) for i in range(len(mb) // 16)]
        ab = (d / "metatile_attributes.bin").read_bytes()
        self.attrs = list(struct.unpack("<%dH" % (len(ab) // 2), ab))
        self.pals = [read_pal(d / "palettes" / ("%02d.pal" % i)) for i in range(16)]


# --------------------------------------------------------------------------- palette plan
def entry_fields(e):
    return e & 0x3FF, (e >> 10) & 1, (e >> 11) & 1, (e >> 12) & 0xF


def make_entry(tile, hf, vf, pal):
    return (tile & 0x3FF) | (hf << 10) | (vf << 11) | (pal << 12)


def tile_nonblank(ts, ptile, secondary):
    """Pixel array for an Emerald entry's tile index."""
    return None


def color_of(ts, prim, pal, idx):
    return pal[idx]


def used_palette_pairs(sec, prim):
    """{em_pal: set((tile_index, ...))}: which (tile) pixels are drawn with each secondary palette."""
    use = defaultdict(set)
    for mt in sec.metatiles:
        for e in mt:
            t, hf, vf, p = entry_fields(e)
            if EM_FIRST_SEC_PAL <= p <= 12:
                if t < EM_PRIMARY_TILES:
                    px = prim.tiles[t] if t < len(prim.tiles) else None
                else:
                    j = t - EM_PRIMARY_TILES
                    px = sec.tiles[j] if j < len(sec.tiles) else None
                if px is not None and px.any():
                    use[p].add(t)
    return use


def tile_pixels(sec, prim, t):
    if t < EM_PRIMARY_TILES:
        return prim.tiles[t]
    return sec.tiles[t - EM_PRIMARY_TILES]


def quantize_colors(colors_w, limit):
    """colors_w: {rgb: weight}. Greedy-merge nearest pair (weighted) until <= limit.
    Returns (kept list, mapping rgb->kept rgb, total squared error)."""
    cur = dict(colors_w)
    err = 0
    mapping = {c: c for c in cur}
    while len(cur) > limit:
        items = list(cur.items())
        best = None
        for i in range(len(items)):
            for j in range(i + 1, len(items)):
                (c1, w1), (c2, w2) = items[i], items[j]
                d = sum((a - b) ** 2 for a, b in zip(c1, c2))
                cost = d * min(w1, w2)
                if best is None or cost < best[0]:
                    best = (cost, c1, w1, c2, w2, d)
        _, c1, w1, c2, w2, d = best
        keep, drop = (c1, c2) if w1 >= w2 else (c2, c1)
        cur[keep] += cur.pop(drop)
        err += best[0]
        for k, v in mapping.items():
            if v == drop:
                mapping[k] = keep
    return list(cur), mapping, err


def plan_palettes(sec, prim):
    """Decide the FR palette for every Emerald secondary palette actually used.

    Returns dict with:
      pal_to_fr   {em_pal -> fr_pal}  (for all em_pal 6..12 incl. unused -> 7)
      merged      None | dict(a, b, fr_pal, colors, lossless, err)
      remap       {em_pal: np.array(16) pixel-index remap}  (only palettes needing pixel changes)
    """
    use = used_palette_pairs(sec, prim)
    pals = sorted(use)
    plan = {"used": pals, "merged": None, "remap": {}, "pal_to_fr": {}}
    if len(pals) <= PAL_LIMIT:
        for i, p in enumerate(pals):
            plan["pal_to_fr"][p] = FR_FIRST_SEC_PAL + i
        for p in range(6, 13):
            plan["pal_to_fr"].setdefault(p, FR_FIRST_SEC_PAL)
        return plan
    assert len(pals) == PAL_LIMIT + 1, pals

    def palette_colors(p):          # weighted colours actually used (index>=1)
        w = Counter()
        for t in use[p]:
            px = tile_pixels(sec, prim, t)
            for i, n in zip(*np.unique(px, return_counts=True)):
                if i:
                    w[sec.pals[p][i]] += int(n)
        return w

    cw = {p: palette_colors(p) for p in pals}
    best = None
    for ai in range(len(pals)):
        for bi in range(ai + 1, len(pals)):
            a, b = pals[ai], pals[bi]
            union = Counter(cw[a]) + Counter(cw[b])
            over = max(0, len(union) - 15)
            # cost: colours to throw away first, then number of tiles that need rewriting
            # (tiles drawn with b but not shared), tie-break fewer pixels
            _, mp, err = quantize_colors(union, 15) if over else (None, None, 0)
            shared = len(use[a] & use[b])
            cost = (err, shared, len(use[b]))
            if best is None or cost < best[0]:
                best = (cost, a, b, union, over)
    (err, shared, _), a, b, union, over = best[0], best[1], best[2], best[3], best[4]
    kept, mp, err = quantize_colors(union, 15) if over else (list(union), {c: c for c in union}, 0)
    # merged palette: keep a's own indices stable where possible
    merged = [sec.pals[a][0]]
    order = []
    for i in range(1, 16):
        c = sec.pals[a][i]
        c = mp.get(c, c)
        if c in kept and c not in merged and c not in order:
            order.append(c)
    # fill remaining slots with the rest of the kept colours
    for c in kept:
        if c not in order:
            order.append(c)
    order = order[:15]
    merged = [sec.pals[a][0]] + order
    merged += [(0, 0, 0)] * (16 - len(merged))
    cidx = {c: i for i, c in enumerate(merged) if i}

    def remap_for(p):
        r = np.zeros(16, dtype=np.uint8)
        for i in range(1, 16):
            c = sec.pals[p][i]
            c = mp.get(c, c)
            r[i] = cidx.get(c, 0)
        return r

    plan["merged"] = {"a": a, "b": b, "colors": merged, "lossless": over == 0,
                      "err": int(err), "dropped_colors": over, "shared_tiles": shared}
    plan["remap"] = {a: remap_for(a), b: remap_for(b)}
    rest = [p for p in pals if p not in (a, b)]
    fr = FR_FIRST_SEC_PAL
    plan["pal_to_fr"][a] = plan["pal_to_fr"][b] = fr
    for p in rest:
        fr += 1
        plan["pal_to_fr"][p] = fr
    for p in range(6, 13):
        plan["pal_to_fr"].setdefault(p, FR_FIRST_SEC_PAL)
    return plan


# --------------------------------------------------------------------------- converters
def convert_primary(ts):
    """Primary: tiles and metatiles unchanged; attributes -> u32; palette 6 blanked."""
    out = {"tiles": [t.copy() for t in ts.tiles]}
    out["metatiles"] = [list(m) for m in ts.metatiles]
    for m in out["metatiles"]:
        for e in m:
            t, hf, vf, p = entry_fields(e)
            if p >= EM_FIRST_SEC_PAL:
                raise ValueError("primary metatile uses secondary palette %d" % p)
    out["attrs"] = [convert_attr(a) for a in ts.attrs]
    pals = [list(p) for p in ts.pals[:6]] + [[(0, 0, 0)] * 16 for _ in range(10)]
    out["pals"] = pals
    out["info"] = {"tiles": len(ts.tiles), "metatiles": len(ts.metatiles), "pals_used": list(range(6)),
                   "merge": None, "fr_primary_pal6": "blank"}
    return out


def convert_secondary(ts, prim):
    plan = plan_palettes(ts, prim)
    tiles = [t.copy() for t in ts.tiles]               # secondary tile j == EM tile 512+j
    ntiles_orig = len(tiles)
    dup = {}                                            # (em_tile, em_pal) -> new secondary tile index
    new_meta = []
    stats = Counter()
    blank = {}
    for m in ts.metatiles:
        row = []
        for e in m:
            t, hf, vf, p = entry_fields(e)
            if t >= EM_PRIMARY_TILES and t - EM_PRIMARY_TILES >= ntiles_orig:
                # dangling reference past the end of the tileset's tile data (Emerald reads cleared VRAM,
                # FR would read leftovers of the previous map): point it at a transparent tile instead.
                if "i" not in blank:
                    blank["i"] = len(tiles)
                    tiles.append(np.zeros((8, 8), dtype=np.uint8))
                stats["dangling_tile_refs"] += 1
                row.append(make_entry(FR_PRIMARY_TILES + blank["i"], 0, 0, FR_FIRST_SEC_PAL))
                continue
            if p < EM_FIRST_SEC_PAL:
                # primary palette: tile index shifts only if it is a secondary tile
                nt = t if t < EM_PRIMARY_TILES else t - EM_PRIMARY_TILES + FR_PRIMARY_TILES
                row.append(make_entry(nt, hf, vf, p))
                continue
            if p > 12:
                stats["bad_palette_entries"] += 1
            npal = plan["pal_to_fr"].get(p, FR_FIRST_SEC_PAL)
            if p in plan["remap"]:
                key = (t, p)
                if key not in dup:
                    px = tile_pixels(ts, prim, t)
                    newpx = plan["remap"][p][px]
                    dup[key] = (len(tiles), newpx)
                    tiles.append(newpx)
                    stats["dup_tiles"] += 1
                nt = FR_PRIMARY_TILES + dup[key][0]
            else:
                nt = t if t < EM_PRIMARY_TILES else t - EM_PRIMARY_TILES + FR_PRIMARY_TILES
            row.append(make_entry(nt, hf, vf, npal))
        new_meta.append(row)
    # keep tile positions stable (index shift is exactly +128) unless the secondary overflows 384 tiles;
    # then compact away tiles no metatile references.
    if len(tiles) > FR_SECONDARY_TILES:
        ref = set()
        for r in new_meta:
            for e in r:
                if (e & 0x3FF) >= FR_PRIMARY_TILES:
                    ref.add((e & 0x3FF) - FR_PRIMARY_TILES)
        keep = sorted(ref)
        newidx = {old: i for i, old in enumerate(keep)}
        tiles = [tiles[i] for i in keep]
        for r in new_meta:
            for k, e in enumerate(r):
                t, hf, vf, p = entry_fields(e)
                if t >= FR_PRIMARY_TILES:
                    r[k] = make_entry(FR_PRIMARY_TILES + newidx[t - FR_PRIMARY_TILES], hf, vf, p)
    # palettes: write FR 7..12
    pals = [[(0, 0, 0)] * 16 for _ in range(16)]
    for i in range(7):
        pals[i] = list(prim.pals[min(i, 5)]) if i < 6 else [(0, 0, 0)] * 16
    for p in plan["used"]:
        pals[plan["pal_to_fr"][p]] = list(ts.pals[p])
    if plan["merged"]:
        pals[FR_FIRST_SEC_PAL] = plan["merged"]["colors"]
    attrs = [convert_attr(a) for a in ts.attrs]
    info = {"tiles_in": ntiles_orig, "tiles_out": len(tiles), "metatiles": len(ts.metatiles),
            "pals_used": plan["used"], "pal_to_fr": plan["pal_to_fr"],
            "merge": None if not plan["merged"] else {k: v for k, v in plan["merged"].items() if k != "colors"},
            "dup_tiles": stats["dup_tiles"], "bad_palette_entries": stats["bad_palette_entries"], "dangling_tile_refs": stats["dangling_tile_refs"], "tile_limit_ok": len(tiles) <= FR_SECONDARY_TILES,
            "metatile_limit_ok": len(ts.metatiles) <= FR_SECONDARY_METATILES}
    return {"tiles": tiles, "metatiles": new_meta, "attrs": attrs, "pals": pals, "info": info}


# --------------------------------------------------------------------------- output
def camel_to_snake(name):
    s = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", name)
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s)
    return s.lower()


def emerald_symbol(kind, dirname):
    """data dir name -> gTileset_X symbol suffix, from Emerald's graphics.h."""
    g = (EM / "src/data/tilesets/graphics.h").read_text() + (EM / "src/graphics.c").read_text()
    for m in re.finditer(r"gTilesetTiles_(\w+)\[\] = INCBIN_U32\(\"data/tilesets/(\w+)/(\w+)/tiles\.4bpp\.lz\"\)", g):
        if m.group(2) == kind and m.group(3) == dirname:
            return m.group(1)
    raise KeyError(dirname)


def write_tileset(kind, dirname, conv, symbol):
    """Write files under wt-hoenn/data/tilesets/<kind>/hoenn_<dirname>/ and return (dir, symbol)."""
    out = FR / "data/tilesets" / kind / ("hoenn_" + dirname)
    (out / "palettes").mkdir(parents=True, exist_ok=True)
    write_tiles(out / "tiles.png", conv["tiles"])
    for i, p in enumerate(conv["pals"]):
        write_pal(out / "palettes" / ("%02d.pal" % i), p)
    (out / "metatiles.bin").write_bytes(b"".join(struct.pack("<8H", *m) for m in conv["metatiles"]))
    (out / "metatile_attributes.bin").write_bytes(b"".join(struct.pack("<I", a) for a in conv["attrs"]))
    return out


GEN_DIR = FR / "src/data/tilesets"


def anim_callbacks():
    """{fr tileset dir: InitTilesetAnim_* symbol} written by hoenn_anim_port.py (kept in sync so re-runs keep the animations)."""
    f = Path(__file__).resolve().parent / "hoenn_anim_callbacks.json"
    return json.loads(f.read_text()) if f.exists() else {}


def regenerate_headers(entries):
    """entries: list of dict(kind, dir, sym, callback). Emits hoenn_{graphics,metatiles,headers}.h"""
    g, m, h = [], [], []
    cbs = anim_callbacks()
    for e in entries:
        rel = "data/tilesets/%s/hoenn_%s" % (e["kind"], e["dir"])
        s = e["sym"]
        g.append('const u32 gTilesetTiles_Hoenn%s[] = INCBIN_U32("%s/tiles.4bpp.lz");\n' % (s, rel))
        g.append("const u16 gTilesetPalettes_Hoenn%s[][16] =\n{\n" % s)
        for i in range(16):
            g.append('    INCBIN_U16("%s/palettes/%02d.gbapal"),\n' % (rel, i))
        g.append("};\n\n")
        m.append('const u16 gMetatiles_Hoenn%s[] = INCBIN_U16("%s/metatiles.bin");\n' % (s, rel))
        m.append('const u32 gMetatileAttributes_Hoenn%s[] = INCBIN_U32("%s/metatile_attributes.bin");\n\n' % (s, rel))
        h.append("const struct Tileset gTileset_Hoenn%s =\n{\n    .isCompressed = TRUE,\n    .isSecondary = %s,\n"
                 "    .tiles = gTilesetTiles_Hoenn%s,\n    .palettes = gTilesetPalettes_Hoenn%s,\n"
                 "    .metatiles = gMetatiles_Hoenn%s,\n    .metatileAttributes = gMetatileAttributes_Hoenn%s,\n"
                 "    .callback = %s,\n};\n\n" % (s, "TRUE" if e["kind"] == "secondary" else "FALSE", s, s, s, s, cbs.get(e["dir"], "NULL")))
    hdr = "// GENERATED by tools_legacy/v3/hoenn_port_tilesets.py - do not edit\n"
    (GEN_DIR / "hoenn_graphics.h").write_text(hdr + "".join(g))
    (GEN_DIR / "hoenn_metatiles.h").write_text(hdr + "".join(m))
    (GEN_DIR / "hoenn_headers.h").write_text(hdr + "".join(h))


def ensure_includes():
    for fn, inc in (("graphics.h", "hoenn_graphics.h"), ("metatiles.h", "hoenn_metatiles.h"), ("headers.h", "hoenn_headers.h")):
        p = GEN_DIR / fn
        t = p.read_text()
        line = '#include "%s"\n' % inc
        if line not in t:
            p.write_text(t.rstrip("\n") + "\n\n" + line)


REG = ROOT / "tools_legacy/v3/hoenn_tilesets.json"


def convert(specs):
    reg = json.loads(REG.read_text()) if REG.exists() else {}
    prim_cache = {}
    for spec in specs:
        kind, name = spec.split("/")
        sym = "".join(w.capitalize() for w in name.split("_"))
        try:
            sym = emerald_symbol(kind, name)
        except KeyError:
            pass
        ts = Tileset(kind, name)
        if kind == "primary":
            conv = convert_primary(ts)
        else:
            prim_name = "general"   # Hoenn secondaries here all pair with General (checked per layout elsewhere)
            prim = prim_cache.setdefault(prim_name, Tileset("primary", prim_name))
            conv = convert_secondary(ts, prim)
        info = conv["info"]
        print(spec, json.dumps(info, default=str))
        if kind == "secondary" and not (info["tile_limit_ok"] and info["metatile_limit_ok"]):
            print("  !! exceeds FR secondary limits", file=sys.stderr)
        write_tileset(kind, name, conv, sym)
        reg["%s/%s" % (kind, name)] = {"kind": kind, "dir": name, "sym": sym, "info": info}
    REG.write_text(json.dumps(reg, indent=1, default=str))
    regenerate_headers(list(reg.values()))
    ensure_includes()


def stats():
    """Analyse every Emerald tileset: size limits, palette usage."""
    prim = {}
    rows = []
    g = (EM / "src/data/tilesets/graphics.h").read_text()
    # which primary does each secondary pair with? read layouts
    lay = json.loads((EM / "data/layouts/layouts.json").read_text())["layouts"]
    pairs = defaultdict(set)
    for l in lay:
        pairs[l["secondary_tileset"]].add(l["primary_tileset"])
    for d in sorted((EM / "data/tilesets/secondary").iterdir()):
        try:
            sym = emerald_symbol("secondary", d.name)
        except KeyError:
            sym = None
        ps = sorted(pairs.get("gTileset_" + (sym or ""), []))
        pn = "general"
        for p in ps:
            if p != "gTileset_General":
                pn = p
        if not (d / "tiles.png").exists():
            rows.append((d.name, "NO tiles.png", None, None, None, ps)); continue
        ts = Tileset("secondary", d.name)
        pdir = pn if pn == "general" else camel_to_snake(pn.replace("gTileset_", ""))
        if pdir not in prim:
            try:
                prim[pdir] = Tileset("primary", pdir)
            except Exception:
                prim[pdir] = Tileset("primary", "general")
        try:
            plan = plan_palettes(ts, prim[pdir])
            m = plan["merged"]
            rows.append((d.name, len(ts.tiles), len(ts.metatiles), len(plan["used"]),
                         None if not m else (m["lossless"], m["dropped_colors"], m["err"], m["shared_tiles"]), ps))
        except Exception as ex:
            rows.append((d.name, len(ts.tiles), len(ts.metatiles), "ERR " + repr(ex)[:60], None, ps))
    rows = [r for r in rows if r[2] is not None]
    over_t = [r for r in rows if r[1] > FR_SECONDARY_TILES]
    over_m = [r for r in rows if r[2] > FR_SECONDARY_METATILES]
    seven = [r for r in rows if r[3] == 7]
    print("secondaries:", len(rows))
    for r in rows:
        print(r)
    print("over 384 tiles:", [(r[0], r[1]) for r in over_t])
    print("over 384 metatiles:", [(r[0], r[2]) for r in over_m])
    print("need 7->6 merge:", len(seven), [(r[0], r[4]) for r in seven])
    return rows


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--stats", action="store_true")
    ap.add_argument("tilesets", nargs="*")
    a = ap.parse_args()
    if a.stats:
        stats()
    else:
        convert(a.tilesets)
