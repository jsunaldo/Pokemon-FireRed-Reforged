#!/usr/bin/env python3
"""hoenn_virtual.py - writes the Hoenn entries (region: hoenn) of virtual_warps.json, the warp-driving scripts the BFS cannot read
from map data (v3-hoenn-reach). Python 3.9.  Run: python3 tools_hns/reach/hoenn_virtual.py (idempotent)."""
import json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
VW = HERE / "virtual_warps.json"


def mj(n):
    return json.loads((ROOT / "data/maps" / n / "map.json").read_text())


def v(name, sm, sx, sy, dm, dx, dy, covers=None, consume=False):
    e = {"region": "hoenn", "name": name, "src_map": sm, "src_x": sx, "src_y": sy, "dst_map": dm, "dst_x": dx, "dst_y": dy}
    if covers:
        e["covers"] = covers
    if consume:
        e["consume"] = True
    return e


def petalburg():
    """Gym door signs: PetalburgCity_Gym_EventScript_*RoomDoor = setvar VAR_0x8008 x / VAR_0x8009 y then warpdoor (the doors open once the
    room's trainers are beaten; all eight are opened by the Set*RoomDoorMetatiles patch in puzzle_patches.json)."""
    text = (ROOT / "data/maps/PetalburgCity_Gym/scripts.inc").read_text()
    m = mj("PetalburgCity_Gym")
    out = []
    for b in m["bg_events"]:
        s = b.get("script") or ""
        if not s.endswith("RoomDoor"):
            continue
        mm = re.search(re.escape(s) + r"::\n((?:[ \t]+.*\n)*)", text)
        x8 = int(re.search(r"VAR_0x8008, (\d+)", mm.group(1)).group(1))
        y8 = int(re.search(r"VAR_0x8009, (\d+)", mm.group(1)).group(1))
        wi = [i for i, w in enumerate(m["warp_events"]) if (w["x"], w["y"]) == (b["x"], b["y"])]
        out.append(v("PetalburgGymDoor_%d_%d" % (b["x"], b["y"]), "PetalburgCity_Gym", b["x"], b["y"] + 1, "PetalburgCity_Gym", x8, y8,
                     covers=["PetalburgCity_Gym", wi[0]] if wi else None))
    return out


def build():
    out = [
        # Mossdeep Steven's house: Steven flies the player to Sootopolis (data/scripts/hoenn_cast.inc, StevenFly)
        v("StevenFlight", "MossdeepCity_StevensHouse", 5, 6, "SootopolisCity", 43, 32),
        # cable car (data/scripts/hoenn_reach.inc): the attendant, both stations
        v("CableCarUp", "Route112_CableCarStation", 6, 7, "MtChimney_CableCarStation", 6, 7),
        v("CableCarDown", "MtChimney_CableCarStation", 6, 7, "Route112_CableCarStation", 6, 7),
        # Trick House entrance door sign (5,1) read from (5,2) (data/maps/Route110_TrickHouseEntrance/scripts.inc)
        # (v3-trick-house: the sign warps to puzzle LEVEL+1 once the Hoenn badge count allows it; every puzzle is reachable in the full run)
        *[v("TrickHouseDoor" if i == 1 else "TrickHouseDoor%d" % i, "Route110_TrickHouseEntrance", 5, 2, "Route110_TrickHousePuzzle%d" % i, 0, 21,
            covers=["Route110_TrickHouseEntrance", 2]) for i in range(1, 9) if (ROOT / ("data/maps/Route110_TrickHousePuzzle%d/map.json" % i)).exists()],
        # Shoal Cave exit: coord trigger on the (20,30) tile (plain tile, its warp event cannot fire)
        v("ShoalCaveExit", "ShoalCave_LowTideEntranceRoom", 20, 30, "Route125", 22, 19, covers=["ShoalCave_LowTideEntranceRoom", 0], consume=True),
    ]
    # Sootopolis gym 1F: stepping on a cracked ice tile again breaks it and drops the player to B1F at the same x,y (warphole in
    # SootopolisCity_Gym_1F_EventScript_FallThroughIce).  One representative ice tile per ice room (A rows 17-19, B 12-14, C 6-9).
    for nm, (x, y) in (("IceFallA", (8, 18)), ("IceFallB", (8, 13)), ("IceFallC", (8, 8))):
        out.append(v("Sootopolis" + nm, "SootopolisCity_Gym_1F", x, y, "SootopolisCity_Gym_B1F", x, y))
    out += petalburg()
    return out


def main():
    d = json.loads(VW.read_text())
    keep = [e for e in d["warps"] if e.get("region") != "hoenn"]
    d["warps"] = keep + build()
    VW.write_text(json.dumps(d, indent=1) + "\n")
    print("virtual warps (hoenn):", len(d["warps"]) - len(keep))


main()
