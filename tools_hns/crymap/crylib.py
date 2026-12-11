#!/usr/bin/env python3
"""Crystal <-> FireRed(HnS port) map comparison library (Python 3.9).

Crystal side : ../pokecrystal  maps/*.blk, tileset png + *_metatiles.bin + *_collision.asm + *_palette_map.asm, bg_tiles.pal
               Crystal block = 4x4 tiles (32px) = 2x2 "steps".  One step == one of our 16x16 metatiles.
Our side     : worktree layouts.json + map.bin + the Hns tileset files the build includes (via hns_render.fr_paths semantics).
Both sides are reduced to a STEP grid of terrain classes (see CLASSES) so they can be compared cell by cell.
"""
import json, os, re, struct
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
FR = HERE.parent.parent                    # worktree root
CRY = FR.parent / "pokecrystal"
SCRATCH = None

# ---------------------------------------------------------------- Crystal
PAL_NAMES = ["GRAY", "RED", "GREEN", "WATER", "YELLOW", "BROWN", "ROOF", "TEXT"]
COLL = {0x00: "floor", 0x07: "wall", 0x12: "tree", 0x14: "tall", 0x15: "tree", 0x18: "tall", 0x1a: "tree", 0x1c: "tall",
        0x23: "ice", 0x24: "water", 0x27: "water", 0x29: "water", 0x21: "water", 0x30: "water", 0x31: "water", 0x32: "water",
        0x33: "water", 0x38: "water", 0x39: "water", 0x3a: "water", 0x3b: "water", 0x60: "pit",
        0x70: "door", 0x71: "door", 0x72: "door", 0x73: "door", 0x74: "door", 0x75: "door", 0x76: "door", 0x77: "door", 0x78: "door",
        0x79: "door", 0x7a: "door", 0x7b: "door", 0x7c: "door", 0x7d: "door", 0x7e: "door", 0x7f: "door",
        0x10: "tall", 0x08: "tree", 0x28: "water", 0x2b: "ice", 0x2c: "water"}
for v in (0xa0, 0xa1, 0xa2, 0xa3, 0xa4, 0xa5, 0xa6, 0xa7): COLL[v] = "ledge"   # HOP_*
COLL.update({0x01: "wall", 0x03: "wall", 0x04: "wall", 0x90: "wall", 0x91: "wall", 0x93: "wall", 0x94: "wall", 0x95: "wall",
             0x96: "wall", 0x97: "wall", 0x98: "wall", 0x9c: "wall"})
HOPS = {}   # filled from collision_constants (HOP_*)


def _collision_names():
    names = {}
    for m in re.finditer(r"DEF COLL_(\w+)\s+EQU \$([0-9a-fA-F]+)", (CRY / "constants/collision_constants.asm").read_text()):
        names[m.group(1)] = int(m.group(2), 16)
    return names


COLL_NAMES = _collision_names()


def coll_class(name):
    v = COLL_NAMES.get(name)
    if name.startswith("HOP_"): return "ledge"
    if v is None: return "wall"
    return COLL.get(v, "wall")


def read_tilecoll(tileset):
    out = []
    for m in re.finditer(r"tilecoll (\w+), (\w+), (\w+), (\w+)", (CRY / ("data/tilesets/%s_collision.asm" % tileset)).read_text()):
        out.append([coll_class(x) for x in m.groups()])
    return out


def read_pal_file():
    secs, cur = {}, None
    for ln in (CRY / "gfx/tilesets/bg_tiles.pal").read_text().splitlines():
        s = ln.strip()
        if s.startswith(";") and len(s.split()) == 2: cur = s.split()[1]; secs[cur] = []
        elif s.startswith("RGB") and cur:
            nums = [int(x) for x in re.findall(r"\d+", s.split(";")[0])]
            secs[cur].append([tuple(int(round(c * 255 / 31)) for c in nums[i:i + 3]) for i in range(0, 12, 3)])
    return secs


def read_palmap(tileset):
    """tile id (0..0xdf, png index mapping handled by caller) -> palette index list of 8-per-line names"""
    pm = []
    for ln in (CRY / ("gfx/tilesets/%s_palette_map.asm" % tileset)).read_text().splitlines():
        s = ln.strip()
        if s.startswith("tilepal"):
            pm.append([PAL_NAMES.index(x.strip()) for x in s[len("tilepal"):].split(",")[1:]])
    return pm


