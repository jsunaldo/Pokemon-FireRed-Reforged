#!/usr/bin/env python3
"""v3 Hoenn Sootopolis gym: the real cracking-ice puzzle (idempotent).  Run from the worktree root.
 * appends Emerald's Ice_Broken / Ice_Cracked (and the Stairs id) to the pruned interior tileset (extend_tileset.py)
 * regenerates include/hoenn_gym_metatiles.h
 * writes the 1F map scripts (OnTransition / OnResume / OnLoad / OnFrame table, stair unlocks, fall to B1F) from Emerald Legacy
 * Ice_Broken's behaviour is forced to MB_NORMAL: Emerald makes the fall a script (OnFrame, VAR_ICE_STEP_COUNT == 0), the converter's
   MB_FALL_WARP would add a second, warp-event-less fall."""
import os, sys, json, struct
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gym_puzzles as GP, extend_tileset as XT
ROOT = XT.WT
labs = ["METATILE_SootopolisGym_Ice_Broken", "METATILE_SootopolisGym_Ice_Cracked", "METATILE_SootopolisGym_Stairs"]
ids = GP.mtile("SootopolisCity_Gym_1F", labs)
GP.finish(str(ROOT))
# Ice_Broken behaviour -> normal
ap = ROOT / "data/tilesets/secondary/hoenn_int_sootopolis_gym_building/metatile_attributes.bin"
a = bytearray(ap.read_bytes()); o = (ids["METATILE_SootopolisGym_Ice_Broken"] - 640) * 4
v = struct.unpack_from("<I", a, o)[0]
struct.pack_into("<I", a, o, v & ~0x1FF); ap.write_bytes(bytes(a))
M = "SootopolisCity_Gym_1F"
sp = ROOT / ("data/maps/%s/scripts.inc" % M)
s = sp.read_text()
if "OnFrame" not in s:
    P = M + "_"
    ms = ["map_script MAP_SCRIPT_ON_FRAME_TABLE, %sOnFrame" % P, "map_script MAP_SCRIPT_ON_RESUME, %sOnResume" % P,
          "map_script MAP_SCRIPT_ON_LOAD, %sOnLoad" % P, "map_script MAP_SCRIPT_ON_TRANSITION, %sOnTransition" % P]
    unl = "".join("%sEventScript_Unlock%sStairs::\n\taddvar VAR_ICE_STEP_COUNT, 1\n\tdelay 40\n\tplayse SE_ICE_STAIRS\n\tcall %sEventScript_CheckSetStairMetatiles\n\tspecial DrawWholeMapView\n\tend\n\n" % (P, n, P)
                  for n in ("First", "Second", "Third"))
    body = """%(P)sOnTransition:
	setvar VAR_ICE_STEP_COUNT, 1
	end

%(P)sOnResume:
	setstepcallback STEP_CB_SOOTOPOLIS_ICE
	end

%(P)sOnLoad:
	call %(P)sEventScript_CheckSetStairMetatiles
	special SetSootopolisGymCrackedIceMetatiles
	end

%(P)sEventScript_CheckSetStairMetatiles::
	goto_if_lt VAR_ICE_STEP_COUNT, 8, %(P)sEventScript_StopCheckingStairs  @ all stairs still ice
	goto_if_lt VAR_ICE_STEP_COUNT, 28, %(P)sEventScript_OpenFirstStairs
	goto_if_lt VAR_ICE_STEP_COUNT, 67, %(P)sEventScript_OpenFirstAndSecondStairs
	setmetatile 8, 4, METATILE_SootopolisGym_Stairs, FALSE
	setmetatile 8, 5, METATILE_SootopolisGym_Stairs, FALSE
%(P)sEventScript_OpenFirstAndSecondStairs::
	setmetatile 8, 10, METATILE_SootopolisGym_Stairs, FALSE
	setmetatile 8, 11, METATILE_SootopolisGym_Stairs, FALSE
%(P)sEventScript_OpenFirstStairs::
	setmetatile 8, 15, METATILE_SootopolisGym_Stairs, FALSE
	setmetatile 8, 16, METATILE_SootopolisGym_Stairs, FALSE
%(P)sEventScript_StopCheckingStairs::
	return

%(P)sOnFrame:
	map_script_2 VAR_ICE_STEP_COUNT, 8, %(P)sEventScript_UnlockFirstStairs
	map_script_2 VAR_ICE_STEP_COUNT, 28, %(P)sEventScript_UnlockSecondStairs
	map_script_2 VAR_ICE_STEP_COUNT, 67, %(P)sEventScript_UnlockThirdStairs
	map_script_2 VAR_ICE_STEP_COUNT, 0, %(P)sEventScript_FallThroughIce
	.2byte 0

%(unl)s%(P)sEventScript_FallThroughIce::
	lockall
	delay 20
	applymovement OBJ_EVENT_ID_PLAYER, %(P)sMovement_FallThroughIce
	waitmovement 0
	playse SE_FALL
	delay 60
	warphole MAP_SOOTOPOLIS_CITY_GYM_B1F
	waitstate
	end

%(P)sMovement_FallThroughIce:
	set_invisible
	step_end

""" % dict(P=P, unl=unl)
    for k, v in ids.items():
        body = body.replace(k, str(v))
    s = s.replace("%s_MapScripts::\n\t.byte 0\n" % M, "%s_MapScripts::\n%s\t.byte 0\n" % (M, "".join("\t%s\n" % x for x in ms)), 1)
    s = s.replace("%sEventScript_Wallace::" % P, body + "%sEventScript_Wallace::" % P, 1)
    sp.write_text(s)
    print("sootopolis: scripts patched", ids)
else:
    print("sootopolis: already patched")
