#!/usr/bin/env python3
"""Crown Isles interiors v2: shared helper library (Python 3.9).

Used by map_lint.py, apply_crown_v2.py and the map builders. Import it from
any script in tools_legacy/ or tools_legacy/crown_v2/:

    import sys; sys.path.insert(0, "<FireRed Legacy>/tools_legacy/crown_v2")
    import kit

Design files
------------
Every map in scope has one JSON file, tools_legacy/crown_v2/maps/<Map>.json,
which is the source of truth for its layout and its event COORDINATES.
apply_crown_v2.py turns all of them into layouts.json entries, map.bin,
border.bin and the x/y/elevation fields of map.json. Nothing else (scripts,
flags, trainers, warp destinations, graphics) is owned by the design file.

Block cells are tokens "IIIc:e" -> written "IIICE" style as `III:CE`:
    III  metatile id, 3 hex digits (000-3FF; >= 280 is the secondary tileset)
    C    collision, 1 digit (0 walkable, 1 blocked; 2/3 never used)
    E    elevation, 1 hex digit (0 = any/stairs, 3 = normal floor, 15 = bridge)
e.g. "284:03" = metatile 0x284, walkable, elevation 3. Each row of the map is
one string of W space-separated tokens.

Builder workflow (edit ONLY your own maps/<Map>.json, nothing shared)
  1. edit maps/<Map>.json by hand or from Python (kit.Grid / kit.set_event /
     Grid.stamp for <= 4x4 vanilla pieces; record allowlist requests in the
     file's "lint_allow" with a one-line "why" - the coordinator approves)
  2. python3 tools_legacy/map_lint.py <Map> --design     (fast, no files written)
  3. python3 tools_legacy/apply_crown_v2.py              (regenerates ALL designs)
  4. python3 tools_legacy/map_lint.py <Map>              (lints the built data)
  5. python3 tools_legacy/crown_v2/kit.py render <Map>   (-> crown_v2/renders/)
  Width/height/tilesets/border may change; event COUNT, order, local_ids and
  warp destinations may not (apply refuses). Keep script-coupled spots
  (map_lint's script_xy warnings: setmetatile doors, scripted walks,
  setobjectxyperm) where the scripts expect them.

How "vanilla" is identified
---------------------------
The upstream pret/pokefirered commit the hack was forked from is
UPSTREAM_COMMIT (the parent of the hack's first commit 393a3898e, and the
merge-base of HEAD with remote `upstream/master`). Vanilla layouts and maps
are read straight out of git at that commit (layouts.json + every map.bin /
border.bin / map.json), so a layout is vanilla iff it exists at that commit,
and its blockdata is the upstream bytes even if the hack later edited the
working-tree copy (e.g. FuchsiaCity). Tileset graphics/attributes are not
modified by the hack and are read from the working tree.
"""
import json
import re
import struct
import subprocess
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

import numpy as np

TOOLS = Path(__file__).resolve().parent.parent
ROOT = TOOLS.parent
FR = Path(__file__).resolve().parents[4]   # the worktree root (beasts copy)
V2 = Path(__file__).resolve().parent
DESIGNS = V2 / "maps"
RENDERS = V2 / "renders"

BASE_COMMIT = "472ce02f5"
# deoxys copy: the Emerald Legacy Hoenn interior ports (Meteor Falls etc.) count as vanilla too
HOENN_COMMIT = "fb5f33d0d"
UPSTREAM_COMMIT = "70b76a15df8c6a6dd03d7a09e8f9eddd2e4dc29d"
NUM_METATILES_PRIMARY = 640

