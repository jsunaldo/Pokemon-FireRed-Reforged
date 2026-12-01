#!/usr/bin/env python3
"""hoenn_fixes.py - the v3-hoenn-reach map fixes (idempotent).  Python 3.9.   python3 tools_hns/reach/hoenn_fixes.py
Scripts live in data/scripts/hoenn_reach.inc (hand-written, included after johto_reach.inc); this file does the map.json edits."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from reachlib import *


def dead_warps():
    """warp tile outside the map (Emerald's harbor dock edge): nothing can reach it and its destination is just as dead"""
    plan = {"SlateportCity": {8: (40, 7)}, "SlateportCity_Harbor": {2: (19, 15), 3: (20, 15)}}
    for m, exp in plan.items():
        mj = load_map(m)
        have = [(w["x"], w["y"]) for w in mj["warp_events"]]
        todo = [i for i, xy in exp.items() if i < len(have) and have[i] == xy]
        if todo:
            remove_warps(m, todo, force=True)
            print("removed dead warps", m, todo)


def move_obj(mapname, script, old, new, why):
    mj = load_map(mapname)
    for o in mj["object_events"]:
        if o["script"].endswith(script) and (o["x"], o["y"]) == old:
            o["x"], o["y"] = new
            save_map(mapname, mj)
            print("moved %s %s %s -> %s (%s)" % (mapname, script, old, new, why))
            return


def objects():
    move_obj("SootopolisCity", "CaveOfOriginExpert", (31, 18), (30, 18), "stood in the one-tile corridor to the Cave of Origin door")
    move_obj("MossdeepCity_SpaceCenter_1F", "Grunt2", (13, 2), (14, 2), "stood on the only tile that leads to the 2F stairs")


STAGES = [dead_warps, objects]


def main():
    for s in STAGES:
        s()


main()
