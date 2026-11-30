"""lib.py - shared writer for the beast-home maps (layouts, map.json, groups, includes)."""
import json
import re
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]            # worktree root
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "lint" / "crown_v2"))
import kit            # noqa: E402
import tilesolve as T  # noqa: E402

sys.setrecursionlimit(1000000)

import fcntl  # noqa: E402
import contextlib  # noqa: E402


@contextlib.contextmanager
def locked():
    """Serialise read-modify-write of the shared json / event_scripts files between builders."""
    with open(ROOT / ".beasts.lock", "w") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(f, fcntl.LOCK_UN)
GROUP = "gMapGroup_JohtoHnSInterior"


def read_layout_blocks(layout_id):
    lj = json.loads((ROOT / "data/layouts/layouts.json").read_text())
    l = [x for x in lj["layouts"] if x and x["id"] == layout_id][0]
    n = l["width"] * l["height"]
    b = (ROOT / l["blockdata_filepath"]).read_bytes()
    return l, list(struct.unpack(f"<{n}H", b[:n * 2]))


def write_blocks(l, blocks):
    p = ROOT / l["blockdata_filepath"]
    p.write_bytes(struct.pack(f"<{len(blocks)}H", *blocks))


def register_layout(name, W, H, primary, secondary, blocks, border):
    """Create/replace data/layouts/<name>/ and the layouts.json entry. Returns layout id."""
    lid = "LAYOUT_" + re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "_", name).upper()
    d = ROOT / "data/layouts" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "map.bin").write_bytes(struct.pack(f"<{W * H}H", *blocks))
    (d / "border.bin").write_bytes(struct.pack("<4H", *border))
    with locked():
        return _register(name, W, H, primary, secondary, lid)


def _register(name, W, H, primary, secondary, lid):
    lp = ROOT / "data/layouts/layouts.json"
    lj = json.loads(lp.read_text())
    ent = {"id": lid, "name": f"{name}_Layout", "width": W, "height": H, "border_width": 2, "border_height": 2,
           "primary_tileset": primary, "secondary_tileset": secondary,
           "border_filepath": f"data/layouts/{name}/border.bin", "blockdata_filepath": f"data/layouts/{name}/map.bin"}
    ls = lj["layouts"]
    for i, x in enumerate(ls):
        if x and x["id"] == lid:
            ls[i] = ent
            break
    else:
        ls.append(ent)
    lp.write_text(json.dumps(lj, indent=2) + "\n")
    return lid


def snake(name):
    return re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "_", name).upper()


def map_const(name):
    return "MAP_" + snake(name)


def write_map_json(name, layout_id, music, mapsec, weather="WEATHER_NONE", map_type="MAP_TYPE_UNDERGROUND",
                   objects=(), warps=(), coords=(), bgs=(), connections=None, allow_cycling=True, battle_scene="MAP_BATTLE_SCENE_NORMAL"):
    d = ROOT / "data/maps" / name
    d.mkdir(parents=True, exist_ok=True)
    mj = {"id": map_const(name), "name": name, "layout": layout_id, "music": music, "region_map_section": mapsec,
          "requires_flash": False, "allow_cycling": allow_cycling, "allow_escaping": True, "allow_running": True,
          "map_type": map_type, "show_map_name": True, "weather": weather, "floor_number": 0,
          "battle_scene": battle_scene}
    if connections:
        mj["connections"] = connections
    mj.update({"object_events": list(objects), "bg_events": list(bgs), "coord_events": list(coords),
               "warp_events": list(warps)})
    (d / "map.json").write_text(json.dumps(mj, indent=2) + "\n")


def add_to_group(name, group=GROUP):
    with locked():
        _add_to_group(name, group)


def _add_to_group(name, group):
    p = ROOT / "data/maps/map_groups.json"
    g = json.loads(p.read_text())
    for k, v in g.items():
        if isinstance(v, list) and k.startswith("gMapGroup_") and name in v and k != group:
            raise SystemExit(f"{name} already in {k}")
    if name not in g[group]:
        g[group].append(name)
    if len(g[group]) > 127:
        raise SystemExit("group full")
    p.write_text(json.dumps(g, indent=2) + "\n")


def add_includes(names):
    with locked():
        _add_includes(names)


def _add_includes(names):
    p = ROOT / "data/event_scripts.s"
    s = p.read_text()
    for kind in ("scripts", "text"):
        anchor = None
        for m in re.finditer(r'\t\.include "data/maps/(\w+)/%s\.inc"\n' % kind, s):
            anchor = m
        add = ""
        for n in names:
            line = f'\t.include "data/maps/{n}/{kind}.inc"\n'
            if line not in s:
                add += line
        if add:
            s = s[:anchor.end()] + add + s[anchor.end():]
    p.write_text(s)


def pick_attrs(P, mid, want_elev, want_col=None):
    return P.block(mid, want_elev, want_col)


def raw(mid, col, el):
    return (mid & 0x3FF) | (col << 10) | (el << 12)