CROWN_MAPS = [
    # A Hollow
    "HollowIsle_BurnedTower_1F", "HollowIsle_BurnedTower_B1F", "HollowIsle_BellTower_1F",
    "HollowIsle_BellTower_2F", "HollowIsle_BellTower_Roof", "HollowIsle_House",
    # B Caves 1
    "SkyreachIsle_GaleCave_1F", "SkyreachIsle_GaleCave_2F", "MeadowmooIsle_MoomooCave",
    "GlacierIsle_GlacierPath_1F", "GlacierIsle_GlacierPath_B1F",
    # C Caves 2
    "IronfistIsle_WhirlCave_1F", "IronfistIsle_WhirlCave_B1F", "WyrmspireIsle_DragonsDen",
    # D Buildings
    "FoundryIsle_Lighthouse_1F", "FoundryIsle_Lighthouse_2F", "FoundryIsle_Lighthouse_3F",
    "ChitinIsle_ForestGate", "ChitinIsle_Woods", "SkyreachIsle_House", "MeadowmooIsle_House",
    "IronfistIsle_House", "FoundryIsle_House", "GlacierIsle_House", "WyrmspireIsle_House",
    # E League
    "CrownLeague_Lobby", "CrownLeague_SidneysRoom", "CrownLeague_PhoebesRoom",
    "CrownLeague_GlaciasRoom", "CrownLeague_DrakesRoom", "CrownLeague_StevensRoom",
]
EXTERIORS = ["JohtoIsle_" + n for n in
             ("Falkner", "Bugsy", "Whitney", "Morty", "Chuck", "Jasmine", "Pryce", "Clair")]
ALL_MAPS = CROWN_MAPS + EXTERIORS
GROUPS = {
    "A": CROWN_MAPS[0:6], "B": CROWN_MAPS[6:11], "C": CROWN_MAPS[11:14] + EXTERIORS,
    "D": CROWN_MAPS[14:25], "E": CROWN_MAPS[25:31],
}

# ----------------------------------------------------------- behaviours ----
MB_TALL_GRASS = {0x02, 0x03}
MB_SURFABLE = {0x10, 0x11, 0x12, 0x13, 0x15, 0x1A, 0x1B, 0x50, 0x51, 0x52, 0x53}
MB_WATERISH = set(range(0x10, 0x1C)) | {0x22, 0x50, 0x51, 0x52, 0x53}
MB_SAND = {0x21, 0x2B}
MB_ICE = {0x23, 0x26, 0x27}
MB_JUMP = {0x38: (1, 0), 0x39: (-1, 0), 0x3A: (0, -1), 0x3B: (0, 1)}
MB_COUNTER = 0x80
# warp-capable (field_control_avatar.c IsWarpMetatileBehavior + arrow warps):
# cave door, ladder, 4 arrow warps (exit mats), fall, regular, lavaridge,
# door, escalators, the 4 stair warps, union room
MB_WARP = set(range(0x60, 0x70)) | {0x71}
MB_NAMES = {0x00: "normal", 0x60: "cave door", 0x61: "ladder", 0x62: "east arrow", 0x63: "west arrow",
            0x64: "north arrow", 0x65: "south arrow (exit mat)", 0x66: "fall", 0x67: "regular warp",
            0x69: "door", 0x6C: "stair up-right", 0x6D: "stair up-left", 0x6E: "stair down-right",
            0x6F: "stair down-left", 0x80: "counter"}
# directional impassable (MetatileBehavior_Is*Blocked): behaviour -> blocked dirs
_BLK = {0x30: "E", 0x31: "W", 0x32: "N", 0x33: "S", 0x34: "NE", 0x35: "NW", 0x36: "SE", 0x37: "SW"}
DIR_NAME = {(1, 0): "E", (-1, 0): "W", (0, -1): "N", (0, 1): "S"}
OPP = {"E": "W", "W": "E", "N": "S", "S": "N"}


def mb_class(beh):
    """Coarse terrain class used by the edge heuristic."""
    if beh in MB_WATERISH:
        return "water"
    if beh in MB_SAND:
        return "sand"
    if beh in MB_TALL_GRASS:
        return "grass"
    if beh in MB_JUMP:
        return "ledge"
    if beh in MB_ICE:
        return "ice"
    return None


# ------------------------------------------------------------------ git ----
def _git(*args, inp=None):
    return subprocess.run(["git", "-C", str(FR)] + list(args), input=inp,
                          capture_output=True, check=True).stdout


def check_upstream():
    """Return a warning string if `upstream/master`'s merge-base moved."""
    try:
        mb = _git("merge-base", "HEAD", "upstream/master").decode().strip()
    except Exception:
        return None
    if mb != UPSTREAM_COMMIT:
        return f"merge-base HEAD upstream/master is {mb}, kit uses {UPSTREAM_COMMIT}"
    return None


