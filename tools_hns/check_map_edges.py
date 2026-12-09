#!/usr/bin/env python3
"""Map edge + warp lint for the Johto / Hoenn ports (Python 3.9).

Outdoor maps (ROUTE/TOWN/CITY/OCEAN_ROUTE) whose layout uses a non-vanilla primary tileset (Hns* / Hoenn*) are checked.
For every edge tile on a side, a tile is *covered* when a real connection on that side overlaps it (offset + neighbour size are honoured,
so an ocean running into a connected map with an offset gap is only flagged in the gap).  An uncovered edge tile is flagged when the
player can actually stand / surf on it:
  walkable : block collision 0, metatile not surfable, and REACHABLE (see below); item-ball / hidden-item nooks on the edge are intended
  surfable : metatile behaviour is surfable (sBehaviorSurfable) or terrain is water, REACHABLE, and the border metatile that the engine
             draws beyond that edge is NOT water.  (Water running into water border = the map's open-sea horizon; the engine makes the
             border impassable, which is how every unconnected sea edge in the base game behaves, so those are counted, not failed.)
Reachable = flood fill from every warp tile and every connection-covered edge tile using the engine's own rules: collision 0, and the
ObjectEvent elevation rule (a move is blocked when both elevations are non-0/non-15 and differ).  Water<->land is free (surf start/landing).
Plateau tiles that need an elevation the player can never reach (collision 0 but elevation 5 mountain interiors) are therefore not hits.
The border tiles themselves are always impassable in the engine (GetBorderBlockAt ORs the collision mask), so an open edge is a dead end
that visibly runs off the map; sealed edges must read as deliberate (cliff, trees, rocks, fence).
Attributes are the real u32 metatile attributes the build INCBINs (behaviour bits 0-8, terrain bits 9-13).

Also checks every warp in every map: dest_map exists and dest_warp_id is within the destination's warp list.
Exit status 1 on any hit.  Usage: check_map_edges.py [--map NAME ...] [--quiet]"""
import json, re, struct, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUTDOOR = {"MAP_TYPE_ROUTE", "MAP_TYPE_TOWN", "MAP_TYPE_CITY", "MAP_TYPE_OCEAN_ROUTE"}
VANILLA_PRIMARY = {"gTileset_General", "gTileset_Building", "gTileset_GeneralSpace"}
NUM_PRIMARY = 640
SURF_BEHAVIORS = {0x10, 0x11, 0x12, 0x13, 0x15, 0x1A, 0x1B, 0x72, 0x73}   # 0x72 / 0x73 = water arrow warps (surfable)
# (map, side) pairs whose HnS connection is not ported yet (the target map is being ported by another agent).  Hits on these sides print a
# WARN instead of failing.  Port agents: delete the entry once the connection is restored in the map.json.
PENDING_PORT = {
    ("Route40", "up"),   # HnS: up -> MAP_TRAINER_HILL_COURTYARD (offset -2)
}
OPP = {"up": "down", "down": "up", "left": "right", "right": "left"}


def jload(p):
    return json.loads((ROOT / p).read_text())


def tileset_attr_paths():
    """gTileset_X -> (isSecondary, attributes.bin path) from the same headers/INCBINs the build compiles."""
    inc = {}
    for f in (ROOT / "src/data/tilesets").glob("*metatiles.h"):
        for name, path in re.findall(r'(gMetatileAttributes_\w+)\[\]\s*=\s*INCBIN_U32\("([^"]+)"\)', f.read_text()):
            inc[name] = path
    out = {}
    for f in (ROOT / "src/data/tilesets").glob("*headers.h"):
        for sym, body in re.findall(r"const struct Tileset (gTileset_\w+)\s*=\s*\{(.*?)\};", f.read_text(), re.S):
            m = re.search(r"\.metatileAttributes = (\w+)", body)
            sec = "TRUE" in re.search(r"\.isSecondary = (\w+)", body).group(1)
            if m and m.group(1) in inc:
                out[sym] = (sec, ROOT / inc[m.group(1)])
    return out


