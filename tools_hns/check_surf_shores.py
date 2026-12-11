#!/usr/bin/env python3
"""check_surf_shores.py - can the player start Surf from every shore? (Python 3.9, read-only; exit 1 on any REAL not in surf_shores_ignore.json)

Engine rule (src/field_control_avatar.c GetInteractedWaterScript + src/field_player_avatar.c IsPlayerFacingSurfableFishableWater):
  the player stands on a tile of elevation 3 (PlayerGetElevation()==3), faces the next tile and presses A; Surf is offered only when
    GetCollisionAtCoords(player, target) == COLLISION_ELEVATION_MISMATCH   (target not impassable: map collision bits 0, not directionally
        impassable, not outside the map; and IsElevationMismatchAt: target elevation is NOT 0 / 15 and != the player's 3)
    and the target metatile's TERRAIN attribute == water (attr bits 9-13 == 2; the behaviour byte is NOT consulted).
A shore pair (land tile L, direction d) is every walkable elevation-3 land tile orthogonally next to a "water" tile (surfable behaviour
OR terrain==water).  Per pair:
  REAL   the water tile fails the rule (terrain bit missing, collision bit set, elevation 3 / 0 / 15, directionally impassable) - the player
         bumps or walks onto it instead of surfing
  REAL   a water body (4-connected water tiles) that has land next to it but no pair that works, and no map-edge connection
  (skipped on purpose: collision+elevation-0 water = fenced-off decoration; behaviour 0x1B = Cycling Road bridge water)
  water bodies that touch one bridge deck (elevation 15, no collision) count as one body: a surfer swims under the deck (tested in mGBA)
  INFO   land next to water whose elevation is not 3 (bridges, ledges: engine says no - normal), land at elevation 0/15
Usage: check_surf_shores.py [--maps GLOB] [-v] [--region johto|hoenn|kanto|all]
Ignore file tools_hns/surf_shores_ignore.json {"ignore":[{"map","reason","x","y"(opt),"body"(opt)}]}; every entry needs a reason."""
import fnmatch, json, sys
from collections import deque
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "reach" / "lint" / "crown_v2"))
import kit  # noqa: E402

FR = kit.FR
IGNORE = HERE / "surf_shores_ignore.json"
DIRS = (((1, 0), "E"), ((-1, 0), "W"), ((0, -1), "N"), ((0, 1), "S"))
JOHTO = ("gMapGroup_JohtoHnS", "gMapGroup_JohtoHnSInterior", "gMapGroup_JohtoHnSInterior2", "gMapGroup_JohtoSafari", "gMapGroup_JohtoTrainerHill")
HOENN = ("gMapGroup_Hoenn", "gMapGroup_HoennInterior1", "gMapGroup_HoennInterior2", "gMapGroup_HoennInterior3")


class T:
    __slots__ = ("beh", "terr", "col", "elev", "mid")


def load(name):
    mj = kit.map_json(name)
    lay = kit.current_layout(mj["layout"])
    rows = []
    for y in range(lay.H):
        r = []
        for x in range(lay.W):
            t = T()
            mid = lay.mid(x, y)
            a = kit.attr(lay.pair, mid)
            a = 0 if a is None else a
            t.beh, t.terr = a & 0x1FF, (a >> 9) & 0x1F
            t.col, t.elev, t.mid = lay.col(x, y), lay.elev(x, y), mid
            r.append(t)
        rows.append(r)
    return mj, lay, rows


def is_water(t):
    """water as the map author means it (behaviour or terrain)"""
    if t.beh == 0x1B:           # MB_CYCLING_ROAD_WATER: the water under the Cycling Road bridge, terrain 0 by design in vanilla
        return False
    if t.col and t.elev in (0, 15):   # collision + elevation 0 is the vanilla idiom for fenced-off / decorative water (map rims, rocks)
        return False
    return (t.beh in kit.MB_SURFABLE and t.beh != 0x13) or t.terr == 2


def start_fault(t, dn):
    """None when facing tile t (entered going direction dn) offers Surf, else the reason"""
    why = []
    if t.terr != 2:
        why.append("terrain attr is %d, not water (behaviour 0x%02X)" % (t.terr, t.beh))
    if t.col:
        why.append("collision bit set (%d)" % t.col)
    if dn in kit._BLK.get(t.beh, ""):
        why.append("directionally impassable behaviour 0x%02X" % t.beh)
    if t.elev in (0, 15):
        why.append("elevation %d never mismatches" % t.elev)
    elif t.elev == 3:
        why.append("elevation 3 equals the player's: no mismatch (walks onto it)")
    return "; ".join(why) or None


