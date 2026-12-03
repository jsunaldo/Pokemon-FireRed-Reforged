#!/usr/bin/env python3
"""np1: add the nostalgia-pack objects/triggers to the map JSONs and wire the map scripts. Idempotent. Run from the worktree root."""
import json, re
ROOT = "."
def obj(gfx, x, y, move, script, flag="0", local_id=None, rx=0, ry=0, elev=3):
    o = {}
    if local_id: o["local_id"] = local_id
    o.update({"graphics_id": gfx, "x": x, "y": y, "elevation": elev, "movement_type": move, "movement_range_x": rx, "movement_range_y": ry,
              "trainer_type": "TRAINER_TYPE_NONE", "trainer_sight_or_berry_tree_id": "0", "script": script, "flag": flag})
    return o
def trig(x, y, var, val, script):
    return {"type": "trigger", "x": x, "y": y, "elevation": 3, "var": var, "var_value": str(val), "script": script}

def edit(m, objs=(), coords=()):
    p = "%s/data/maps/%s/map.json" % (ROOT, m)
    d = json.load(open(p))
    have = {(o["script"]): o for o in d["object_events"]}
    for o in objs:
        if o["script"] not in have:
            d["object_events"].append(o)
        else:   # already there: keep it in sync with this script (position / sprite / flag)
            have[o["script"]].update({k: o[k] for k in ("x", "y", "elevation", "graphics_id", "movement_type", "flag")})
    haveC = {(c["x"], c["y"], c["script"]) for c in d["coord_events"]}
    for c in coords:
        if (c["x"], c["y"], c["script"]) not in haveC:
            d["coord_events"].append(c)
    open(p, "w").write(json.dumps(d, indent=2, ensure_ascii=False) + "\n")

NPC = "OBJ_EVENT_GFX_"
# 1. Route 101: Birch, his bag, the Zigzagoon (Emerald positions) + Emerald's trigger tiles
edit("Route101",
     [obj(NPC + "HCAST_BIRCH", 9, 13, "MOVEMENT_TYPE_FACE_DOWN", "0x0", "FLAG_NP1_HIDE_R101_BIRCH", "LOCALID_NP1_R101_BIRCH"),
      obj(NPC + "NP1_BIRCH_BAG", 7, 14, "MOVEMENT_TYPE_FACE_DOWN", "Route101_EventScript_BirchsBag", "FLAG_NP1_HIDE_R101_BAG", "LOCALID_NP1_R101_BAG"),
      obj(NPC + "HRP_ZIGZAGOON", 10, 13, "MOVEMENT_TYPE_FACE_DOWN", "0x0", "FLAG_NP1_HIDE_R101_ZIGZAGOON", "LOCALID_NP1_R101_ZIGZAGOON")],
     [trig(10, 19, "VAR_NP1_ROUTE101_STATE", 1, "Route101_EventScript_StartBirchRescue"), trig(11, 19, "VAR_NP1_ROUTE101_STATE", 1, "Route101_EventScript_StartBirchRescue"),
      trig(10, 18, "VAR_NP1_ROUTE101_STATE", 2, "Route101_EventScript_PreventExitSouth"), trig(11, 18, "VAR_NP1_ROUTE101_STATE", 2, "Route101_EventScript_PreventExitSouth"),
      trig(6, 16, "VAR_NP1_ROUTE101_STATE", 2, "Route101_EventScript_PreventExitWest"), trig(6, 15, "VAR_NP1_ROUTE101_STATE", 2, "Route101_EventScript_PreventExitWest"),
      trig(6, 17, "VAR_NP1_ROUTE101_STATE", 2, "Route101_EventScript_PreventExitWest"), trig(6, 18, "VAR_NP1_ROUTE101_STATE", 2, "Route101_EventScript_PreventExitWest"),
      trig(7, 13, "VAR_NP1_ROUTE101_STATE", 2, "Route101_EventScript_PreventExitNorth")])
# 2/3. Slateport Harbor: two Aqua ex-grunts + a chatting one; Matt after the Hoenn League
edit("SlateportCity_Harbor",
     [obj(NPC + "NP1_AQUA_GRUNT_M", 8, 13, "MOVEMENT_TYPE_FACE_DOWN", "SlateportCity_Harbor_EventScript_AquaGrunt1", elev=0),
      obj(NPC + "NP1_AQUA_GRUNT_F", 4, 13, "MOVEMENT_TYPE_FACE_RIGHT", "SlateportCity_Harbor_EventScript_AquaGrunt2", elev=0),
      obj(NPC + "NP1_AQUA_GRUNT_M", 14, 13, "MOVEMENT_TYPE_FACE_LEFT", "SlateportCity_Harbor_EventScript_AquaGrunt3", elev=0),
      obj(NPC + "NP1_MATT", 6, 14, "MOVEMENT_TYPE_FACE_UP", "SlateportCity_Harbor_EventScript_Matt", "FLAG_NP1_HIDE_MATT", "LOCALID_NP1_MATT", elev=0)])
