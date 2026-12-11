#!/usr/bin/env python3
"""region_reach.py - whole-region reachability for the Johto maps (v3). Python 3.9.

    python3 tools_hns/reach/region_reach.py [--json OUT] [--md OUT] [--npcs block|pass] [-v]

The player arrives at S.S. Aqua / Olivine (OlivineCity_PortOutside 15,7) holding every key item
(Raft=Surf, Ascender=Waterfall, Whirl Paddle=whirlpools, Pickaxe=Rock Smash, Push Brace=Strength,
Machete=Cut).  One BFS runs over ALL Johto maps (the three gMapGroup_JohtoHnS* groups) and follows

  * walking: collision, elevation, one-way / ledge tiles, directional-impassable tiles, Surf
    (from an elevation-3 tile onto water, leave onto elevation 3), Ascender (north into a waterfall),
    ice sliding (MB_ICE keeps moving until blocked or off the ice)
  * map connections (edge crossing into the neighbour at the connection offset)
  * warps (stepping onto a warp tile from an adjacent walkable tile fires it; arrival tile = the
    destination warp's tile; a warp tile is never walked THROUGH)
  * VIRTUAL warps from tools_hns/reach/virtual_warps.json: warp-driving scripts that are plain map data
    cannot express (Dept Store elevator, Tin Tower stair scripts, ...), each documented there
  * obstacles: ROCK_SMASH_ROCK (Pickaxe), WHIRLPOOL + INVISIBLE blockers (Whirl Paddle), CUT_TREE
    (Machete) and item balls do not block; PUSHABLE_BOULDER is passable by default (optimistic) and
    is checked separately by boulders.py; every other object event blocks its tile (--npcs block,
    default) or not (--npcs pass).  A map reached only with --npcs pass is reported as "needs an NPC to move".

Reports unreachable maps, warps, objects (trainer / item ball / NPC / legendary), hidden items, signs.
"""
import argparse, json, sys
from collections import deque, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "lint" / "crown_v2"))
import kit  # noqa: E402

FR = kit.FR
GROUPS = ("gMapGroup_JohtoHnS", "gMapGroup_JohtoHnSInterior", "gMapGroup_JohtoHnSInterior2", "gMapGroup_JohtoSafari")
START = ("OlivineCity_PortOutside", 15, 7)
# --region hoenn (v3-hoenn-side): the Hoenn groups, starting outside the Littleroot player's house.
HOENN_GROUPS = ("gMapGroup_Hoenn", "gMapGroup_HoennInterior1", "gMapGroup_HoennInterior2", "gMapGroup_HoennInterior3")
HOENN_START = ("SlateportCity_Harbor", 10, 13)   # the S.S. Tidal arrival (src/seagallop.c)

DIRS = (((1, 0), "E"), ((-1, 0), "W"), ((0, -1), "N"), ((0, 1), "S"))
PASSABLE_GFX = {"OBJ_EVENT_GFX_ITEM_BALL", "OBJ_EVENT_GFX_ROCK_SMASH_ROCK", "OBJ_EVENT_GFX_CUT_TREE", "OBJ_EVENT_GFX_WHIRLPOOL",
                "OBJ_EVENT_GFX_INVISIBLE", "OBJ_EVENT_GFX_PUSHABLE_BOULDER", "OBJ_EVENT_GFX_FOSSIL", "OBJ_EVENT_GFX_OLD_AMBER"}
# scripted blockers drawn as a Pokemon placeholder (Eevee redrawn by sMapAces): the quest removes them, so the BFS walks through
PASSABLE_SCRIPTS = {"Route36_EventScript_OddTree"}
LEGEND_GFX = {"OBJ_EVENT_GFX_HO_OH", "OBJ_EVENT_GFX_LUGIA", "OBJ_EVENT_GFX_CELEBI", "OBJ_EVENT_GFX_SUICUNE", "OBJ_EVENT_GFX_ENTEI", "OBJ_EVENT_GFX_RAIKOU",
              # v3 Hoenn legendaries (their Hoenn homes): reported as legendaries, not NPCs
              "OBJ_EVENT_GFX_KYOGRE", "OBJ_EVENT_GFX_GROUDON", "OBJ_EVENT_GFX_RAYQUAZA", "OBJ_EVENT_GFX_REGIROCK", "OBJ_EVENT_GFX_REGICE",
              "OBJ_EVENT_GFX_REGISTEEL", "OBJ_EVENT_GFX_LATIAS", "OBJ_EVENT_GFX_LATIOS"}
