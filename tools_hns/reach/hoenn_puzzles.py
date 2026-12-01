#!/usr/bin/env python3
"""hoenn_puzzles.py - writes the Hoenn entries of puzzle_patches.json (v3-hoenn-reach). Python 3.9.

Reads the real `setmetatile` lines of the Hoenn gym / League scripts, so the patch is exactly the state the game script builds:
  PetalburgCity_Gym      every Set*RoomDoorMetatiles label  (all eight door pairs unlocked)
  EverGrandeCity_*Room   *_SetExitDoorOpen                 (the exit door of Sidney / Phoebe / Glacia / Drake / Steven's room)
  MauvilleCity_Gym       scenario "alt": MauvilleCity_Gym_EventScript_SetAltBarriers (the laser barriers have two states; the floor
                         switches toggle between default and alt at will, so reach is the union of both)
Run: python3 tools_hns/reach/hoenn_puzzles.py   (idempotent)"""
import json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PP = HERE / "puzzle_patches.json"

SPEC = {
    "PetalburgCity_Gym": [r"PetalburgCity_Gym_EventScript_Set\w+RoomDoorMetatiles"],
    "EverGrandeCity_SidneysRoom": [r"\w+_EventScript_SetExitDoorOpen"],
    "EverGrandeCity_PhoebesRoom": [r"\w+_EventScript_SetExitDoorOpen"],
    "EverGrandeCity_GlaciasRoom": [r"\w+_EventScript_SetExitDoorOpen"],
    "EverGrandeCity_DrakesRoom": [r"\w+_EventScript_SetExitDoorOpen"],
    "EverGrandeCity_ChampionsRoom": [r"\w+_EventScript_SetExitDoorOpen"],
    "MeteorFalls_1F_1R": [r"\w+_EventScript_OpenStevensCave"],
    "Route110_TrickHousePuzzle1": [r"\w+_EventScript_OpenDoor"],
    # Sootopolis gym: all three ice-stair pairs open once every ice tile of the room below is cracked (ice-room solvability: hoenn_gates.py / icepath.py)
    "SootopolisCity_Gym_1F": [r"SootopolisCity_Gym_1F_EventScript_(CheckSetStairMetatiles|OpenFirstAndSecondStairs|OpenFirstStairs)"],
}
SCENARIOS = {"MauvilleCity_Gym": {"alt": [r"MauvilleCity_Gym_EventScript_SetAltBarriers"]}}


def blocks(mapname, pats):
    text = (ROOT / "data/maps" / mapname / "scripts.inc").read_text()
    out = []
    for m in re.finditer(r"^(\w+)::\n((?:[ \t]+.*\n|\n)*)", text, re.M):
        if any(re.fullmatch(p, m.group(1)) for p in pats):
            for l in m.group(2).splitlines():
                mm = re.match(r"\s*setmetatile\s+(\d+),\s*(\d+),\s*(\d+),\s*(TRUE|FALSE)", l)
                if mm:
                    out.append([int(mm.group(1)), int(mm.group(2)), int(mm.group(3)), 1 if mm.group(4) == "TRUE" else 0])
    return out


def new_mauville_open():
    """New Mauville laser barriers: a blue button opens the blue barriers and shuts the green ones (and vice versa), so the room-to-room route needs
    the buttons in order.  Both colours' OPEN form (hidden top / bottom + the two floor rows: ids 834-837) is applied at once: reach assuming the
    barrier puzzle is solvable, which it is in Emerald (same layout and scripts)."""
    out = []
    for lab in ("NewMauville_Inside_EventScript_SetBarrierStateBlueButton", "NewMauville_Inside_EventScript_SetBarrierStateGreenButton"):
        out += [t for t in blocks("NewMauville_Inside", [lab]) if t[2] in (834, 835, 836, 837)]
    return out


def main():
    d = json.loads(PP.read_text())
    for name, pats in SPEC.items():
        s = blocks(name, pats)
        assert s, name
        d["maps"].setdefault(name, {})["set"] = s
    d["scenarios"] = {}
    d["scenarios"]["NewMauville_Inside"] = {"open": {"set": new_mauville_open()}}
    for name, sc in SCENARIOS.items():
        for sname, pats in sc.items():
            s = blocks(name, pats)
            assert s, (name, sname)
            d["scenarios"].setdefault(name, {})[sname] = {"set": s}
    PP.write_text(json.dumps(d, indent=1) + "\n")
    print("wrote", [k for k in SPEC], list(SCENARIOS))


main()