class CryTileset:
    def __init__(self, name):
        self.name = name
        im = Image.open(CRY / ("gfx/tilesets/%s.png" % name))
        a = np.array(im, dtype=np.uint8)
        # 2-bit gray: png index 0 = white .. 3 = black ; pokecrystal png is 'L' with values 255,170,85,0
        self.idx = (3 - np.round(a / 85.0)).astype(np.int64).clip(0, 3)
        h, w = self.idx.shape
        self.tiles = [self.idx[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8] for ty in range(h // 8) for tx in range(w // 8)]
        raw = (CRY / ("data/tilesets/%s_metatiles.bin" % name)).read_bytes()
        self.meta = [list(raw[i:i + 16]) for i in range(0, len(raw), 16)]
        self.coll = read_tilecoll(name)
        try:
            self.palmap = read_palmap(name)
        except FileNotFoundError:
            self.palmap = []
        self.pals = read_pal_file()
        own = CRY / ("gfx/tilesets/%s.pal" % name)
        if own.exists():
            cols = [tuple(int(round(c * 255 / 31)) for c in map(int, re.findall(r"\d+", ln.split(";")[0])[:3]))
                    for ln in own.read_text().splitlines() if ln.strip().startswith("RGB")]
            if len(cols) >= 32: self.pals["day"] = [cols[i * 4:i * 4 + 4] for i in range(8)]

    def tile_png_index(self, tid):
        """metatile byte -> (png tile index, bank).  <0x60 bank0 tile; >=0x80 bank1 tile id-0x80 stored after the first 0x60."""
        if tid < 0x60: return tid, 0
        if tid >= 0x80: return tid - 0x20, 1
        return None, 0

    def tile_pal_name(self, tid):
        i, bank = self.tile_png_index(tid)
        if i is None: return 6   # ROOF
        flat = [p for line in self.palmap for p in line]
        return flat[i] if i < len(flat) else 0

    def render_block(self, bid, pal):
        out = np.zeros((32, 32, 3), np.uint8)
        m = self.meta[bid] if bid < len(self.meta) else [0] * 16
        for k in range(16):
            i, bank = self.tile_png_index(m[k])
            ox, oy = (k % 4) * 8, (k // 4) * 8
            if i is None or i >= len(self.tiles):
                out[oy:oy + 8, ox:ox + 8] = (200, 160, 160); continue
            p = pal[self.tile_pal_name(m[k])]
            lut = np.array(p, np.uint8)
            out[oy:oy + 8, ox:ox + 8] = lut[self.tiles[i]]
        return out


def cry_map_index():
    """Crystal map file name -> dict(w,h,tileset,env)"""
    consts = {}
    for m in re.finditer(r"map_const (\w+),\s*(\d+),\s*(\d+)", (CRY / "constants/map_constants.asm").read_text()):
        consts[m.group(1)] = (int(m.group(2)), int(m.group(3)))
    attrs = {}
    for m in re.finditer(r"map_attributes (\w+), (\w+),", (CRY / "data/maps/attributes.asm").read_text()):
        attrs[m.group(1)] = m.group(2)
    maps = {}
    for m in re.finditer(r"^\s+map (\w+), TILESET_(\w+), (\w+),", (CRY / "data/maps/maps.asm").read_text(), re.M):
        n = m.group(1)
        if n in attrs and attrs[n] in consts:
            w, h = consts[attrs[n]]
            maps[n] = dict(w=w, h=h, tileset=m.group(2).lower(), env=m.group(3))
    return maps


_TS = {}


_BLK = None


def blk_files():
    """Crystal map name -> maps/*.blk path, from data/maps/blocks.asm (several labels can share one INCBIN)"""
    global _BLK
    if _BLK is None:
        _BLK, labels = {}, []
        for ln in (CRY / "data/maps/blocks.asm").read_text().splitlines():
            m = re.match(r"(\w+)_Blocks:", ln.strip())
            if m: labels.append(m.group(1)); continue
            m = re.search(r'INCBIN "(maps/[^"]+\.blk)"', ln)
            if m:
                for l in labels: _BLK[l] = m.group(1)
                labels = []
    return _BLK


def cry_load(name, idx=None):
    idx = idx or cry_map_index()
    info = idx[name]
    ts = _TS.setdefault(info["tileset"], CryTileset(info["tileset"]))
    bp = CRY / ("maps/%s.blk" % name)
    if not bp.exists(): bp = CRY / ("maps/%s.blk" % name.replace("BugContest", ""))
    if not bp.exists(): bp = CRY / blk_files().get(name, "maps/%s.blk" % name)         # shared layouts (Pokecenter1F, marts ...) go through blocks.asm
    blk = list(bp.read_bytes())
    assert len(blk) == info["w"] * info["h"], (name, len(blk), info)
    return info, ts, blk


def cry_render(name, idx=None):
    info, ts, blk = cry_load(name, idx)
    pal = ts.pals["day"]
    W, H = info["w"], info["h"]
    img = np.zeros((H * 32, W * 32, 3), np.uint8)
    cache = {}
    for y in range(H):
        for x in range(W):
            b = blk[y * W + x]
            if b not in cache: cache[b] = ts.render_block(b, pal)
            img[y * 32:y * 32 + 32, x * 32:x * 32 + 32] = cache[b]
    return img


def cry_steps(name, idx=None):
    """-> (classes[2H][2W] of raw collision class strings, rgb image 32px/block)"""
    info, ts, blk = cry_load(name, idx)
    W, H = info["w"], info["h"]
    g = [[None] * (2 * W) for _ in range(2 * H)]
    for y in range(H):
        for x in range(W):
            b = blk[y * W + x]
            c = ts.coll[b] if b < len(ts.coll) else ["wall"] * 4
            g[2 * y][2 * x], g[2 * y][2 * x + 1], g[2 * y + 1][2 * x], g[2 * y + 1][2 * x + 1] = c
    return g


# ---------------------------------------------------------------- our side
import sys
sys.path.insert(0, str(FR / "tools_hns"))
os.environ["HOENN_FR"] = str(FR)
import hns_render as H
H.FR = FR


def our_load(name):
    j = json.loads((FR / "data/maps" / name / "map.json").read_text())
    l = next(x for x in json.loads((FR / "data/layouts/layouts.json").read_text())["layouts"] if x.get("id") == j["layout"])
    blocks = [v for (v,) in struct.iter_unpack("<H", (FR / l["blockdata_filepath"]).read_bytes())]
    return j, l, blocks


def our_render(name):
    img, errs, blocks, l = H.render_fr(name)
    return img


def _attr_tables():
    sys.path.insert(0, str(FR / "tools_hns"))
    import check_map_edges as C
    return C


_AT = None


def our_steps(name):
    """-> classes[H][W] per metatile (coll from map.bin bits + behaviour attributes), rgb mean per cell computed by caller"""
    global _AT
    C = _attr_tables()
    if _AT is None: _AT = C.Attrs()
    j, l, blocks = our_load(name)
    W, Hh = l["width"], l["height"]
    g = [[None] * W for _ in range(Hh)]
    for y in range(Hh):
        for x in range(W):
            v = blocks[y * W + x]
            mid, col = v & 0x3FF, (v >> 10) & 3
            a = _AT.get(l, mid)
            beh, terr = a & 0x1FF, (a >> 9) & 0x1F
            g[y][x] = our_class(beh, terr, col)
    return g


# solid ledge-lip art pieces without a jump behaviour (corner of an L ledge): they are ledge art, not rock
LEDGE_ART = {141}
SURF = {0x10, 0x11, 0x12, 0x13, 0x15, 0x1A, 0x1B, 0x72, 0x73}


def our_class(beh, terr, col):
    if beh in SURF or terr in (2, 3): return "water"
    if beh in (0x38, 0x39, 0x3A, 0x3B): return "ledge"
    if 0x60 <= beh <= 0x6F or beh in (0x69, 0x6A, 0x6B, 0x6C, 0x6D, 0x6E, 0x6F, 0x70, 0x71): return "door"
    if beh in (0x02, 0x07) or terr == 1: return "tall"
    if beh in (0x20, 0x21, 0x22, 0x23): return "ice" if beh in (0x20,) else "floor"
    if col: return "wall"
    return "floor"


# ---------------------------------------------------------------- reduction to comparable fine classes
FINE = ["path", "grass", "tall", "water", "ledge", "door", "tree", "rock", "ice"]
COARSE = {"path": "open", "grass": "open", "door": "open", "ice": "open", "tall": "tall", "water": "water", "ledge": "ledge",
          "tree": "solid", "rock": "solid"}


def _green(rgb, floor=True):
    r, g, b = rgb
    return (g > r + 50 and g > b + 20) if floor else (g > r + 15 and g > b + 12)


def cell_means(img, W, Hh, px):
    a = img[:Hh * px, :W * px].reshape(Hh, px, W, px, 3).astype(np.float32)
    return a.mean(axis=(1, 3))


def fine_grid(raw, means):
    Hh, W = len(raw), len(raw[0])
    out = [[None] * W for _ in range(Hh)]
    for y in range(Hh):
        for x in range(W):
            c = raw[y][x]
            green = _green(means[y, x], c == "floor")
            if c == "floor": out[y][x] = "grass" if green else "path"
            elif c in ("wall", "pit"): out[y][x] = "tree" if (green and c == "wall") else "rock"
            elif c == "tree": out[y][x] = "tree"
            else: out[y][x] = c if c in FINE else "rock"
    return out


def reachable(fine, seeds, cut_ok=(), edge_seeds_=()):
    """Passable components that hold a warp seed, plus components that touch a connected edge and are not tiny ribbons
    (>= 30% of the largest component) - decorative mountain-top filler on the border is floor in the collision data but unreachable."""
    Hh, W = len(fine), len(fine[0])
    block = {"tree", "rock"}
    comp = [[-1] * W for _ in range(Hh)]
    sizes = []
    for y0 in range(Hh):
        for x0 in range(W):
            if comp[y0][x0] != -1 or (fine[y0][x0] in block and (x0, y0) not in cut_ok): continue
            cid = len(sizes); comp[y0][x0] = cid; st = [(x0, y0)]; n = 0
            while st:
                x, y = st.pop(); n += 1
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < W and 0 <= ny < Hh and comp[ny][nx] == -1 and not (fine[ny][nx] in block and (nx, ny) not in cut_ok):
                        comp[ny][nx] = cid; st.append((nx, ny))
            sizes.append(n)
    keep = set()
    big = max(sizes) if sizes else 0
    for x, y in seeds:
        if 0 <= x < W and 0 <= y < Hh and comp[y][x] >= 0: keep.add(comp[y][x])
    live = set()      # components that hold real terrain (grass / tall grass / water / door), not just brown filler
    for y in range(Hh):
        for x in range(W):
            if comp[y][x] >= 0 and fine[y][x] in ("grass", "tall", "water", "door", "ledge"): live.add(comp[y][x])
    for x, y in edge_seeds_:
        c = comp[y][x]
        if c >= 0 and sizes[c] >= 0.3 * big and c in live: keep.add(c)
    return [[comp[y][x] in keep for x in range(W)] for y in range(Hh)]


def cry_warps_conns(name):
    p = CRY / ("maps/%s.asm" % name)
    txt = p.read_text() if p.exists() else ""
    warps = [(int(a), int(b)) for a, b in re.findall(r"warp_event\s+(\d+),\s*(\d+),", txt)]
    ats = (CRY / "data/maps/attributes.asm").read_text()
    m = re.search(r"map_attributes %s,[^\n]*\n((?:\tconnection[^\n]*\n)*)" % name, ats)
    sides = re.findall(r"connection (\w+)", m.group(1)) if m else []
    return warps, sides


def edge_seeds(fine, sides, W, Hh):
    s = []
    for d in sides:
        if d in ("west", "left"): s += [(0, y) for y in range(Hh)]
        if d in ("east", "right"): s += [(W - 1, y) for y in range(Hh)]
        if d in ("north", "up"): s += [(x, 0) for x in range(W)]
        if d in ("south", "down"): s += [(x, Hh - 1) for x in range(W)]
    return [(x, y) for x, y in s if fine[y][x] not in ("tree", "rock")]


def cry_step_names(name, idx=None):
    """raw collision constant names per step (HOP_DOWN, WALL, ...)"""
    info, ts, blk = cry_load(name, idx)
    W, H = info["w"], info["h"]
    names = [[m.groups() for m in re.finditer(r"tilecoll (\w+), (\w+), (\w+), (\w+)", (CRY / ("data/tilesets/%s_collision.asm" % ts.name)).read_text())][b] for b in blk]
    g = [[None] * (2 * W) for _ in range(2 * H)]
    for y in range(H):
        for x in range(W):
            c = names[y * W + x]
            g[2 * y][2 * x], g[2 * y][2 * x + 1], g[2 * y + 1][2 * x], g[2 * y + 1][2 * x + 1] = c
    return g


def visual_ledges(fine, names, means):
    """Crystal's ledge ART sits one step BELOW the HOP_* collision step (collision step is plain ground, the wall step under it carries the
    ledge lip), and a HOP_DOWN_LEFT / HOP_DOWN_RIGHT corner adds a vertical lip on the wall column beside it.  Re-label those cells as 'ledge'
    and the HOP step itself as the ground it visually is."""
    Hh, W = len(fine), len(fine[0])
    for y in range(Hh):
        for x in range(W):
            n = names[y][x]
            if not n.startswith("HOP_"): continue
            fine[y][x] = "grass" if _green(means[y, x], True) else "path"
    for y in range(Hh):
        for x in range(W):
            n = names[y][x]
            if not n.startswith("HOP_DOWN"): continue
            if y + 1 < Hh and names[y + 1][x] == "WALL": fine[y + 1][x] = "ledge"
            side = -1 if n.endswith("LEFT") else 1 if n.endswith("RIGHT") else 0
            if side and 0 <= x + side < W and names[y][x + side] == "WALL":
                yy = y
                while yy < Hh and names[yy][x + side] == "WALL": fine[yy][x + side] = "ledge"; yy += 1


def cry_fine(name, idx=None):
    raw = cry_steps(name, idx)
    img = cry_render(name, idx)
    Hh, W = len(raw), len(raw[0])
    means = cell_means(img, W, Hh, 16)
    fine = fine_grid(raw, means)
    visual_ledges(fine, cry_step_names(name, idx), means)
    warps, sides = cry_warps_conns(name)
    cut = set()
    seeds = list(warps); es = edge_seeds(fine, sides, W, Hh)
    # cut trees: raw class 'tree' from COLL_CUT_TREE is passable for reachability
    for y in range(Hh):
        for x in range(W):
            if raw[y][x] == "tree": cut.add((x, y))
    # seed: tiles next to warp doors too (door tile itself is the seed)
    seen = reachable(fine, seeds, cut, es)
    for y in range(Hh):
        for x in range(W):
            if not seen[y][x] and fine[y][x] in ("path", "grass", "tall", "ice", "ledge"): fine[y][x] = "rock"
    return fine, img


def our_fine(name):
    raw = our_steps(name)
    img = our_render(name)
    Hh, W = len(raw), len(raw[0])
    fine = fine_grid(raw, cell_means(img, W, Hh, 16))
    j, l, blocks = our_load(name)
    for y in range(Hh):                      # building art (secondary-tileset metatiles, id >= 640) is rock-class, never a green 'tree' because of a green roof
        for x in range(W):
            if (blocks[y * W + x] & 0x3FF) >= 640 and fine[y][x] == "tree": fine[y][x] = "rock"
            if (blocks[y * W + x] & 0x3FF) in LEDGE_ART: fine[y][x] = "ledge"
    seeds = [(w["x"], w["y"]) for w in j.get("warp_events", [])]
    sides = [c["direction"] for c in j.get("connections", [])]
    es = edge_seeds(fine, sides, W, Hh)
    seen = reachable(fine, seeds, (), es)
    for y in range(Hh):
        for x in range(W):
            if not seen[y][x] and fine[y][x] in ("path", "grass", "tall", "ice", "ledge"): fine[y][x] = "rock"
    return fine, img