ICE = {0x23}


STRICT_WARPS = False  # --strict-warps: only warp tiles IsWarpMetatileBehavior() / TryArrowWarp() accept can fire (FR engine; Emerald fired on any tile)
WARP_BEH = {0x60, 0x61, 0x62, 0x63, 0x64, 0x65, 0x66, 0x67, 0x68, 0x69, 0x6A, 0x6B, 0x6C, 0x6D, 0x6E, 0x6F, 0x71}
SURF_FLAT = False   # Hoenn: IsElevationMismatchAt() is false against map elevation 0/15, so a surfer walks onto flat bridge/shore tiles and stays surfing


# MB_SLIDE_* (Sootopolis gym's closed ice stairs, the B1F currents): the player is forced along the slide, so a slide tile can only be crossed in its own
# direction.  Hoenn only (v3-hoenn-puzzles); a puzzle patch (set) replaces the closed tile with open stairs.
SLIDE = {0x44: (1, 0), 0x45: (-1, 0), 0x46: (0, -1), 0x47: (0, 1)}
SLIDE_BLOCK = False


def set_region(region):
    global GROUPS, START, SURF_FLAT, STRICT_WARPS, SLIDE_BLOCK
    if region == "hoenn":
        GROUPS, START, SURF_FLAT = HOENN_GROUPS, HOENN_START, True
        STRICT_WARPS = True
        SLIDE_BLOCK = True


def johto_maps():
    g = json.loads((FR / "data/maps/map_groups.json").read_text())
    out = []
    for k in GROUPS:
        out += g[k]
    return out


class M:
    def __init__(self, i, name):
        self.i, self.name = i, name
        self.mj = kit.map_json(name)
        self.lay = kit.current_layout(self.mj["layout"])
        L = self.lay
        self.W, self.H = L.W, L.H
        pair = L.pair
        cache = {}
        def b(mid):
            if mid not in cache:
                cache[mid] = kit.behavior(pair, mid) or 0
            return cache[mid]
        self.beh = [[b(L.mid(x, y)) for x in range(self.W)] for y in range(self.H)]
        self.col = [[L.col(x, y) for x in range(self.W)] for y in range(self.H)]
        self.elev = [[L.elev(x, y) for x in range(self.W)] for y in range(self.H)]
        self.mid = [[L.mid(x, y) for x in range(self.W)] for y in range(self.H)]
        self.warps = self.mj.get("warp_events") or []
        self.objs = self.mj.get("object_events") or []
        self.bgs = self.mj.get("bg_events") or []
        self.coords = self.mj.get("coord_events") or []
        self.conns = self.mj.get("connections") or []
        self.warp_at = {}
        for wi, w in enumerate(self.warps):
            self.warp_at.setdefault((w["x"], w["y"]), wi)
        self.solid = set()       # object tiles that block
        self.pass_objs = set()


PUZZLES = HERE / "puzzle_patches.json"


def apply_puzzles(w, scenario=None):
    """puzzle_patches.json: the OPEN state of every gym puzzle, the way virtual_warps.json models warp scripts.
      block: [x, y]          tile that is a fall / pit (stepping on it sends the player back, so it is never walked through)
      set:   [x, y, mid, imp] a setmetatile done by a script once the puzzle is solved (bridges)"""
    if not PUZZLES.exists():
        return
    data = json.loads(PUZZLES.read_text())
    items = list(data.get("maps", {}).items())
    if scenario:
        items += [(scenario[0], data["scenarios"][scenario[0]][scenario[1]])]
    for name, p in items:
        m = w.by_name.get(name)
        if m is None:
            continue
        for x, y in p.get("block", []):
            m.col[y][x] = 1
        for x, y, mid, imp in p.get("set", []):
            m.mid[y][x] = mid
            m.col[y][x] = 1 if imp else 0
            m.beh[y][x] = kit.behavior(m.lay.pair, mid) or 0