def git_blobs(paths, commit=UPSTREAM_COMMIT):
    """{path: bytes} for files at `commit` (missing files are skipped)."""
    paths = list(paths)
    if not paths:
        return {}
    req = "".join(f"{commit}:{p}\n" for p in paths).encode()
    out = _git("cat-file", "--batch", inp=req)
    res, i = {}, 0
    for p in paths:
        nl = out.index(b"\n", i)
        head = out[i:nl].split()
        i = nl + 1
        if len(head) < 3 or head[1] == b"missing":
            continue
        n = int(head[2])
        res[p] = out[i:i + n]
        i += n + 1
    return res


# --------------------------------------------------------------- layouts ----
class Layout:
    """A layout's geometry + tiles. blocks: list of raw u16 (id|col<<10|elev<<12)."""

    def __init__(self, lid, W, H, primary, secondary, blocks, border, bw, bh, vanilla=False, name=None):
        self.id, self.W, self.H = lid, W, H
        self.primary, self.secondary = primary, secondary
        self.blocks, self.border, self.bw, self.bh = list(blocks), list(border), bw, bh
        self.vanilla = vanilla
        self.name = name or lid

    @property
    def pair(self):
        return (self.primary, self.secondary)

    def raw(self, x, y):
        """Raw block at map coords; outside the map = the border pattern
        (fieldmap.c GetBorderBlockAt, collision forced on)."""
        if 0 <= x < self.W and 0 <= y < self.H:
            return self.blocks[y * self.W + x]
        if not self.bw or not self.bh:
            return 0x0C00
        return self.border[(y % self.bh) * self.bw + (x % self.bw)] | 0x0C00

    def mid(self, x, y):
        return self.raw(x, y) & 0x3FF

    def col(self, x, y):
        return (self.raw(x, y) >> 10) & 3

    def elev(self, x, y):
        return self.raw(x, y) >> 12

    def ids(self, pad=0):
        """numpy array of metatile ids, padded with the border pattern."""
        a = np.zeros((self.H + 2 * pad, self.W + 2 * pad), dtype=np.int32)
        for y in range(-pad, self.H + pad):
            for x in range(-pad, self.W + pad):
                a[y + pad, x + pad] = self.mid(x, y)
        return a


def _unpack(b, n):
    n = min(n, len(b) // 2)
    return list(struct.unpack(f"<{n}H", b[:n * 2]))


@lru_cache(None)
def vanilla_layouts():
    """{layout id: Layout} for every layout at UPSTREAM_COMMIT (upstream bytes)."""
    out = {}
    # beasts copy: corpus = upstream vanilla UNION the v3 baseline (HnS ports etc.)
    for commit, pre in ((UPSTREAM_COMMIT, ""), (BASE_COMMIT, "v3:"), (HOENN_COMMIT, "el:")):
        L = json.loads(git_blobs(["data/layouts/layouts.json"], commit)["data/layouts/layouts.json"])["layouts"]
        L = [l for l in L if l]
        files = git_blobs([l["blockdata_filepath"] for l in L] + [l["border_filepath"] for l in L], commit)
        for l in L:
            W, H, bw, bh = l["width"], l["height"], l["border_width"], l["border_height"]
            out[pre + l["id"]] = Layout(pre + l["id"], W, H, l["primary_tileset"], l["secondary_tileset"],
                              _unpack(files.get(l["blockdata_filepath"], b""), W * H),
                              _unpack(files.get(l["border_filepath"], b""), bw * bh), bw, bh, True, l["name"])
    return out


@lru_cache(None)
def vanilla_maps():
    """{map name: map.json dict} at UPSTREAM_COMMIT."""
    names = [p for p in _git("ls-tree", "-r", "--name-only", UPSTREAM_COMMIT, "data/maps").decode().split("\n")
             if p.endswith("/map.json")]
    blobs = git_blobs(names)
    return {p.split("/")[-2]: json.loads(b) for p, b in blobs.items()}


def layouts_json():
    return json.loads((FR / "data/layouts/layouts.json").read_text())


def current_layout(lid, L=None):
    """Layout as it is in the working tree (what the build uses)."""
    L = L or {l["id"]: l for l in layouts_json()["layouts"] if l}
    l = L[lid]
    W, H, bw, bh = l["width"], l["height"], l["border_width"], l["border_height"]
    return Layout(lid, W, H, l["primary_tileset"], l["secondary_tileset"],
                  _unpack((FR / l["blockdata_filepath"]).read_bytes(), W * H),
                  _unpack((FR / l["border_filepath"]).read_bytes(), bw * bh), bw, bh,
                  lid in vanilla_layouts(), l["name"])


def map_json(name):
    return json.loads((FR / "data/maps" / name / "map.json").read_text())


def layout_id_for(mapname):
    return "LAYOUT_" + re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "_", mapname).upper()