def walkable_land(t):
    return not is_water(t) and t.col == 0 and t.beh not in (0x13,)


def analyse(name, reached=None):
    """reached: set of (x, y) a surfing player stands on (tools_hns/reach BFS) or None (Kanto: shore test only)"""
    mj, lay, g = load(name)
    W, H = lay.W, lay.H
    out = []          # (sev, x, y, text)
    seen_body = {}
    bodies = []
    for y in range(H):
        for x in range(W):
            if is_water(g[y][x]) and (x, y) not in seen_body:
                b = len(bodies)
                tiles = []
                q = deque([(x, y)])
                seen_body[(x, y)] = b
                while q:
                    cx, cy = q.popleft()
                    tiles.append((cx, cy))
                    for (dx, dy), _ in DIRS:
                        nx, ny = cx + dx, cy + dy
                        if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in seen_body and is_water(g[ny][nx]):
                            seen_body[(nx, ny)] = b
                            q.append((nx, ny))
                bodies.append(tiles)
    good = [0] * len(bodies)
    bad = [0] * len(bodies)
    edge = [False] * len(bodies)
    shorecount = [0] * len(bodies)
    for b, tiles in enumerate(bodies):
        for (x, y) in tiles:
            if x in (0, W - 1) or y in (0, H - 1):
                edge[b] = True
    for y in range(H):
        for x in range(W):
            L = g[y][x]
            if not walkable_land(L):
                continue
            for (dx, dy), dn in DIRS:
                nx, ny = x + dx, y + dy
                if not (0 <= nx < W and 0 <= ny < H) or not is_water(g[ny][nx]):
                    continue
                b = seen_body[(nx, ny)]
                shorecount[b] += 1
                if L.elev in (0, 15):
                    out.append(("INFO", x, y, "land elev %d facing %s water (%d,%d): player elevation inherited" % (L.elev, dn, nx, ny)))
                    continue
                if L.elev != 3:
                    out.append(("INFO", x, y, "land elev %d (not 3) facing %s water (%d,%d): engine never offers Surf here" % (L.elev, dn, nx, ny)))
                    continue
                f = start_fault(g[ny][nx], dn)
                if f is None:
                    good[b] += 1
                else:
                    bad[b] += 1
                    out.append(("REAL", x, y, "shore facing %s water (%d,%d): %s" % (dn, nx, ny, f)))
    # A surfer can glide under a bridge deck (walkable land at elevation 15, no collision; verified in mGBA on Route 26 / Route 47):
    # water bodies that touch the same deck are ONE body for reachability.
    par = list(range(len(bodies)))

    def find(i):
        while par[i] != i:
            par[i] = par[par[i]]
            i = par[i]
        return i
    deck_seen = set()
    for y in range(H):
        for x in range(W):
            t = g[y][x]
            if (x, y) in deck_seen or t.elev != 15 or t.col or is_water(t):
                continue
            q = deque([(x, y)])
            deck_seen.add((x, y))
            touch = set()
            while q:
                cx, cy = q.popleft()
                for (dx, dy), _ in DIRS:
                    nx, ny = cx + dx, cy + dy
                    if not (0 <= nx < W and 0 <= ny < H):
                        continue
                    if (nx, ny) in seen_body:
                        touch.add(seen_body[(nx, ny)])
                    elif (nx, ny) not in deck_seen and g[ny][nx].elev == 15 and not g[ny][nx].col and not is_water(g[ny][nx]):
                        deck_seen.add((nx, ny))
                        q.append((nx, ny))
            touch = sorted(touch)
            for o in touch[1:]:
                par[find(o)] = find(touch[0])
    groups = {}
    for b in range(len(bodies)):
        groups.setdefault(find(b), []).append(b)
    for root, members in groups.items():
        tiles = [t for b in members for t in bodies[b]]
        gd = sum(good[b] for b in members)
        sc = sum(shorecount[b] for b in members)
        eg = any(edge[b] for b in members)
        first = min(tiles, key=lambda t: (t[1], t[0]))
        if reached is not None:
            if len(tiles) >= 2 and not any(t in reached for t in tiles) and not eg:
                xs = [t[0] for t in tiles]; ys = [t[1] for t in tiles]
                near = any((tx + dx, ty + dy) in reached and (tx + dx, ty + dy) not in seen_body
                           for (tx, ty) in tiles for (dx, dy), _ in DIRS)
                if not near:
                    out.append(("INFO", first[0], first[1], "water body of %d tiles (x %d-%d, y %d-%d) lies in a region the reach BFS never walks (not a shore the player can stand on)"
                                % (len(tiles), min(xs), max(xs), min(ys), max(ys))))
                    continue
                out.append(("REAL", first[0], first[1], "water body of %d tiles (x %d-%d, y %d-%d, %d shore pairs, %d start Surf) is never surfed to by the reach BFS (pond never surfable)"
                            % (len(tiles), min(xs), max(xs), min(ys), max(ys), sc, gd)))
            continue
        if sc and not gd and not eg:
            xs = [t[0] for t in tiles]; ys = [t[1] for t in tiles]
            out.append(("REAL", first[0], first[1], "water body of %d tiles (x %d-%d, y %d-%d) has %d shore pair(s) but none can start Surf"
                        % (len(tiles), min(xs), max(xs), min(ys), max(ys), sc)))
        elif not sc and len(tiles) >= 6 and not eg:
            xs = [t[0] for t in tiles]; ys = [t[1] for t in tiles]
            out.append(("INFO", first[0], first[1], "water body of %d tiles (x %d-%d, y %d-%d) has no walkable shore (decor / reached by warp or Surf)"
                        % (len(tiles), min(xs), max(xs), min(ys), max(ys))))
    return out, bodies, good, bad