class World:
    def __init__(self, npcs="block", virtual=None, boulders_pass=True, puzzles=True, scenario=None):
        names = johto_maps()
        self.maps = [M(i, n) for i, n in enumerate(names)]
        self.by_name = {m.name: m for m in self.maps}
        self.by_id = {m.mj["id"]: m for m in self.maps}
        if puzzles:
            apply_puzzles(self, scenario)
        self.npcs = npcs
        self.boulders_pass = boulders_pass
        self.virtual = virtual or []
        for m in self.maps:
            for o in m.objs:
                p = (o["x"], o["y"])
                g = o["graphics_id"]
                if (g in PASSABLE_GFX or o.get("script") in PASSABLE_SCRIPTS) and (g != "OBJ_EVENT_GFX_PUSHABLE_BOULDER" or self.boulders_pass):
                    m.pass_objs.add(p)
                elif self.npcs == "block":
                    m.solid.add(p)
        # connections resolved
        self.conn = {}
        for m in self.maps:
            lst = []
            for c in m.conns:
                t = self.by_id.get(c["map"])
                if t:
                    lst.append((c["direction"], int(c["offset"]), t))
            self.conn[m.i] = lst

    def resolve(self, m, x, y):
        """tile (x, y) in map m's grid (possibly outside) -> (map, x, y) or None."""
        if 0 <= x < m.W and 0 <= y < m.H:
            return m, x, y
        for d, off, t in self.conn[m.i]:
            if d == "left" and x < 0 and 0 <= y - off < t.H:
                return t, x + t.W, y - off
            if d == "right" and x >= m.W and 0 <= y - off < t.H:
                return t, x - m.W, y - off
            if d == "up" and y < 0 and 0 <= x - off < t.W:
                return t, x - off, y + t.H
            if d == "down" and y >= m.H and 0 <= x - off < t.W:
                return t, x - off, y - m.H
        return None

    def try_move(self, m, x, y, z, surf, dxy, dn):
        """one input press from standing state -> list of resulting standing states (M, x, y, z, surf) or []"""
        dx, dy = dxy
        hb = m.beh[y][x]
        if dn in kit._BLK.get(hb, ""):
            return []
        if SLIDE_BLOCK and not surf and SLIDE.get(hb, dxy) != dxy:
            return []
        r = self.resolve(m, x + dx, y + dy)
        if not r:
            return []
        m2, nx, ny = r
        tb = m2.beh[ny][nx]
        if kit.OPP[dn] in kit._BLK.get(tb, ""):
            return []
        if SLIDE_BLOCK and not surf and SLIDE.get(tb, dxy) != dxy:
            return []
        # Ascender: surfing north into a waterfall column
        if surf and dxy == (0, -1):
            k = ny
            while k >= 0 and (m2.beh[k][nx] == 0x13 or m2.mid[k][nx] == 0x137):
                k -= 1
            if k != ny and k >= 0 and m2.beh[k][nx] in kit.MB_SURFABLE and m2.beh[k][nx] != 0x13:
                return [(m2, nx, k, z, True)]
        if not surf and kit.MB_JUMP.get(tb) == dxy:
            r2 = self.resolve(m2, nx + dx, ny + dy)
            if r2:
                m3, lx, ly = r2
                if not m3.col[ly][lx] and (lx, ly) not in m3.solid:
                    te = m3.elev[ly][lx]
                    return [(m3, lx, ly, z if te == 15 else te, False)]
            return []
        if m2.col[ny][nx] or (nx, ny) in m2.solid:
            return []
        te = m2.elev[ny][nx]
        wet = (tb in kit.MB_SURFABLE and tb != 0x13) or m2.mid[ny][nx] == 0x137
        if surf:
            if wet:
                st = (m2, nx, ny, z, True)
            elif te == 3:
                st = (m2, nx, ny, 3, False)
            elif te == 1 or (te in (0, 15) and ((nx, ny) in m2.warp_at or SURF_FLAT)):
                st = (m2, nx, ny, z, True)     # water-level (elev 1) land/warp tiles: no elevation mismatch, so no CanStopSurfing; still surfing
            else:
                return []
        elif wet:
            if z != 3:
                return []
            st = (m2, nx, ny, te, True)
        else:
            if z != 0 and te not in (0, 15) and te != z:
                return []
            nz = z if (te == 15 or m.elev[y][x] == 15) else te
            st = (m2, nx, ny, nz, False)
        # ice: keep sliding in the same direction while standing on ice
        sm, sx, sy, sz, ss = st
        guard = 0
        while not ss and sm.beh[sy][sx] in ICE and guard < 200 and (sx, sy) not in sm.warp_at:
            guard += 1
            nxt = self.try_step_plain(sm, sx, sy, sz, dxy, dn)
            if not nxt:
                break
            sm, sx, sy, sz = nxt
        return [(sm, sx, sy, sz, ss)]

    def try_step_plain(self, m, x, y, z, dxy, dn):
        """walking step used while sliding (no surf / jump)"""
        dx, dy = dxy
        if dn in kit._BLK.get(m.beh[y][x], ""):
            return None
        r = self.resolve(m, x + dx, y + dy)
        if not r:
            return None
        m2, nx, ny = r
        tb = m2.beh[ny][nx]
        if kit.OPP[dn] in kit._BLK.get(tb, "") or kit.MB_JUMP.get(tb) or m2.col[ny][nx] or (nx, ny) in m2.solid:
            return None
        if (tb in kit.MB_SURFABLE and tb != 0x13) or m2.mid[ny][nx] == 0x137:
            return None
        te = m2.elev[ny][nx]
        if z != 0 and te not in (0, 15) and te != z:
            return None
        return (m2, nx, ny, z if (te == 15 or m.elev[y][x] == 15) else te)

    def run(self, starts):
        """BFS.  starts: [(map, x, y)].  Returns Result."""
        seen = set()          # (mi, x, y, z, surf) standing states (excluding warp tiles stepped onto)
        arr_seen = set()
        warp_hit = set()      # (mi, warp index) fired
        arrivals = set()      # (mi, warp index) arrival tile used
        via = {}              # dest map index -> (source map name, warp index) of the first warp that reached it
        tiles = defaultdict(set)   # mi -> {(x, y)} stood on
        warp_tiles = defaultdict(set)   # mi -> warp tiles stepped on
        q = deque()
        par = {}              # state -> (previous state, how)  (path reconstruction)
        cur = [None]
        virt_by_src = defaultdict(list)
        vfired = set()
        for v in self.virtual:
            virt_by_src[(v["src_map"], v["src_x"], v["src_y"])].append(v)

        def arrive(dm, wid_x, wid_y, surf=False, tag=None):
            m = dm
            wet = (m.beh[wid_y][wid_x] in kit.MB_SURFABLE and m.beh[wid_y][wid_x] != 0x13) or m.mid[wid_y][wid_x] == 0x137
            surf = bool(surf and (wet or m.elev[wid_y][wid_x] == 1))   # a surfer keeps surfing across a warp that lands on water (or a water-level channel tile)
            z = 3 if surf else m.elev[wid_y][wid_x]
            st = (m.i, wid_x, wid_y, z, surf)
            if st not in arr_seen:
                arr_seen.add(st)
                par.setdefault(st, (cur[0], tag))
                q.append((m, wid_x, wid_y, z, surf))
                tiles[m.i].add((wid_x, wid_y))

        def fire(m2, nx, ny, surf=False):
            warp_tiles[m2.i].add((nx, ny))
            wi = m2.warp_at[(nx, ny)]
            if (m2.i, wi) not in warp_hit:
                warp_hit.add((m2.i, wi))
                w = m2.warps[wi]
                dmap = self.by_id.get(w["dest_map"])
                if dmap is not None:
                    try:
                        did = int(str(w["dest_warp_id"]), 0)
                    except ValueError:
                        did = -1
                    if 0 <= did < len(dmap.warps):
                        dw = dmap.warps[did]
                        arrivals.add((dmap.i, did))
                        via.setdefault(dmap.i, (m2.name, wi))
                        arrive(dmap, dw["x"], dw["y"], surf, "warp %s#%d" % (m2.name, wi))
            for v in virt_by_src.get((m2.name, nx, ny), []):
                vfired.add(v["name"])
                arrive(self.by_name[v["dst_map"]], v["dst_x"], v["dst_y"], False, "virtual " + v.get("name", ""))

        for (mn, x, y) in starts:
            arrive(self.by_name[mn], x, y)
        while q:
            m, x, y, z, surf = q.popleft()
            cur[0] = (m.i, x, y, z, surf)
            # door warps (MB_WARP_DOOR): face north into the door tile, collision is irrelevant
            if (x, y - 1) in m.warp_at and 0 <= y - 1 and m.beh[y - 1][x] == 0x69 and not surf:
                fire(m, x, y - 1, surf)
            for dxy, dn in DIRS:
                for st in self.try_move(m, x, y, z, surf, dxy, dn):
                    m2, nx, ny, nz, ns = st
                    key = (m2.i, nx, ny, nz, ns)
                    if (nx, ny) in m2.warp_at and (not STRICT_WARPS or m2.beh[ny][nx] in WARP_BEH):
                        fire(m2, nx, ny, ns)
                        continue
                    consume = False
                    for v in virt_by_src.get((m2.name, nx, ny), []):
                        vfired.add(v["name"])
                        dm = self.by_name[v["dst_map"]]
                        arrive(dm, v["dst_x"], v["dst_y"], False, "virtual " + v.get("name", ""))
                        consume = consume or v.get("consume", False)
                    if consume:          # a trigger tile that always moves the player on: it is never a standing state
                        tiles[m2.i].add((nx, ny))
                        continue
                    if key in seen:
                        continue
                    seen.add(key)
                    par.setdefault(key, (cur[0], None))
                    tiles[m2.i].add((nx, ny))
                    q.append((m2, nx, ny, nz, ns))
        res = Result(self, tiles, warp_tiles, warp_hit, arrivals)
        res.via = via
        res.seen = seen
        res.par = par
        res.covered = {tuple(v["covers"]) for v in self.virtual if v["name"] in vfired and "covers" in v}
        return res