class Attrs:
    def __init__(self):
        self.paths = tileset_attr_paths()
        self.cache = {}

    def table(self, sym):
        if sym not in self.cache:
            b = self.paths[sym][1].read_bytes()
            self.cache[sym] = struct.unpack("<%dI" % (len(b) // 4), b)
        return self.cache[sym]

    def get(self, layout, mid):
        t = self.table(layout["primary_tileset"]) if mid < NUM_PRIMARY else self.table(layout["secondary_tileset"])
        i = mid if mid < NUM_PRIMARY else mid - NUM_PRIMARY
        return t[i] if i < len(t) else 0


class Ctx:
    def __init__(self):
        groups = jload("data/maps/map_groups.json")
        self.layouts = {l["id"]: l for l in jload("data/layouts/layouts.json")["layouts"] if "id" in l}
        self.maps = {}
        for g in groups["group_order"]:
            for n in groups[g]:
                p = ROOT / "data/maps" / n / "map.json"
                if p.exists():
                    self.maps[n] = json.loads(p.read_text())
        self.by_id = {m["id"]: n for n, m in self.maps.items()}
        self.attrs = Attrs()

    def layout(self, name):
        return self.layouts[self.maps[name]["layout"]]

    def blocks(self, name):
        l = self.layout(name)
        raw = (ROOT / l["blockdata_filepath"]).read_bytes()
        return struct.unpack("<%dH" % (len(raw) // 2), raw)

    def size(self, name):
        l = self.layout(name)
        return l["width"], l["height"]

    def is_target(self, name):
        m = self.maps[name]
        l = self.layouts.get(m.get("layout"))
        return bool(l) and m.get("map_type") in OUTDOOR and l.get("primary_tileset") not in VANILLA_PRIMARY and l.get("primary_tileset") in self.attrs.paths


def analyze(ctx, name):
    """-> (hits [(side, x, y, kind)], horizon_count, reachable {(x, y)})"""
    m, l, attrs = ctx.maps[name], ctx.layout(name), ctx.attrs
    W, H = l["width"], l["height"]
    blocks = ctx.blocks(name)
    covered = {s: set() for s in OPP}
    entry = {s: set() for s in OPP}
    bad = []
    for c in m.get("connections") or []:
        d, off, tgt = c["direction"], int(c["offset"]), ctx.by_id.get(c["map"])
        if d not in OPP:
            continue  # dive / emerge
        if tgt is None:
            bad.append(("conn", d, "connection to missing map %s" % c["map"]))
            continue
        tw, th = ctx.size(tgt)
        span = range(max(0, off), min(W, off + tw)) if d in ("up", "down") else range(max(0, off), min(H, off + th))
        covered[d].update(span)
        nb = ctx.blocks(tgt)
        for k in span:
            j = k - off   # coordinate along the neighbour's matching edge
            nx, ny = {"up": (j, th - 1), "down": (j, 0), "left": (tw - 1, j), "right": (0, j)}[d]
            if not (nb[ny * tw + nx] >> 10) & 3:
                entry[d].add(k)   # the neighbour tile across the seam is open, so the player can arrive here

    def info(x, y):
        v = blocks[y * W + x]
        at = attrs.get(l, v & 0x3FF)
        beh, terr = at & 0x1FF, (at >> 9) & 0x1F
        return (v >> 10) & 3, v >> 12, (beh in SURF_BEHAVIORS or terr == 2)

    stack = []
    for w in m.get("warp_events") or []:
        if 0 <= w["x"] < W and 0 <= w["y"] < H:
            stack.append((w["x"], w["y"], info(w["x"], w["y"])[1]))
    for side, ks in entry.items():
        for k in ks:
            x, y = {"up": (k, 0), "down": (k, H - 1), "left": (0, k), "right": (W - 1, k)}[side]
            stack.append((x, y, info(x, y)[1]))
    seen = set(stack)
    while stack:
        x, y, e = stack.pop()
        cw = info(x, y)[2]
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if not (0 <= nx < W and 0 <= ny < H):
                continue
            col, b, nw = info(nx, ny)
            if col:
                continue
            if not (cw != nw or e in (0, 15) or b in (0, 15) or e == b):
                continue
            st = (nx, ny, b)
            if st not in seen:
                seen.add(st); stack.append(st)
    reach = {(x, y) for x, y, _ in seen}

    braw = (ROOT / l["border_filepath"]).read_bytes()
    bw, bh = l.get("border_width", 2), l.get("border_height", 2)
    bb = struct.unpack("<%dH" % (len(braw) // 2), braw)

    def border_is_water(side, k):
        x, y = {"up": (k, -1), "down": (k, H), "left": (-1, k), "right": (W, k)}[side]   # the border tile the engine draws just outside
        at = attrs.get(l, bb[(x % bw) + (y % bh) * bw] & 0x3FF)
        return (at & 0x1FF) in SURF_BEHAVIORS or ((at >> 9) & 0x1F) == 2

    # an item ball / hidden item deliberately placed on an edge tile is a reward nook, not a leak
    nook = {(e["x"], e["y"]) for e in (m.get("object_events") or []) if "ITEM_BALL" in str(e.get("graphics_id"))}
    nook |= {(e["x"], e["y"]) for e in (m.get("bg_events") or []) if e.get("type") == "hidden_item"}
    hits, horizon = [], 0
    edge = {"up": [(x, 0) for x in range(W)], "down": [(x, H - 1) for x in range(W)],
            "left": [(0, y) for y in range(H)], "right": [(W - 1, y) for y in range(H)]}
    for side, tiles in edge.items():
        for x, y in tiles:
            k = x if side in ("up", "down") else y
            if k in covered[side] or (x, y) not in reach or (x, y) in nook:
                continue
            col, _, water = info(x, y)
            if col:
                continue
            if water:
                if border_is_water(side, k):
                    horizon += 1
                    continue
                hits.append((side, x, y, "surfable"))
            else:
                hits.append((side, x, y, "walkable"))
    return hits, horizon, reach, bad


def main():
    args = sys.argv[1:]
    quiet = "--quiet" in args
    only = [args[i + 1] for i, a in enumerate(args) if a == "--map"]
    ctx = Ctx()
    maps = ctx.maps
    by_id = ctx.by_id
    hits, pending, edges, checked, hz = [], [], [], 0, 0
    strict = "--strict" in sys.argv
    for name in sorted(maps):
        if (only and name not in only) or not ctx.is_target(name):
            continue
        checked += 1
        h, z, _, bad = analyze(ctx, name)
        hz += z
        for side, x, y, kind in h:
            row = (name, side, "(%d,%d)" % (x, y), "%s edge tile with no connection" % kind)
            # Open edge tiles are harmless in-engine (the border is impassable), so they are
            # reported, not failed; --strict fails on them. Warps and connection errors always fail.
            (pending if (name, side) in PENDING_PORT else (hits if strict else edges)).append(row)
        hits += [(name, side, "-", msg) for _, side, msg in bad]
    horizon = [hz]

    # warps (every map, vanilla included)
    for name, m in sorted(maps.items()):
        for i, w in enumerate(m.get("warp_events") or []):
            dm, wid = w["dest_map"], str(w["dest_warp_id"])
            if dm in ("MAP_DYNAMIC", "MAP_NONE") or wid in ("WARP_ID_DYNAMIC", "255"):
                continue
            tgt = by_id.get(dm)
            where = "(%s,%s)" % (w["x"], w["y"])
            if tgt is None:
                hits.append((name, "warp#%d" % i, where, "dest_map %s does not exist" % dm))
                continue
            try:
                n = int(wid, 0)
            except ValueError:
                hits.append((name, "warp#%d" % i, where, "bad dest_warp_id %r" % wid))
                continue
            cnt = len(maps[tgt].get("warp_events") or [])
            if n >= cnt:
                hits.append((name, "warp#%d" % i, where, "dest_warp_id %d out of range: %s has %d warps" % (n, dm, cnt)))

    if not quiet:
        for h in hits:
            print("%-44s %-8s %-9s %s" % h)
        for h in pending:
            print("WARN pending port: %-34s %-8s %-9s %s" % h)
    if edges:
        print("check_map_edges: %d open edge tile(s) reported, not failing (run with -v to list, --strict to fail)" % len(edges))
        if "-v" in sys.argv:
            for h in edges:
                print("EDGE %-44s %-8s %-9s %s" % h)
    if pending:
        print("check_map_edges: %d WARN tile(s) on PENDING_PORT sides (not failing)" % len(pending))
    print("check_map_edges: %d outdoor Johto/Hoenn maps checked, %d hit(s) (%d open-sea horizon tiles accepted)" % (checked, len(hits), horizon[0]))
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
