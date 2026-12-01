#!/usr/bin/env python3
"""Print the collision grid of a map (# blocked, . open, number = object/warp marks).  usage: grid.py MapName"""
import json, struct, sys
from pathlib import Path
FR = Path(__file__).resolve().parent.parent.parent
n = sys.argv[1]
m = json.loads((FR / "data/maps" / n / "map.json").read_text())
lay = {l["id"]: l for l in json.loads((FR / "data/layouts/layouts.json").read_text())["layouts"] if "id" in l}[m["layout"]]
W, H = lay["width"], lay["height"]
b = [v for (v,) in struct.iter_unpack("<H", (FR / lay["blockdata_filepath"]).read_bytes())]
g = [["#" if (b[y * W + x] >> 10) & 3 else "." for x in range(W)] for y in range(H)]
for o in m.get("object_events", []):
    g[o["y"]][o["x"]] = "O"
for w in m.get("warp_events", []):
    g[w["y"]][w["x"]] = "W"
for c in m.get("coord_events", []):
    g[c["y"]][c["x"]] = "C" if g[c["y"]][c["x"]] != "W" else "W"
print("    " + "".join(str(x % 10) for x in range(W)))
for y in range(H):
    print("%3d " % y + "".join(g[y]))
