#!/usr/bin/env python3
"""v3 Hoenn Fortree gym: the real rotating-gate puzzle (idempotent patch of data/maps/FortreeCity_Gym/scripts.inc).
The engine is src/rotating_gate.c (EWRAM-free port of Emerald's); the gate orientations live in VAR_TEMP_0..3 (8 gates, one byte each)."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
path = ROOT + "/data/maps/FortreeCity_Gym/scripts.inc"
s = open(path).read()
if "RotatingGate_InitPuzzle" in s:
    print("fortree: already patched"); raise SystemExit
M = "FortreeCity_Gym"
s = s.replace("%s_MapScripts::\n\t.byte 0\n" % M,
              "%s_MapScripts::\n\tmap_script MAP_SCRIPT_ON_TRANSITION, %s_OnTransition\n\tmap_script MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE, %s_OnWarp\n\t.byte 0\n" % (M, M, M), 1)
body = """%(M)s_OnTransition:
	special RotatingGate_InitPuzzle
	end

%(M)s_OnWarp:
	map_script_2 VAR_TEMP_0, VAR_TEMP_0, %(M)s_EventScript_InitRotatingGates
	.2byte 0

@ NOTE: this rotating gate puzzle makes use of VAR_TEMP_0 - VAR_TEMP_3
%(M)s_EventScript_InitRotatingGates::
	special RotatingGate_InitPuzzleAndGraphics
	end

""" % dict(M=M)
s = s.replace("%s_EventScript_Winona::" % M, body + "%s_EventScript_Winona::" % M, 1)
open(path, "w").write(s)
print("fortree: patched")