# -------------------------------------------------------------- tilesets ----
def _mangle(name):
    s = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", name)
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s)
    s = re.sub(r"([a-zA-Z])(\d)", r"\1_\2", s)
    return s.lower()


# deoxys copy: gTileset_GeneralSpace is gTileset_General (same tiles, metatiles, attributes,
# animation) with only its water palettes recoloured to space, so it shares General's vanilla corpus.
TILESET_ALIAS = {"gTileset_GeneralSpace": "gTileset_General"}


def _al(g):
    return TILESET_ALIAS.get(g, g)


def tileset_dir(gname, primary):
    gname = _al(gname)
    return FR / "data/tilesets" / ("primary" if primary else "secondary") / _mangle(gname.replace("gTileset_", ""))


@lru_cache(None)
def _attrs(gname, primary):
    gname = _al(gname)
    p = tileset_dir(gname, primary) / "metatile_attributes.bin"
    b = p.read_bytes() if p.exists() else b""
    return struct.unpack(f"<{len(b)//4}I", b[:len(b) // 4 * 4])


def attr(pair, mid):
    """32-bit metatile attribute (behaviour = & 0x1FF, encounter = >>24 & 7)."""
    if mid < NUM_METATILES_PRIMARY:
        a = _attrs(pair[0], True)
        return a[mid] if mid < len(a) else None
    a = _attrs(pair[1], False)
    j = mid - NUM_METATILES_PRIMARY
    return a[j] if j < len(a) else None


def behavior(pair, mid):
    a = attr(pair, mid)
    return None if a is None else a & 0x1FF


def valid_id(pair, mid):
    return attr(pair, mid) is not None


# ---------------------------------------------------------------- corpus ----
class Corpus:
    """Everything vanilla knows about one primary+secondary tileset pair."""

    def __init__(self, pair):
        self.pair = pair
        self.layouts = [l for l in vanilla_layouts().values() if l.pair == pair and l.W and l.H]
        self.win = {}                       # (tl,tr,bl,br) -> (layout id, x, y) first seen
        self.count = defaultdict(int)
        for l in self.layouts:
            a = l.ids(pad=2)
            for y in range(a.shape[0] - 1):
                for x in range(a.shape[1] - 1):
                    w = (int(a[y, x]), int(a[y, x + 1]), int(a[y + 1, x]), int(a[y + 1, x + 1]))
                    self.count[w] += 1
                    if w not in self.win:
                        self.win[w] = (l.id, x - 2, y - 2)
        # collision/elevation per id: primary ids from every vanilla layout on
        # this primary, secondary ids from every one on this secondary
        self.colls, self.elevs = defaultdict(set), defaultdict(set)
        for l in vanilla_layouts().values():
            same_p, same_s = l.primary == pair[0], l.secondary == pair[1]
            if not (same_p or same_s):
                continue
            for r in l.blocks:
                m = r & 0x3FF
                if (m < NUM_METATILES_PRIMARY and same_p) or (m >= NUM_METATILES_PRIMARY and same_s):
                    self.colls[m].add((r >> 10) & 3)
                    self.elevs[m].add(r >> 12)
        self.id_count = defaultdict(int)
        for l in self.layouts:
            for r in l.blocks:
                self.id_count[r & 0x3FF] += 1

    def has(self, w, strict=False):
        """Seen in a vanilla layout on this exact pair; or, for a window made
        only of PRIMARY ids (whose graphics don't depend on the secondary),
        in any vanilla layout on the same primary (unless strict)."""
        w = tuple(w)
        if w in self.win:
            return True
        if not strict and all(i < NUM_METATILES_PRIMARY for i in w):
            return w in primary_windows(self.pair[0])
        return False

    def windows_with(self, mid, limit=20):
        """2x2 windows (tl,tr,bl,br) containing `mid`, most common first."""
        ws = [w for w in self.win if mid in w]
        ws.sort(key=lambda w: -self.count[w])
        return [(w, self.count[w], self.win[w]) for w in ws[:limit]]

    def neighbours(self, mid, side):
        """ids seen directly E/W/N/S of `mid` in vanilla, with counts."""
        out = defaultdict(int)
        for w, n in self.count.items():
            tl, tr, bl, br = w
            if side == "E":
                if tl == mid: out[tr] += n
                if bl == mid: out[br] += n
            elif side == "W":
                if tr == mid: out[tl] += n
                if br == mid: out[bl] += n
            elif side == "S":
                if tl == mid: out[bl] += n
                if tr == mid: out[br] += n
            elif side == "N":
                if bl == mid: out[tl] += n
                if br == mid: out[tr] += n
        return dict(sorted(out.items(), key=lambda kv: -kv[1]))

    def examples(self, mid, limit=10):
        """Vanilla places where `mid` is used: [(layout id, x, y, raw)]."""
        out = []
        for l in self.layouts:
            for i, r in enumerate(l.blocks):
                if r & 0x3FF == mid:
                    out.append((l.id, i % l.W, i // l.W, r))
                    if len(out) >= limit:
                        return out
        return out


@lru_cache(None)
def primary_windows(primary):
    primary = _al(primary)
    """All-primary-id 2x2 windows from every vanilla layout on `primary`
    (border-padded like Corpus)."""
    out = set()
    for l in vanilla_layouts().values():
        if l.primary != primary or not l.W or not l.H:
            continue
        a = l.ids(pad=2)
        for y in range(a.shape[0] - 1):
            for x in range(a.shape[1] - 1):
                w = (int(a[y, x]), int(a[y, x + 1]), int(a[y + 1, x]), int(a[y + 1, x + 1]))
                if max(w) < NUM_METATILES_PRIMARY:
                    out.add(w)
    return out


@lru_cache(None)
def corpus(primary, secondary):
    primary, secondary = _al(primary), _al(secondary)
    return Corpus((primary, secondary))


@lru_cache(None)
def originality_index():
    """{6x6 id window bytes: vanilla layout id} for every 6x6 window with
    >= 4 distinct metatile ids in any vanilla layout (any tileset)."""
    idx = {}
    for l in vanilla_layouts().values():
        if l.W < 6 or l.H < 6:
            continue
        for key in _windows6(np.array(l.blocks, dtype=np.uint16).reshape(l.H, l.W) & 0x3FF):
            idx.setdefault(key[2], l.id)
    return idx


def _windows6(a):
    """yield (x, y, bytes) for every 6x6 window with >= 4 distinct ids."""
    H, W = a.shape
    if H < 6 or W < 6:
        return
    v = np.lib.stride_tricks.sliding_window_view(a.astype(np.uint16), (6, 6))
    flat = v.reshape(v.shape[0], v.shape[1], 36)
    s = np.sort(flat, axis=2)
    distinct = 1 + (np.diff(s.astype(np.int32), axis=2) != 0).sum(axis=2)
    for y, x in zip(*np.nonzero(distinct >= 4)):
        yield int(x), int(y), flat[y, x].tobytes()


def windows6(layout):
    return list(_windows6(np.array(layout.blocks, dtype=np.uint16).reshape(layout.H, layout.W) & 0x3FF))


# ------------------------------------------------------------- movement ----
def reach(lay, starts, blocked=(), surf=False):
    """Engine-rule flood fill. Returns {(x, y): needs_surf}.

    collision bits block; elevation: moving from z into a tile of elevation t
    is blocked when z != 0 and t not in (0, 15) and t != z; the player's z
    becomes t unless t or the old tile is 15 (bridges). Ledges (JUMP_*)
    hop two tiles in their direction. Directional-impassable behaviours.
    SURF (if allowed): start from z == 3 onto collision-0 surfable water,
    leave water only onto an elevation-3 tile (CanStopSurfing)."""
    from collections import deque
    pair = lay.pair
    W, H = lay.W, lay.H
    blocked = set(blocked)

    def inside(x, y):
        return 0 <= x < W and 0 <= y < H

    def beh(x, y):
        return behavior(pair, lay.mid(x, y)) or 0

    def dir_blocked(b, d):
        return d in _BLK.get(b, "")

    def bfs(can_surf):
        seen = set()
        q = deque()
        for (sx, sy) in starts:
            st = (sx, sy, lay.elev(sx, sy), False)
            seen.add(st)
            q.append(st)
        while q:
            x, y, z, surfing = q.popleft()
            here_b = beh(x, y)
            for (dx, dy), dn in DIR_NAME.items():
                if dir_blocked(here_b, dn):
                    continue
                nx, ny = x + dx, y + dy
                if not inside(nx, ny) or (nx, ny) in blocked:
                    continue
                tb = beh(nx, ny)
                if dir_blocked(tb, OPP[dn]):
                    continue
                if not surfing and MB_JUMP.get(tb) == (dx, dy):
                    lx, ly = nx + dx, ny + dy
                    if inside(lx, ly) and not lay.col(lx, ly) and (lx, ly) not in blocked:
                        te = lay.elev(lx, ly)
                        st = (lx, ly, z if te == 15 else te, False)
                        if st not in seen:
                            seen.add(st)
                            q.append(st)
                    continue
                if lay.col(nx, ny):
                    continue
                te = lay.elev(nx, ny)
                wet = tb in MB_SURFABLE
                if surfing:
                    if wet:
                        st = (nx, ny, z, True)
                    elif te == 3:
                        st = (nx, ny, 3, False)
                    else:
                        continue
                elif wet:
                    if not can_surf or z != 3:
                        continue
                    st = (nx, ny, te, True)
                else:
                    if z != 0 and te not in (0, 15) and te != z:
                        continue
                    nz = z if (te == 15 or lay.elev(x, y) == 15) else te
                    st = (nx, ny, nz, False)
                if st not in seen:
                    seen.add(st)
                    q.append(st)
        return {(x, y) for x, y, _, _ in seen}

    foot = bfs(False)
    allr = bfs(True) if surf else foot
    return {t: t not in foot for t in allr}


# --------------------------------------------------------- design files ----
def tok(raw):
    return f"{raw & 0x3FF:03X}:{(raw >> 10) & 3}{raw >> 12:X}"


def untok(t):
    m = re.fullmatch(r"([0-9A-Fa-f]{3}):([0-3])([0-9A-Fa-f])", t)
    if not m:
        raise ValueError(f"bad block token {t!r} (want e.g. 284:03)")
    return int(m.group(1), 16) | (int(m.group(2)) << 10) | (int(m.group(3), 16) << 12)


def raw(mid, col=0, elev=3):
    return mid | (col << 10) | (elev << 12)


def rows_to_blocks(rows, W, H, what="blocks"):
    if len(rows) != H:
        raise ValueError(f"{what}: {len(rows)} rows, height is {H}")
    out = []
    for y, r in enumerate(rows):
        ts = r.split()
        if len(ts) != W:
            raise ValueError(f"{what} row {y}: {len(ts)} cells, width is {W}")
        out += [untok(t) for t in ts]
    return out


def blocks_to_rows(blocks, W):
    return [" ".join(tok(b) for b in blocks[i:i + W]) for i in range(0, len(blocks), W)]


def design_path(name):
    return DESIGNS / f"{name}.json"


def load_design(name):
    return json.loads(design_path(name).read_text())


def design_layout(d):
    """Layout object from a design dict (no files touched)."""
    l = d["layout"]
    W, H = l["width"], l["height"]
    b = d["border"]
    return Layout(l["id"], W, H, l["primary_tileset"], l["secondary_tileset"],
                  rows_to_blocks(d["blocks"], W, H), rows_to_blocks(b["rows"], b["width"], b["height"], "border"),
                  b["width"], b["height"], False, l["name"])


def save_design(d):
    """Write a design dict with stable formatting (one map row per line)."""
    design_path(d["map"]).write_text(dumps_design(d))


def dumps_design(d):
    def j(v):
        return json.dumps(v, ensure_ascii=False)
    keys = list(d)
    parts = []
    for k in keys:
        v = d[k]
        if k in ("blocks",) or (k == "border"):
            if k == "border":
                inner = ",\n".join(f"    {j(r)}" for r in v["rows"])
                parts.append(f'  "border": {{"width": {v["width"]}, "height": {v["height"]}, "rows": [\n{inner}\n  ]}}')
            else:
                inner = ",\n".join(f"    {j(r)}" for r in v)
                parts.append(f'  "blocks": [\n{inner}\n  ]')
        elif isinstance(v, list) and v and isinstance(v[0], dict):
            inner = ",\n".join(f"    {j(e)}" for e in v)
            parts.append(f'  {j(k)}: [\n{inner}\n  ]')
        else:
            parts.append(f"  {j(k)}: {j(v)}")
    return "{\n" + ",\n".join(parts) + "\n}\n"


class Grid:
    """Mutable view of a design's blocks for builders:

        g = kit.Grid(kit.load_design("HollowIsle_House"))
        g.set(3, 4, 0x284, col=0, elev=3)
        g.stamp(3, 1, "LAYOUT_HOUSE1", 1, 1, 2, 2)       # copy a <= 4x4 piece of vanilla
        g.save()
    """

    def __init__(self, d):
        self.d = d
        self.lay = design_layout(d)
        self.W, self.H = self.lay.W, self.lay.H
        self.blocks = self.lay.blocks

    def get(self, x, y):
        return self.blocks[y * self.W + x]

    def set(self, x, y, mid, col=0, elev=3):
        self.blocks[y * self.W + x] = raw(mid, col, elev)

    def set_raw(self, x, y, r):
        self.blocks[y * self.W + x] = r

    def fill(self, x0, y0, w, h, mid, col=0, elev=3):
        for y in range(y0, y0 + h):
            for x in range(x0, x0 + w):
                self.set(x, y, mid, col, elev)

    def resize(self, W, H, fill_raw):
        nb = [fill_raw] * (W * H)
        for y in range(min(H, self.H)):
            for x in range(min(W, self.W)):
                nb[y * W + x] = self.blocks[y * self.W + x]
        self.W, self.H, self.blocks = W, H, nb

    def stamp(self, x, y, src_layout, sx, sy, w, h, keep_bits=True):
        """Copy a w x h (<= 4x4) rect of a VANILLA layout to (x, y). Records
        provenance in design["stamps"]."""
        if w > 4 or h > 4:
            raise ValueError("stamps are at most 4x4 metatiles (spec)")
        src = vanilla_layouts()[src_layout]
        if src.pair != self.lay.pair:
            raise ValueError(f"{src_layout} uses {src.pair}, this map uses {self.lay.pair}")
        for dy in range(h):
            for dx in range(w):
                r = src.raw(sx + dx, sy + dy)
                if not keep_bits:
                    r = (r & 0x3FF) | (self.get(x + dx, y + dy) & 0xFC00)
                self.set_raw(x + dx, y + dy, r)
        st = self.d.setdefault("stamps", [])
        rec = {"at": [x, y], "from": src_layout, "src": [sx, sy], "size": [w, h]}
        if rec not in st:
            st.append(rec)

    def to_design(self):
        self.d["layout"]["width"], self.d["layout"]["height"] = self.W, self.H
        self.d["blocks"] = blocks_to_rows(self.blocks, self.W)
        return self.d

    def save(self):
        save_design(self.to_design())


def set_event(d, kind, key, x, y, elev=None):
    """Move an event in a design: kind in objects/warps/coord_events/bg_events;
    key = local_id (objects) or index."""
    evs = d[kind]
    e = next(e for e in evs if e.get("local_id") == key) if kind == "objects" and isinstance(key, str) else evs[key]
    e["x"], e["y"] = x, y
    if elev is not None:
        e["elevation"] = elev


# ---------------------------------------------------------------- render ----
def render(mapname, out=None, scale=3, grid=True):
    """Render the map AS BUILT (run apply_crown_v2.py first) to a PNG at
    `scale`x with an optional coordinate grid. Default output:
    tools_legacy/crown_v2/renders/<map>.png. Returns the path."""
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    import render_maps as RM
    from PIL import Image, ImageDraw
    RENDERS.mkdir(parents=True, exist_ok=True)
    RM.OUT = RENDERS / "_overlays"                    # keep docs/maps untouched
    RM.OUT.mkdir(parents=True, exist_ok=True)
    layouts = {l["id"]: l for l in layouts_json()["layouts"] if l}
    im = RM.render(mapname, layouts)
    im = im.resize((im.width * scale, im.height * scale), Image.NEAREST)
    if grid:
        dr = ImageDraw.Draw(im)
        c = 16 * scale
        for x in range(0, im.width, c):
            dr.line([(x, 0), (x, im.height)], fill=(255, 255, 255), width=1)
        for y in range(0, im.height, c):
            dr.line([(0, y), (im.width, y)], fill=(255, 255, 255), width=1)
        for y in range(0, im.height // c):
            for x in range(0, im.width // c):
                if x % 5 == 0 and y % 5 == 0:
                    dr.text((x * c + 2, y * c + 1), f"{x},{y}", fill=(255, 255, 0))
    out = Path(out) if out else RENDERS / f"{mapname}.png"
    im.save(out)
    return out


# ------------------------------------------------------------------- CLI ----
def _cli(argv):
    """python3 tools_legacy/crown_v2/kit.py <command> ...

      render MAP [MAP ...]        3x PNG with coordinate grid -> crown_v2/renders/
                                  (renders what is BUILT: run apply_crown_v2.py first)
      windows MAP ID              vanilla 2x2 windows (TL TR BL BR) containing metatile ID
                                  (hex) on MAP's tileset pair, most common first
      neighbours MAP ID           ids vanilla puts E/W/N/S of ID
      examples MAP ID             vanilla layouts + x,y where ID is used (stamp sources)
      show LAYOUT_ID X Y W H      print a rect of a vanilla layout as design tokens
      layouts MAP                 vanilla layouts on MAP's tileset pair (corpus members)
    """
    if not argv or argv[0] in ("-h", "--help"):
        print(_cli.__doc__)
        return
    cmd, args = argv[0], argv[1:]
    if cmd == "render":
        for n in args:
            print(render(n))
        return
    if cmd == "show":
        l = vanilla_layouts()[args[0]]
        x0, y0, w, h = (int(a) for a in args[1:5])
        for y in range(y0, y0 + h):
            print(" ".join(tok(l.raw(x, y)) for x in range(x0, x0 + w)))
        return
    d = load_design(args[0])
    pair = (d["layout"]["primary_tileset"], d["layout"]["secondary_tileset"])
    C = corpus(*pair)
    hx = lambda w: " ".join(f"{i:03X}" for i in w)  # noqa: E731
    if cmd == "layouts":
        for l in C.layouts:
            print(l.id, f"{l.W}x{l.H}")
        return
    mid = int(args[1], 16)
    print(f"{mid:03X}: behaviour 0x{behavior(pair, mid) or 0:02X}, vanilla collision {sorted(C.colls.get(mid, []))}"
          f", elevation {sorted(C.elevs.get(mid, []))}, used {C.id_count.get(mid, 0)}x on this pair")
    if cmd == "windows":
        for w, n, (lid, x, y) in C.windows_with(mid, 40):
            print(f"  {hx(w)}  x{n:<4} e.g. {lid} @ {x},{y}")
    elif cmd == "neighbours":
        for side in "NSWE":
            print(f"  {side}: " + ", ".join(f"{i:03X}x{n}" for i, n in list(C.neighbours(mid, side).items())[:12]))
    elif cmd == "examples":
        for lid, x, y, r in C.examples(mid, 30):
            print(f"  {lid} @ {x},{y}  {tok(r)}")


if __name__ == "__main__":
    import sys as _sys
    _cli(_sys.argv[1:])
