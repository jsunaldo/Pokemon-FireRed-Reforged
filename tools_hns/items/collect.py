#!/usr/bin/env python3
"""Collect HnS item/field objects and Crystal Legacy items per Johto map -> collected.json  (Python 3.9)"""
import json, re, sys
from icommon import *

# CL map -> our map(s). A single CL map may feed one of ours.
CL2OURS = {}
def norm(s): return re.sub(r"[^a-z0-9]", "", s.lower())
D = drops()
ours = list(D)
nour = {norm(o): o for o in ours}
for p in sorted((CL / "maps").glob("*.asm")):
    n = p.stem
    if norm(n) in nour: CL2OURS[n] = nour[norm(n)]
CL2OURS.update({
 "BurnedTower1F": "BurnedTower_1F", "BurnedTowerB1F": "BurnedTower_B1F",
 "IcePath1F": "IcePath_1F", "IcePathB1F": "IcePath_B1F", "IcePathB2FBlackthornSide": "IcePath_B2F", "IcePathB2FMahoganySide": "IcePath_B2F",
 "IcePathB3F": "IcePath_B4F",
 "UnionCave1F": "UnionCave_1F", "UnionCaveB1F": "UnionCave_B1F", "UnionCaveB2F": "UnionCave_B2F",
 "DarkCaveVioletEntrance": "DarkCave_NorthSide", "DarkCaveBlackthornEntrance": "DarkCave_SouthSide",
 "MountMortar1FInside": "MtMortar_1F_North", "MountMortar1FOutside": "MtMortar_1F_South", "MountMortar2FInside": "MtMortar_2F", "MountMortarB1F": "MtMortar_B1F",
 "TinTower3F": "TinTower_3F", "TinTower4F": "TinTower_4F", "TinTower5F": "TinTower_5F", "TinTower6F": "TinTower_6F", "TinTower7F": "TinTower_7F", "TinTower8F": "TinTower_8F", "TinTower9F": "TinTower_9F",
 "SproutTower1F": "SproutTower_1F", "SproutTower2F": "SproutTower_2F", "SproutTower3F": "SproutTower_3F",
 "OlivineLighthouse3F": "OlivineCity_Lighthouse", "OlivineLighthouse5F": "OlivineCity_Lighthouse", "OlivineLighthouse6F": "OlivineCity_Lighthouse",
 "RuinsOfAlphAerodactylItemRoom": "RuinsOfAlph_PuzzleAndRewardChambers", "RuinsOfAlphHoOhItemRoom": "RuinsOfAlph_PuzzleAndRewardChambers",
 "RuinsOfAlphKabutoItemRoom": "RuinsOfAlph_PuzzleAndRewardChambers", "RuinsOfAlphOmanyteItemRoom": "RuinsOfAlph_PuzzleAndRewardChambers",
 "SilverCaveRoom1": "MtSilver_1F_WaterfallRoom", "SilverCaveRoom2": "MtSilver_2F", "SilverCaveItemRooms": "MtSilver_1F_ItemRoom", "SilverCaveOutside": "MtSilver_Snow",
 "GoldenrodUnderground": "GoldenrodCity_UndergroundTunnel", "GoldenrodUndergroundSwitchRoomEntrances": "GoldenrodCity_UndergroundSwitches",
 "GoldenrodUndergroundWarehouse": "GoldenrodCity_UndergroundStorage", "GoldenrodDeptStoreB1F": "GoldenrodCity_DepartmentStoreBasement",
 "NationalPark": "NationalPark_Normal", "NationalParkBugContest": "NationalPark_BugContest",
 "TohjoFalls": "TohjoFalls_Cavern", "DragonsDenB1F": "DragonsDen_Cavern",
 "WhirlIslandB1F": "WhirlIslands_B1F", "WhirlIslandB2F": "WhirlIslands_B2F", "WhirlIslandNE": "WhirlIslands_1F", "WhirlIslandSW": "WhirlIslands_1F",
 "TeamRocketBaseB1F": "RocketHideout_B1F", "TeamRocketBaseB2F": "RocketHideout_B2F", "TeamRocketBaseB3F": "RocketHideout_B3F",
 "SlowpokeWellB1F": "SlowpokeWell_B1F", "SlowpokeWellB2F": "SlowpokeWell_B2F",
 "MahoganyTown": "Mahoganytown", "Route26": "Route26",
})
# only maps that exist in our Johto set
CL2OURS = {k: v for k, v in CL2OURS.items() if v in D}

def cls(o):
    g = o["gfx"].replace("OBJ_EVENT_GFX_", "")
    if g in ("POKE_BALL", "ITEM_BALL"): return "ball"
    if g == "FOSSIL" and o["flag"].startswith("FLAG_ITEM_"): return "ball"
    return {"BREAKABLE_ROCK": "rock", "PUSHABLE_BOULDER": "boulder", "BERRY_TREE": "tree", "CUTTABLE_TREE": "cut"}.get(g)

out = {}
for m, v in D.items():
    ent = {"balls": [], "rocks": [], "boulders": [], "trees": [], "cuts": [], "cl_balls": [], "cl_hidden": [], "cl_maps": []}
    for o in v["objects"]:
        c = cls(o)
        if not c: continue
        r = o["raw"]
        rec = {"x": o["x"], "y": o["y"], "script": o["script"], "hideflag": o["flag"], "elev": r["elevation"], "tile": tile(m, o["x"], o["y"])}
        if c == "ball":
            cm = " ".join(o["commands"])
            mm = re.search(r"finditem (\w+)(?:, (\d+))?", cm)
            rec["hns_item"] = mm.group(1) if mm else (item_from_label(o["script"]) if not o["commands"] else None)
            rec["qty"] = int(mm.group(2) or 1) if mm else 1
            rec["cmds"] = o["commands"]
            ent["balls"].append(rec)
        elif c == "rock": ent["rocks"].append(rec)
        elif c == "boulder": ent["boulders"].append(rec)
        elif c == "cut": ent["cuts"].append(rec)
        elif c == "tree":
            rec["berry"] = r["trainer_sight_or_berry_tree_id"]; ent["trees"].append(rec)
    for cm, om in CL2OURS.items():
        if om == m:
            p = cl_parse(cm); ent["cl_maps"].append(cm)
            for b in p["balls"]: b.update(cl=cm, dims=p["dims"]); ent["cl_balls"].append(b)
            for b in p["hidden"]: b.update(cl=cm, dims=p["dims"]); ent["cl_hidden"].append(b)
    lay = layout_of(load_map(m)); ent["dims"] = (lay["width"], lay["height"])
    if any(ent[k] for k in ("balls", "rocks", "boulders", "trees", "cuts", "cl_balls", "cl_hidden")): out[m] = ent
json.dump(out, open(HERE / "collected.json", "w"), indent=1)
tot = {k: sum(len(e[k]) for e in out.values()) for k in ("balls", "rocks", "boulders", "trees", "cuts", "cl_balls", "cl_hidden")}
print(len(out), "maps", tot)
