#!/usr/bin/env python3
"""Ladder direction lint (Python 3.9): a ladder warp must LOOK like the way it goes ("looks like X, acts like Y" bug class).

Art (verified by rendering every MB_LADDER metatile, see ART below):
  DOWN  ladder descending into a dark round hole (cave 645/687, Whirl 781, Burned Tower 653, Sprout 799, Hoenn 644/683/648/658/742 ...)
  UP    ladder standing on the floor with its rails rising off the top of the tile (662/663/686/695/795/823/949 ...)
For every warp whose tile has behaviour MB_LADDER (0x61) the destination's relative height is worked out:
  1. both maps have a floor suffix (B2F / 1F / 3F ...): compare floors (higher destination = up).  Same cave group is not required.
  2. destination has no floor suffix and its name says outdoors (Route, Plateau, Summit, Peak, Top, Town, City, Island, Outside, ...):
     counts as ABOVE the cave floor (a cave exit going up).  Other unsuffixed destinations are unknown.
  3. unknown: use the landing warp's own art - an up ladder must land on a down ladder and vice versa.
A warp is flagged when its art disagrees with the direction.  Also flagged: a ladder tile whose id is not in ART (classify it), and
(rule 1/2 only, as INFO) a pair whose two ends show the same art.
Ignore list: tools_hns/ladder_direction_ignore.json  [{"map": "MAP_X", "x": 1, "y": 2, "reason": "..."}]  ("*" = any x/y).
Exit status 1 on any unexplained mismatch.  Usage: check_ladder_direction.py [--verbose]"""
import glob, json, re, struct, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ladder_render import Tilesets

MB_LADDER = 0x61
CAVE_DOWN = {645, 687, 781}
CAVE_UP = {662, 663, 686, 695, 780, 795, 823, 897, 949, 1012}
CAVE = ("Cave", "CeruleanCave", "DiglettsCave", "HnsCaveDefault", "HnsCaveDragonsDen", "HnsCaveGray", "HnsCaveIce",
        "HnsWhirlIslands", "MtEmber", "NavelRock", "RockTunnel", "SeafoamIslands", "HnsDragonsDenShrine", "HnsBlackthornGym")
ART = {("gTileset_" + n): (CAVE_DOWN, CAVE_UP) for n in CAVE}
ART.update({
    "gTileset_HnsBurnedTower": ({653}, {669}),
    "gTileset_HnsPowerPlantGeneratorRoom": ({799}, {800}),
    "gTileset_HnsAzaleaTown": ({745}, set()),
    "gTileset_HnsRuinsOfAlphB1F": (set(), {741}),
    "gTileset_HoennIntCave": ({644, 683}, {659, 660, 681, 682, 800}),
    "gTileset_HoennIntMeteorFalls": ({648}, {647}),
    "gTileset_HoennIntSootopolisGymBuilding": ({658}, {652}),
    "gTileset_HoennLgCave": ({742}, {744}),
})
OUTDOOR = re.compile(r"ROUTE|PLATEAU|SUMMIT|PEAK|TOP|TOWN|CITY|OUTSIDE|OUTSKIRTS|ISLAND_(?:HARBOR|OUTSIDE)|VILLAGE|PATH$|WOODS|FOREST|MOUNTAIN$")
FLOOR = re.compile(r"^(.*?)_(B\d+F|\d+F)(?:_|$)")


def floor(map_id):
    m = FLOOR.match(map_id.replace("MAP_", "", 1))
    if not m:
        return None
    f = m.group(2)
    return -int(f[1:-1]) if f[0] == "B" else int(f[:-1])


def art_of(sym_sec, mid):
    """'down' / 'up' / None (mid in primary = 'unknown')."""
    d, u = ART.get(sym_sec, (set(), set()))
    return "down" if mid in d else "up" if mid in u else None


def main():
    verbose = "--verbose" in sys.argv
    ts = Tilesets()
    lay = {l["id"]: l for l in json.load(open(ROOT / "data/layouts/layouts.json"))["layouts"] if "id" in l}
    maps = {}
    for f in sorted(glob.glob(str(ROOT / "data/maps/*/map.json"))):
        m = json.load(open(f))
        if "layout" in m:
            maps[m["id"]] = (Path(f).parent.name, m, lay[m["layout"]])
    blocks = {}

    def tile(mid_, x, y):
        name, m, l = maps[mid_]
        if mid_ not in blocks:
            blocks[mid_] = open(ROOT / l["blockdata_filepath"], "rb").read()
        d = blocks[mid_]
        if not (0 <= x < l["width"] and 0 <= y < l["height"]):
            return None
        mt = struct.unpack_from("<H", d, (y * l["width"] + x) * 2)[0] & 0x3FF
        return mt, ts.behavior(l["primary_tileset"], l["secondary_tileset"], mt), l["secondary_tileset"]

    ign = json.load(open(ROOT / "tools_hns/ladder_direction_ignore.json")) if (ROOT / "tools_hns/ladder_direction_ignore.json").exists() else []
    ignored = lambda mid_, x, y: any(i["map"] in (mid_, "*") and i.get("x", "*") in (x, "*") and i.get("y", "*") in (y, "*") for i in ign)
    bad, info, n = [], [], 0
    for mid_, (name, m, l) in sorted(maps.items()):
        for x_i, w in enumerate(m.get("warp_events", [])):
            t = tile(mid_, w["x"], w["y"])
            if not t or t[1] != MB_LADDER:
                continue
            n += 1
            mt, _, sec = t
            art = art_of(sec, mt)
            tag = "%s (%d,%d) warp %d tile %d -> %s#%s" % (mid_, w["x"], w["y"], x_i, mt, w["dest_map"], w["dest_warp_id"])
            if art is None:
                if not ignored(mid_, w["x"], w["y"]):
                    bad.append(tag + ": ladder tile %d of %s has no up/down classification in ART" % (mt, sec))
                continue
            dm = w["dest_map"]
            dart = None
            if dm in maps:
                dws = maps[dm][1].get("warp_events", [])
                try:
                    dw = dws[int(w["dest_warp_id"])]
                    dt = tile(dm, dw["x"], dw["y"])
                    if dt and dt[1] == MB_LADDER:
                        dart = art_of(dt[2], dt[0])
                except (ValueError, IndexError):
                    pass
            fs, fd = floor(mid_), floor(dm)
            rel, why = None, ""
            if fs is not None and fd is not None and fs != fd:
                rel, why = ("up" if fd > fs else "down"), "floors %d->%d" % (fs, fd)
            elif fd is None and OUTDOOR.search(dm.replace("MAP_", "", 1)):
                rel, why = "up", "destination is outdoors"
            elif dart:
                rel, why = ("up" if dart == "down" else "down"), "landing ladder shows %s" % dart
            if rel is None:
                info.append(tag + ": direction unknown (art %s)" % art)
                continue
            if art != rel and not ignored(mid_, w["x"], w["y"]):
                bad.append("%s: art %s but goes %s (%s)" % (tag, art, rel, why))
            elif dart and dart == art and not why.startswith("landing"):
                info.append(tag + ": both ends show %s art (%s)" % (art, why))
    for s in (info if verbose else []):
        print("INFO", s)
    for s in bad:
        print("FAIL", s)
    print("%d ladder warps checked, %d mismatches, %d info lines (--verbose)" % (n, len(bad), len(info)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
