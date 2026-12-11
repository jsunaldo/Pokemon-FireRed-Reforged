#!/usr/bin/env python3
"""check_reach.py - per-map warp reachability (Python 3.9, read-only; exit 1 on any REAL not covered by reach_ignore.json).

For every Johto and Hoenn map (the gMapGroup_JohtoHnS* / gMapGroup_Hoenn* groups): every warp tile must be walkable-to from at least one OTHER way into
the map - the arrival tile of another warp that something targets, a connection edge, or a scripted arrival (reach/virtual_warps.json).
Movement set (tools_hns/reach/region_reach.World.try_move): walk, one-way ledges, directional-impassable tiles, ice, Surf (start from an elevation-3
shore, leave onto elevation 3), the Ascender up a waterfall, Cut / Rock Smash / whirlpool objects passable, Strength boulders passable (optimistic),
elevation changes only where the engine allows them (stairs / elevation 0 / bridge 15).  NPC objects are treated as passable (so a REAL is terrain-only).
Hoenn: strict FRLG warp-tile rule + the gym puzzle states of puzzle_patches.json (base state OR any switch scenario).
  REAL   the warp cannot be reached from any other entry of its map (blocked by walls / elevation / one-way ledges / water), and the map has other entries
  MAYBE  the only entry that reaches it is itself the arrival of a warp nothing targets
A warp that a script fires (fall, scripted door) is listed in tools_hns/reach_ignore.json {"map","warp","reason"}; every entry needs a reason.
Usage: check_reach.py [--maps GLOB] [-v] [--md OUT]"""
import fnmatch, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "reach"))
import region_reach as R  # noqa: E402
import localreach as L  # noqa: E402

IGNORE = HERE / "reach_ignore.json"


def load_ignore():
    try:
        d = json.loads(IGNORE.read_text())
    except FileNotFoundError:
        return []
    for e in d.get("ignore", []):
        assert e.get("reason"), "reach_ignore entry without a reason: %r" % e
    return d.get("ignore", [])


def ignored(rules, name, wi):
    for e in rules:
        if fnmatch.fnmatch(name, e["map"]) and (e.get("warp") is None or e["warp"] == wi):
            return True
    return False


CAVE_RE = re.compile(r"Cave|Tunnel|Mine|Hideout|Tomb|Cavern", re.I)
OUTDOOR = {"MAP_TYPE_ROUTE", "MAP_TYPE_TOWN", "MAP_TYPE_CITY", "MAP_TYPE_OCEAN_ROUTE"}


def all_targets():
    """{(dest map const, warp id): set of 'cave' / 'open' source kinds} for every warp in the data tree"""
    t = {}
    for p in (HERE.parent / "data/maps").glob("*/map.json"):
        try:
            j = json.loads(p.read_text())
        except Exception:
            continue
        for w in j.get("warp_events") or []:
            try:
                kind = "cave" if (j.get("map_type") == "MAP_TYPE_UNDERGROUND" or CAVE_RE.search(j["name"])) else "open"
                t.setdefault((w["dest_map"], int(str(w["dest_warp_id"]), 0)), set()).add(kind)
            except ValueError:
                pass
    return t


def seeds_for(w, m, targets, virt):
    """[(label, x, y, surf)] ways into map m"""
    out = []
    for wi, wp in enumerate(m.warps):
        x, y = wp["x"], wp["y"]
        if not (0 <= x < m.W and 0 <= y < m.H):
            continue
        src = targets.get((m.mj["id"], wi))
        kind = "untargeted" if not src else ("warp" if ("open" in src or m.mj.get("map_type") not in OUTDOOR) else "cavewarp")
        out.append(("%s#%d" % (kind, wi), x, y, False, wi))
    for d, off, t in w.conn[m.i]:
        edge = []
        if d == "up":
            edge = [(x, 0) for x in range(m.W) if w.resolve(m, x, -1)]
        elif d == "down":
            edge = [(x, m.H - 1) for x in range(m.W) if w.resolve(m, x, m.H)]
        elif d == "left":
            edge = [(0, y) for y in range(m.H) if w.resolve(m, -1, y)]
        elif d == "right":
            edge = [(m.W - 1, y) for y in range(m.H) if w.resolve(m, m.W, y)]
        for (x, y) in edge:
            out.append(("conn-" + d, x, y, False, None))
    for v in virt:
        if v["dst_map"] == m.name:
            out.append(("virtual", v["dst_x"], v["dst_y"], False, None))
    return out