# 2. Mt. Chimney Cable Car Station: Magma ex-grunts
edit("MtChimney_CableCarStation",
     [obj(NPC + "NP1_MAGMA_GRUNT_F", 9, 9, "MOVEMENT_TYPE_FACE_LEFT", "MtChimney_CableCarStation_EventScript_MagmaGrunt2"),
      obj(NPC + "NP1_MAGMA_GRUNT_M", 3, 9, "MOVEMENT_TYPE_FACE_RIGHT", "MtChimney_CableCarStation_EventScript_MagmaGrunt3")])
# 2/3. Lavaridge hot springs: a Magma ex-grunt; Tabitha after the Hoenn League
edit("LavaridgeTown",
     [obj(NPC + "NP1_MAGMA_GRUNT_M", 6, 5, "MOVEMENT_TYPE_FACE_LEFT", "LavaridgeTown_EventScript_MagmaGrunt1"),
      obj(NPC + "NP1_TABITHA", 3, 4, "MOVEMENT_TYPE_FACE_RIGHT", "LavaridgeTown_EventScript_Tabitha", "FLAG_NP1_HIDE_TABITHA", "LOCALID_NP1_TABITHA")])
# 3. Meteor Falls: Courtney after the Hoenn League
edit("MeteorFalls_1F_1R",
     [obj(NPC + "NP1_COURTNEY", 13, 20, "MOVEMENT_TYPE_FACE_DOWN", "MeteorFalls_1F_1R_EventScript_Courtney", "FLAG_NP1_HIDE_COURTNEY", "LOCALID_NP1_COURTNEY")])
# 4. Mauville Pokemon Center 1F: the storyteller (Emerald's MauvilleOldMan spot)
edit("MauvilleCity_PokemonCenter_1F",
     [obj(NPC + "OLD_MAN_1", 2, 3, "MOVEMENT_TYPE_FACE_LEFT", "MauvilleCity_PokemonCenter_1F_EventScript_Storyteller")])
# 5. Fan club: the four members hr1 skipped (Emerald positions)
edit("LilycoveCity_PokemonTrainerFanClub",
     [obj(NPC + "LITTLE_BOY", 7, 11, "MOVEMENT_TYPE_FACE_UP", "LilycoveCity_PokemonTrainerFanClub_EventScript_NinjaBoy"),
      obj(NPC + "BOY", 1, 9, "MOVEMENT_TYPE_FACE_DOWN", "LilycoveCity_PokemonTrainerFanClub_EventScript_Boy"),
      obj(NPC + "WOMAN_3", 3, 10, "MOVEMENT_TYPE_FACE_RIGHT", "LilycoveCity_PokemonTrainerFanClub_EventScript_Woman"),
      obj(NPC + "OLD_WOMAN", 10, 10, "MOVEMENT_TYPE_FACE_LEFT", "LilycoveCity_PokemonTrainerFanClub_EventScript_ExpertF")])

# ---- map script wiring
def sub(path, old, new):
    t = open(path).read()
    if new in t: return
    assert old in t, (path, old)
    open(path, "w").write(t.replace(old, new, 1))
sub("data/maps/Route101/scripts.inc", "Route101_MapScripts::\n\t.byte 0\n", "Route101_MapScripts::\n\tmap_script MAP_SCRIPT_ON_TRANSITION, Route101_OnTransition\n\t.byte 0\n")
sub("data/maps/SlateportCity_Harbor/scripts.inc", "SlateportCity_Harbor_MapScripts::\n\t.byte 0\n", "SlateportCity_Harbor_MapScripts::\n\tmap_script MAP_SCRIPT_ON_TRANSITION, SlateportCity_Harbor_OnTransition\n\t.byte 0\n")
sub("data/maps/LavaridgeTown/scripts.inc", "map_script MAP_SCRIPT_ON_TRANSITION, HoennJirachi_OnTransition_Lavaridge", "map_script MAP_SCRIPT_ON_TRANSITION, NP1_OnTransition_Lavaridge")
sub("data/maps/MeteorFalls_1F_1R/scripts.inc", "\tmap_script MAP_SCRIPT_ON_LOAD, MeteorFalls_1F_1R_OnLoad\n", "\tmap_script MAP_SCRIPT_ON_LOAD, MeteorFalls_1F_1R_OnLoad\n\tmap_script MAP_SCRIPT_ON_TRANSITION, MeteorFalls_1F_1R_OnTransition\n")
# fan club: the member scripts + texts moved to data/scripts/np1_nostalgia.inc
open("data/maps/LilycoveCity_PokemonTrainerFanClub/scripts.inc", "w").write("LilycoveCity_PokemonTrainerFanClub_MapScripts::\n\t.byte 0\n")
t = open("data/event_scripts.s").read()
inc = '\t.include "data/scripts/np1_nostalgia.inc"\n'
if inc not in t:
    t = t.replace('\t.include "data/scripts/hr1_people.inc"\n', '\t.include "data/scripts/hr1_people.inc"\n' + inc, 1)
    open("data/event_scripts.s", "w").write(t)
print("ok")