class Result:
    def __init__(self, w, tiles, warp_tiles, warp_hit, arrivals):
        self.w, self.tiles, self.warp_tiles, self.warp_hit, self.arrivals = w, tiles, warp_tiles, warp_hit, arrivals

    def map_reached(self, m):
        return bool(self.tiles.get(m.i))

    def near(self, m, x, y):
        """a standing tile at or 4-adjacent (or across a counter) to (x, y) was reached"""
        T = self.tiles.get(m.i, ())
        if (x, y) in T:
            return True
        for (dx, dy), _ in DIRS:
            p = (x + dx, y + dy)
            if p in T:
                return True
            if 0 <= p[0] < m.W and 0 <= p[1] < m.H and m.beh[p[1]][p[0]] == 0x80:
                if (x + 2 * dx, y + 2 * dy) in T:
                    return True
        return False

    def path(self, mapname, x, y):
        """list of transitions (arrival tags + map crossings) leading to a standing state on (x, y)"""
        w = self.w
        m = w.by_name[mapname]
        key = None
        for k in self.par:
            if k[0] == m.i and k[1] == x and k[2] == y:
                key = k
                break
        out = []
        guard = set()
        while key is not None and key not in guard:
            guard.add(key)
            p, tag = self.par[key]
            if tag:
                out.append("%s -> %s(%d,%d)" % (tag, w.maps[key[0]].name, key[1], key[2]))
            elif p is not None and p[0] != key[0]:
                out.append("conn %s -> %s(%d,%d)" % (w.maps[p[0]].name, w.maps[key[0]].name, key[1], key[2]))
            key = p
        return out[::-1]

    def warp_ok(self, m, wi):
        """strict: the warp tile was stepped onto (or entered through its door) from a reached tile"""
        return (m.i, wi) in self.warp_hit or (m.name, wi) in self.covered