def analyse(worlds, name, targets, virt):
    """-> list of (warp idx, severity, detail)"""
    w0 = worlds[0]
    m0 = w0.by_name[name]
    seeds = seeds_for(w0, m0, targets, virt)
    covered = {tuple(v["covers"]) for v in virt if "covers" in v}
    # hits[seed] = set of warps reached
    hits = []
    for (lab, x, y, s, own) in seeds:
        hs = set()
        for w in worlds:
            m = w.by_name[name]
            if m.col[y][x] and own is None:
                continue
            wet = L.is_wet(m, x, y)
            t, h = L.local_flood(w, m, [(x, y, wet)], True)
            hs |= h
        hits.append(hs)
    out = []
    for wi, wp in enumerate(m0.warps):
        if (name, wi) in covered:
            continue
        x, y = wp["x"], wp["y"]
        if not (0 <= x < m0.W and 0 <= y < m0.H):
            out.append((wi, "REAL", "warp tile (%d,%d) is outside the map" % (x, y)))
            continue
        others = [i for i, sd in enumerate(seeds) if sd[4] != wi]
        if not others:
            continue            # the only way in is this warp itself
        normal = [i for i in others if seeds[i][0][:4] in ("warp", "conn", "virt")]
        cave = [i for i in others if seeds[i][0].startswith("cavewarp")]
        targeted = bool(targets.get((m0.mj["id"], wi)))
        if any(wi in hits[i] for i in normal):
            continue
        if any(wi in hits[i] for i in cave):
            out.append((wi, "MAYBE", "cave-only: reachable only from the arrival of a warp that comes out of a cave / dungeon map"))
        elif any(wi in hits[i] for i in others):
            out.append((wi, "MAYBE", "reached only from an arrival nothing targets"))
        elif targeted:
            out.append((wi, "MAYBE", "arrival pocket: walled off from every other way in; the player only gets there by the paired warp (one-way ledge / ladder / puzzle)"))
        elif normal or cave:
            out.append((wi, "REAL", "warp (%d,%d) -> %s is never arrived at and cannot be walked to from %s" % (x, y, wp["dest_map"], ", ".join(sorted({seeds[i][0] for i in normal + cave})))))
    return out


def build_worlds(region):
    R.set_region(region)
    virt = R.load_virtual(region == "hoenn")
    base = R.World(npcs="pass", virtual=virt)
    worlds = [base]
    if region == "hoenn":
        worlds += [R.World(npcs="pass", virtual=virt, scenario=sc) for sc in R.scenarios()]
    return worlds, virt


def main(argv=None):
    a = list(argv if argv is not None else sys.argv[1:])
    verbose = "-v" in a
    glob = "*"
    if "--maps" in a:
        glob = a[a.index("--maps") + 1]
    md = a[a.index("--md") + 1] if "--md" in a else None
    rules = load_ignore()
    targets = all_targets()
    rows = []
    nmaps = 0
    for region in ("johto", "hoenn"):
        R.GROUPS = ("gMapGroup_JohtoHnS", "gMapGroup_JohtoHnSInterior", "gMapGroup_JohtoHnSInterior2", "gMapGroup_JohtoSafari")
        R.STRICT_WARPS = False
        R.SURF_FLAT = False
        R.SLIDE_BLOCK = False
        worlds, virt = build_worlds(region)
        for m in worlds[0].maps:
            if not fnmatch.fnmatch(m.name, glob):
                continue
            nmaps += 1
            for wi, sev, detail in analyse(worlds, m.name, targets, virt):
                ign = ignored(rules, m.name, wi)
                rows.append((sev if not ign else "IGNORED", region, m.name, wi, detail))
    real = [r for r in rows if r[0] == "REAL"]
    maybe = [r for r in rows if r[0] == "MAYBE"]
    print("check_reach: %d maps | REAL %d | MAYBE %d | ignored %d" % (nmaps, len(real), len(maybe), sum(1 for r in rows if r[0] == "IGNORED")))
    for r in rows:
        if r[0] in ("REAL",) or verbose:
            print("  %-7s %-6s %-40s warp %-3d %s" % r)
    if md:
        Path(md).write_text("\n".join("| %s | %s | %s | %d | %s |" % r for r in rows) + "\n")
    return 1 if real else 0


if __name__ == "__main__":
    sys.exit(main())