# --- reachability checker (engine rules + Surf + Ascender waterfall) -----------
def bfs_reach(lay, starts, can_surf=True, waterfall=True):
    """Returns the set of (x,y) reachable. Uses kit.reach for walking+surf, then extends
    through waterfalls (a surfer facing north into MB_WATERFALL climbs until the column ends)."""
    from collections import deque
    pair = lay.pair
    beh = lambda x, y: kit.behavior(pair, lay.mid(x, y)) or 0
    r = kit.reach(lay, starts, surf=can_surf)
    seen = {c for c in r}
    if not waterfall:
        return seen
    changed = True
    while changed:
        changed = False
        for (x, y) in list(seen):
            if beh(x, y) in kit.MB_SURFABLE or lay.elev(x, y) == 1:
                # a tile directly south of a waterfall column
                yy = y - 1
                if yy >= 0 and beh(x, yy) == 0x13 or (yy >= 0 and lay.mid(x, yy) == 0x137):
                    # climb: skip foam row (137) then waterfall tiles
                    k = yy
                    while k >= 0 and (beh(x, k) == 0x13 or lay.mid(x, k) == 0x137):
                        k -= 1
                    if k >= 0 and (x, k) not in seen:
                        r2 = kit.reach(lay, [(x, k)], surf=can_surf)
                        # surf rule start needs z==3 handled inside reach for water; approximate:
                        for c in r2:
                            if c not in seen:
                                seen.add(c)
                                changed = True
                        if (x, k) not in seen:
                            seen.add((x, k))
                            changed = True
    return seen


# --- editing an existing (baseline) layout ------------------------------------
def baseline_blocks(layout_id):
    """(layout json entry, blocks) as of the v3 baseline commit, so builds are idempotent."""
    lj = json.loads(kit.git_blobs(["data/layouts/layouts.json"], kit.BASE_COMMIT)["data/layouts/layouts.json"])
    l = [x for x in lj["layouts"] if x and x["id"] == layout_id][0]
    b = kit.git_blobs([l["blockdata_filepath"]], kit.BASE_COMMIT)[l["blockdata_filepath"]]
    n = l["width"] * l["height"]
    return l, list(struct.unpack(f"<{n}H", b[:n * 2]))


def edit_region(layout_id, region, stamp, extra_ids=(), pref_current=True, log=print, border=None, force=None):
    """Re-tile `region` (x0,y0,x1,y1 inclusive) of a baseline layout with the exact-seam solver.
    stamp: {(x,y): raw block} cells forced to an exact block. Cells outside the region keep
    their baseline ids. Inside, a cell may take any id present in the region +-2 of the baseline
    (or stamp / extra_ids). Returns (layout entry, new blocks)."""
    l, blocks = baseline_blocks(layout_id)
    W, H = l["width"], l["height"]
    pair = (l["primary_tileset"], l["secondary_tileset"])
    P = T.Pair(pair)
    x0, y0, x1, y1 = region
    ids_near = set()
    for y in range(max(0, y0 - 2), min(H, y1 + 3)):
        for x in range(max(0, x0 - 2), min(W, x1 + 3)):
            ids_near.add(blocks[y * W + x] & 0x3FF)
    ids_near |= {b & 0x3FF for b in stamp.values()} | set(extra_ids)
    dom = {}
    for y in range(H):
        for x in range(W):
            cur = blocks[y * W + x] & 0x3FF
            if x0 <= x <= x1 and y0 <= y <= y1:
                dom[(x, y)] = sorted(ids_near)
            else:
                dom[(x, y)] = [cur]
    for (x, y), r in stamp.items():
        dom[(x, y)] = [r & 0x3FF]
    for c, ids_ in (force or {}).items():
        dom[c] = list(ids_)
    cur_id = {(x, y): blocks[y * W + x] & 0x3FF for y in range(H) for x in range(W)}
    pref = (lambda c, v: 1 if v == cur_id[c] else 0) if pref_current else None
    bord = border or (read_border(l))
    ids = T.solve(P, W, H, dom, border=bord, pref=pref, log=log)
    out = list(blocks)
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            i = y * W + x
            if (x, y) in stamp:
                out[i] = stamp[(x, y)]
            elif ids[(x, y)] != (blocks[i] & 0x3FF):
                mid = ids[(x, y)]
                col, el = _guess_attr(P, mid, blocks, W, x, y)
                out[i] = raw(mid, col, el)
    return l, out


def read_border(l):
    b = (ROOT / l["border_filepath"]).read_bytes()
    return struct.unpack("<%dH" % (len(b) // 2), b)


def _guess_attr(P, mid, blocks, W, x, y):
    """collision/elevation for a newly placed id: the most common vanilla pairing, preferring
    the elevation of the nearest same-id cell elsewhere in the map when it exists."""
    best = None
    for b in blocks:
        if b & 0x3FF == mid:
            best = ((b >> 10) & 3, b >> 12)
            break
    if best:
        return best
    return P.block(mid)[1:]


def baseline_json(path):
    """A data file as of the v3 baseline commit (for idempotent edits of existing maps)."""
    return json.loads(kit.git_blobs([path], kit.BASE_COMMIT)[path])