def scenarios():
    if not PUZZLES.exists():
        return []
    return [(m, n) for m, d in json.loads(PUZZLES.read_text()).get("scenarios", {}).items() for n in d]


class Union(Result):
    """reach of the base world plus every puzzle scenario (switch-toggled states): a tile / warp counts as reached in any of them."""
    def __init__(self, base, others):
        from collections import defaultdict as dd
        tiles = dd(set)
        for r in [base] + others:
            for k, v in r.tiles.items():
                tiles[k] |= v
        Result.__init__(self, base.w, tiles, base.warp_tiles, set().union(*[r.warp_hit for r in [base] + others]), base.arrivals)
        self.covered = set().union(*[r.covered for r in [base] + others])
        self.via, self.par, self.seen = base.via, base.par, base.seen


def classify(o):
    g = o["graphics_id"]
    if g in LEGEND_GFX:
        return "legendary"
    if g == "OBJ_EVENT_GFX_ITEM_BALL":
        return "item ball"
    if g == "OBJ_EVENT_GFX_ROCK_SMASH_ROCK":
        return "rock"
    if g == "OBJ_EVENT_GFX_PUSHABLE_BOULDER":
        return "boulder"
    if o.get("trainer_type", "TRAINER_TYPE_NONE") != "TRAINER_TYPE_NONE":
        return "trainer"
    return "NPC"