def reach_tiles(region):
    """{map name: set of tiles a player with every key item (Surf, Ascender, ...) stands on} from tools_hns/reach/region_reach.py"""
    sys.path.insert(0, str(HERE / "reach"))
    import region_reach as R
    import importlib
    importlib.reload(R)
    R.set_region(region)
    virt = R.load_virtual(region == "hoenn")
    w = R.World(npcs="block", virtual=virt)
    res = w.run([R.START])
    out = {}
    if region == "hoenn":
        runs = [res] + [R.World(npcs="block", virtual=virt, scenario=sc).run([R.START]) for sc in R.scenarios()]
    else:
        runs = [res]
    for r in runs:
        for mi, tiles in r.tiles.items():
            out.setdefault(w.maps[mi].name, set()).update(tiles)
    return out


def load_ignore():
    try:
        d = json.loads(IGNORE.read_text())
    except FileNotFoundError:
        return []
    for e in d.get("ignore", []):
        assert e.get("reason"), "surf_shores_ignore entry without a reason: %r" % e
    return d.get("ignore", [])


def ignored(rules, name, x, y):
    return any(fnmatch.fnmatch(name, e["map"]) and ("x" not in e or (e["x"] == x and e["y"] == y)) for e in rules)


def main(argv):
    glob, verbose, region = "*", False, "all"
    a = list(argv)
    while a:
        k = a.pop(0)
        if k == "--maps":
            glob = a.pop(0)
        elif k == "-v":
            verbose = True
        elif k == "--region":
            region = a.pop(0)
    g = json.loads((FR / "data/maps/map_groups.json").read_text())
    names = []
    for k in g["group_order"]:
        for n in g[k]:
            reg = "johto" if k in JOHTO else "hoenn" if k in HOENN else "kanto"
            if fnmatch.fnmatch(n, glob) and region in ("all", reg):
                names.append((n, reg))
    rules = load_ignore()
    reach = {}
    for rg in ("johto", "hoenn"):
        if region in ("all", rg):
            reach[rg] = reach_tiles(rg)
    real = 0
    summary = {}
    for n, reg in names:
        try:
            out, bodies, good, bad = analyse(n, reach.get(reg, {}).get(n) if reg in reach else None)
            if reg in reach and n not in reach[reg]:
                out = [o for o in out if o[0] != 'REAL' or 'never surfed' not in o[3]]   # whole map not reached by the BFS at all: check_reach reports that
        except Exception as e:        # a map with a missing layout file etc.
            print("ERROR %s: %r" % (n, e))
            continue
        for sev, x, y, txt in out:
            if sev == "REAL" and ignored(rules, n, x, y):
                sev = "IGNORED"
            if sev == "REAL":
                real += 1
                summary.setdefault(reg, 0)
                summary[reg] += 1
            if sev in ("REAL", "IGNORED") or verbose:
                print("%s [%s] %s (%d,%d): %s" % (sev, reg, n, x, y, txt))
    print("check_surf_shores: %d maps, %d REAL %s" % (len(names), real, summary))
    return 1 if real else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
