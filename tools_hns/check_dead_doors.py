#!/usr/bin/env python3
"""check_dead_doors.py - flag door/cave-mouth art with no warp on Johto outdoor maps (Python 3.9, read-only).

A metatile counts as door art for its tileset (primary ids < 0x280 are shared by every map on that primary) if some Johto outdoor map using that pair has a warp on it.
Any other cell drawing that metatile with no warp on it (or 1 tile away, for 2-wide doors) is a dead door:
the player sees a door they can never enter. Fix the art, or add the cell to dead_doors_ignore.json with a reason.
Exit 1 on any finding not allowlisted.
"""
import json, os, struct, sys, collections
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
os.chdir(ROOT)
GROUP = "gMapGroup_JohtoHnS"
L = {x["id"]: x for x in json.load(open("data/layouts/layouts.json"))["layouts"] if "id" in x}
grp = json.load(open("data/maps/map_groups.json"))
ign = json.load(open(ROOT / "tools_hns/dead_doors_ignore.json"))
ignset = {(e["map"], e["x"], e["y"]) for e in ign}
maps = []
for m in grp[GROUP]:
    p = "data/maps/%s/map.json" % m
    if not os.path.exists(p):
        continue
    j = json.load(open(p))
    l = L.get(j["layout"])
    if not l or "blockdata_filepath" not in l:
        continue
    b = open(l["blockdata_filepath"], "rb").read()
    maps.append((m, j, l, b))
cell = lambda l, b, x, y: struct.unpack_from("<H", b, (y * l["width"] + x) * 2)[0] & 0x3FF
doors = collections.defaultdict(set)
for m, j, l, b in maps:
    for w in j.get("warp_events", []):
        if 0 <= w["x"] < l["width"] and 0 <= w["y"] < l["height"]:
            t = cell(l, b, w["x"], w["y"])
            doors[l["primary_tileset"] if t < 0x280 else (l["primary_tileset"], l["secondary_tileset"])].add(t)
bad = []
for m, j, l, b in maps:
    ids = doors[l["primary_tileset"]] | doors[(l["primary_tileset"], l["secondary_tileset"])]
    wp = [(w["x"], w["y"]) for w in j.get("warp_events", [])]
    counts = collections.Counter(cell(l, b, x, y) for y in range(l["height"]) for x in range(l["width"]))
    for y in range(l["height"]):
        for x in range(l["width"]):
            t = cell(l, b, x, y)
            if t not in ids or counts[t] > 12:  # common tiles (floors, edges) that happen to carry a warp are not door art
                continue
            if any(abs(wx - x) + abs(wy - y) <= 1 for wx, wy in wp):
                continue
            if (m, x, y) in ignset:
                continue
            bad.append((m, x, y, t))
for m, x, y, t in bad:
    print("DEAD DOOR %s (%d,%d) metatile %03x: door art with no warp" % (m, x, y, t))
print("check_dead_doors: %d finding(s), %d allowlisted" % (len(bad), len(ignset)))
sys.exit(1 if bad else 0)