def report(w, res):
    out = {"maps_total": len(w.maps), "maps_unreached": [], "warps": [], "objects": [], "hidden": [], "signs": []}
    for m in w.maps:
        if not res.map_reached(m):
            out["maps_unreached"].append(m.name)
            continue
    for m in w.maps:
        for wi, wp in enumerate(m.warps):
            if not res.warp_ok(m, wi):
                x, y = wp["x"], wp["y"]
                why = ""
                if 0 <= x < m.W and 0 <= y < m.H:
                    if any((o["x"], o["y"]) == (x, y) for o in m.objs):
                        why = "object on the warp tile"
                    elif m.col[y][x] and m.beh[y][x] != 0x69 and not any(v["src_map"] == m.name and (v["src_x"], v["src_y"]) in ((x, y), (x, y + 1)) for v in w.virtual):
                        why = "warp tile is a wall"
                    elif STRICT_WARPS and m.beh[y][x] not in WARP_BEH and not m.col[y][x] and res.near(m, x, y):
                        why = "plain tile: arrival only (FR fires warps on door/arrow/ladder/pad behaviours only)"
                out["warps"].append({"map": m.name, "warp": wi, "x": x, "y": y, "dest": wp["dest_map"], "map_reached": res.map_reached(m), "why": why})
        for oi, o in enumerate(m.objs):
            if not res.near(m, o["x"], o["y"]):
                out["objects"].append({"map": m.name, "idx": oi, "kind": classify(o), "gfx": o["graphics_id"], "x": o["x"], "y": o["y"], "script": o["script"], "map_reached": res.map_reached(m)})
        for bi, b in enumerate(m.bgs):
            if b["type"] == "hidden_item":
                if not res.near(m, b["x"], b["y"]):
                    out["hidden"].append({"map": m.name, "x": b["x"], "y": b["y"], "item": b.get("item"), "map_reached": res.map_reached(m)})
            elif b["type"] == "sign":
                if not res.near(m, b["x"], b["y"]):
                    out["signs"].append({"map": m.name, "x": b["x"], "y": b["y"], "script": b.get("script"), "map_reached": res.map_reached(m)})
    return out


def pockets(w, res, min_size=1):
    """Connected components (4-neighbour) of floor tiles (collision 0, not water) the BFS never stood on."""
    out = []
    for m in w.maps:
        if not res.map_reached(m):
            continue
        T = res.tiles.get(m.i, set())
        def floor(x, y):
            return (0 <= x < m.W and 0 <= y < m.H and not m.col[y][x] and m.beh[y][x] not in kit.MB_SURFABLE
                    and m.beh[y][x] != 0x13 and m.beh[y][x] < 0x80 and m.beh[y][x] != 0x32 and (x, y) not in T)
        seen = set()
        for y in range(m.H):
            for x in range(m.W):
                if (x, y) in seen or not floor(x, y):
                    continue
                comp, dq = [], deque([(x, y)])
                seen.add((x, y))
                while dq:
                    cx, cy = dq.popleft()
                    comp.append((cx, cy))
                    for (dx, dy), _ in DIRS:
                        n = (cx + dx, cy + dy)
                        if n not in seen and floor(*n):
                            seen.add(n)
                            dq.append(n)
                ev = [("warp", i) for i, wp in enumerate(m.warps) if (wp["x"], wp["y"]) in set(comp)]
                ev += [("obj", o["script"]) for o in m.objs if (o["x"], o["y"]) in set(comp)]
                if len(comp) >= min_size:
                    out.append({"map": m.name, "size": len(comp), "bbox": [min(c[0] for c in comp), min(c[1] for c in comp), max(c[0] for c in comp), max(c[1] for c in comp)], "events": ev})
    return out


def elevator_virtual():
    """Goldenrod Dept Store elevator (v3 jcore): the coord trigger below each floor's elevator door runs
    GoldenrodDeptElevator_EventScript_Ride, a menu that warps to B1F..6F (data/scripts/johto_dept_elevator.inc)."""
    floors = {"GoldenrodCity_DepartmentStoreBasement": (10, 8)}   # arrival (10,5) / (9,3) + StepOut walks 3 tiles down
    for f in range(1, 7):
        floors["GoldenrodCity_DepartmentStore_%dF" % f] = (9, 6)
    out = []
    for src in floors:
        mj = kit.map_json(src)
        trig = [c for c in mj.get("coord_events", []) if c["script"].endswith("_EventScript_Elevator")]
        for c in trig:
            for dst, (dx, dy) in floors.items():
                if dst != src:
                    e = {"name": "elevator %s->%s" % (src[-3:], dst[-3:]), "src_map": src, "src_x": c["x"], "src_y": c["y"], "dst_map": dst, "dst_x": dx, "dst_y": dy}
                    cov = [i for i, w in enumerate(mj.get("warp_events", [])) if (w["x"], w["y"]) == (9, 3)]
                    if cov:
                        e["covers"] = [src, cov[0]]     # the Ride script walks the player to the (9,3) cab tile
                    out.append(e)
    return out


def load_virtual(hoenn=False):
    p = HERE / "virtual_warps.json"
    v = json.loads(p.read_text())["warps"] if p.exists() else []
    if hoenn:
        return [e for e in v if e.get("region") == "hoenn"]
    return [e for e in v if e.get("region") != "hoenn"] + elevator_virtual()


def fly_check(w, res):
    """Hoenn Fly landing tiles (src/region_map.c sHoennFlyDestinations): each must be a standing tile the BFS reaches, else Fly would drop the
    player into a pocket.  Fly itself adds no reach to a closure BFS (the player is wherever the BFS has already been)."""
    import re
    src = (FR / "src/region_map.c").read_text()
    out = []
    for mm in re.finditer(r"HOENN_FLY\((MAP_\w+),\s*(\d+),\s*(\d+)\)", src):
        m = w.by_id.get(mm.group(1))
        if m is None:
            continue
        x, y = int(mm.group(2)), int(mm.group(3))
        out.append((m.name, x, y, (x, y) in res.tiles.get(m.i, ())))
    return out


def summarize(out, label=""):
    ow = [o for o in out["objects"]]
    byk = defaultdict(int)
    for o in ow:
        byk[o["kind"]] += 1
    tot_warps = len(out["warps"])
    s = ("%s maps unreached %d/%d | warps unreached %d | objects unreached %d %s | hidden items unreached %d | signs unreached %d"
         % (label, len(out["maps_unreached"]), out["maps_total"], tot_warps, len(ow), dict(byk), len(out["hidden"]), len(out["signs"])))
    return s


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--json")
    ap.add_argument("--md")
    ap.add_argument("--npcs", default="block", choices=["block", "pass"])
    ap.add_argument("--no-virtual", action="store_true")
    ap.add_argument("--strict-warps", action="store_true")
    ap.add_argument("--region", default="johto", choices=["johto", "hoenn"])
    ap.add_argument("--start", help="MapName,x,y override of the start tile")
    ap.add_argument("-v", action="store_true")
    a = ap.parse_args(argv)
    set_region(a.region)
    global START, STRICT_WARPS
    STRICT_WARPS = STRICT_WARPS or a.strict_warps
    if a.start:
        n, x, y = a.start.split(",")
        START = (n, int(x), int(y))
    virt = [] if a.no_virtual else load_virtual(a.region == "hoenn")
    w = World(npcs=a.npcs, virtual=virt)
    res = w.run([START])
    others = [World(npcs=a.npcs, virtual=virt, scenario=sc).run([START]) for sc in scenarios()] if a.region == "hoenn" else []
    if others:
        res = Union(res, others)
    out = report(w, res)
    out["npcs"] = a.npcs
    out["pockets"] = pockets(w, res)
    print(summarize(out, "[npcs=%s]" % a.npcs))
    if a.region == "hoenn":
        fc = fly_check(w, res)
        print("fly landing tiles reached: %d/%d %s" % (sum(1 for f in fc if f[3]), len(fc), [f[:3] for f in fc if not f[3]]))
    if a.v:
        print("UNREACHED MAPS:", ", ".join(out["maps_unreached"]))
        for k in ("warps", "objects", "hidden", "signs"):
            for e in out[k]:
                print(k, e)
    if a.json:
        Path(a.json).write_text(json.dumps(out, indent=1))
    return out


if __name__ == "__main__":
    main()
