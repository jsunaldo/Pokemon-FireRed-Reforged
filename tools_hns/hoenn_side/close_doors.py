#!/usr/bin/env python3
"""close_doors.py - replace every warp into HoennOutOfRegionStub with an in-world "closed" message (v3). Python 3.9.

For each warp event whose dest is MAP_HOENN_OUT_OF_REGION_STUB the warp is REMOVED and a coord event (trigger) is put on the
same tile: it shows a short message and walks the player back out (Hoenn_Closed_PushBack in data/scripts/hoenn_closed.inc).
Other maps' dest_warp_id values that pointed into a map whose warps were removed are renumbered.

    python3 tools_hns/hoenn_side/close_doors.py [--include-reserved] [--dry-run]

Reserved maps (owned by the v3-hoenn-cast branch) are skipped unless --include-reserved:
CaveOfOrigin_Entrance (Sootopolis), LilycoveCity_ContestLobby (Contest Hall lobby).
"""
import glob, json, os, sys

FR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STUB = "MAP_HOENN_OUT_OF_REGION_STUB"
RESERVED = {"CaveOfOrigin_Entrance", "LilycoveCity_ContestLobby"}

# (map, x, y) -> closed-door script
S = {}
def add(script, *spots):
    for m, x, y in spots:
        S[(m, x, y)] = script

PCS = ["DewfordTown", "EverGrandeCity", "FallarborTown", "FortreeCity", "LavaridgeTown", "LilycoveCity", "MauvilleCity",
       "MossdeepCity", "OldaleTown", "PacifidlogTown", "PetalburgCity", "RustboroCity", "SlateportCity", "SootopolisCity",
       "VerdanturfTown"]
add("Hoenn_Closed_UnionRoom", *[(c + "_PokemonCenter_2F", 5, 1) for c in PCS], ("EverGrandeCity_PokemonLeague_2F", 5, 1))
add("Hoenn_Closed_TradeRoom", *[(c + "_PokemonCenter_2F", 9, 1) for c in PCS], ("EverGrandeCity_PokemonLeague_2F", 9, 1))
add("Hoenn_Closed_BattleTent", ("FallarborTown", 8, 7), ("SlateportCity", 10, 12), ("VerdanturfTown", 3, 7))
add("Hoenn_Closed_TrainerHill", ("Route111", 31, 113))
add("Hoenn_Closed_MagmaHideout", ("JaggedPass", 16, 18))
add("Hoenn_Closed_AquaHideout", ("LilycoveCity", 70, 5))
add("Hoenn_Closed_ContestHall", ("LilycoveCity_ContestLobby", 9, 1), ("LilycoveCity_ContestLobby", 21, 1))
add("Hoenn_Closed_CaveOfOrigin", ("CaveOfOrigin_Entrance", 9, 5))
add("Hoenn_Closed_AlteringCave", ("Route103", 45, 6))
add("Hoenn_Closed_IslandCave", ("Route105", 9, 20))
# the hull tile (29,6) never runs a coord event (no step is registered on it), so the blocker sits on the water row in front of it
add("Hoenn_Closed_AbandonedShip", ("Route108", 28, 7), ("Route108", 29, 7), ("Route108", 30, 7))
add("Hoenn_Closed_DesertRuins", ("Route111", 29, 87))
add("Hoenn_Closed_MirageTower", ("Route111", 19, 58))
add("Hoenn_Closed_TerraCave", ("Route113", 41, 12), ("Route113", 88, 5), ("Route114", 6, 46), ("Route114", 7, 4), ("Route115", 21, 6),
    ("Route115", 36, 10), ("Route116", 59, 13), ("Route116", 79, 6), ("Route118", 42, 6), ("Route118", 9, 6))
add("Hoenn_Closed_AncientTomb", ("Route120", 7, 55))
add("Hoenn_Closed_ScorchedSlab", ("Route120", 19, 23))
add("Hoenn_Closed_SkyPillar", ("Route131", 36, 6))


def pc2f_to_attendants(maps):
    """The Pokemon Center 2F link doors (5,1) and (9,1) sit behind a full-width counter, so a player can never step on them. Stand a
    cable-club attendant at the counter tiles (6,2) / (10,2) (the Kanto PC 2F positions) instead: she tells the player the room is closed."""
    for mid, (f, m) in maps.items():
        keep, moved = [], False
        for c in m.get("coord_events") or []:
            if c["script"] in ("Hoenn_Closed_UnionRoom", "Hoenn_Closed_TradeRoom"):
                m.setdefault("object_events", []).append({
                    "graphics_id": "OBJ_EVENT_GFX_CABLE_CLUB_RECEPTIONIST", "x": c["x"] + 1, "y": c["y"] + 1, "elevation": 3,
                    "movement_type": "MOVEMENT_TYPE_FACE_DOWN", "movement_range_x": 0, "movement_range_y": 0,
                    "trainer_type": "TRAINER_TYPE_NONE", "trainer_sight_or_berry_tree_id": "0",
                    "script": c["script"] + "_Npc", "flag": "0", "type": "object"})
                moved = True
            else:
                keep.append(c)
        if moved:
            m["coord_events"] = keep
            print("attendants", m["name"])
            open(f, "w").write(json.dumps(m, indent=2, ensure_ascii=False) + "\n")


# Door / cliff tiles the player can never stand on (collision 1): a coord event there never fires, so they get a sign (A to read) instead.
WALL = {("SlateportCity", 10, 12), ("VerdanturfTown", 3, 7), ("FallarborTown", 8, 7), ("Route103", 45, 6),
        ("Route113", 41, 12), ("Route113", 88, 5), ("Route114", 6, 46), ("Route114", 7, 4), ("Route115", 21, 6), ("Route115", 36, 10),
        ("Route116", 59, 13), ("Route116", 79, 6), ("Route118", 42, 6), ("Route118", 9, 6)}


def wall_doors_to_signs(maps):
    for mid, (f, m) in maps.items():
        keep, moved = [], False
        for c in m.get("coord_events") or []:
            if (m["name"], c["x"], c["y"]) in WALL and c["script"].startswith("Hoenn_Closed_") and not c["script"].endswith("_Npc"):
                m.setdefault("bg_events", []).append({"type": "sign", "x": c["x"], "y": c["y"], "elevation": 0,
                                                      "player_facing_dir": "BG_EVENT_PLAYER_FACING_ANY", "script": c["script"] + "_Sign"})
                moved = True
            else:
                keep.append(c)
        if moved:
            m["coord_events"] = keep
            print("signs", m["name"])
            open(f, "w").write(json.dumps(m, indent=2, ensure_ascii=False) + "\n")


def main():
    inc_res = "--include-reserved" in sys.argv
    dry = "--dry-run" in sys.argv
    maps = {}
    for f in glob.glob(os.path.join(FR, "data/maps/*/map.json")):
        m = json.load(open(f))
        maps[m["id"]] = (f, m)
    remap = {}          # map id -> {old warp index: new index}
    changed = set()
    for mid, (f, m) in maps.items():
        name = m["name"]
        if name in RESERVED and not inc_res:
            continue
        ws = m.get("warp_events") or []
        if not any(w["dest_map"] == STUB for w in ws):
            continue
        keep, mp, new = [], {}, []
        for i, w in enumerate(ws):
            if w["dest_map"] == STUB:
                sc = S.get((name, w["x"], w["y"]))
                if not sc:
                    sys.exit("no closed script for %s %d,%d" % (name, w["x"], w["y"]))
                new.append({"type": "trigger", "x": w["x"], "y": w["y"], "elevation": 0, "var": "VAR_TEMP_F", "var_value": "0", "script": sc})   # var 0 would run the script immediately (no lock)
            else:
                mp[i] = len(keep)
                keep.append(w)
        m["warp_events"] = keep
        m.setdefault("coord_events", []).extend(new)
        remap[mid] = mp
        changed.add(mid)
    for mid, (f, m) in maps.items():
        hit = False
        for w in m.get("warp_events") or []:
            r = remap.get(w["dest_map"])
            if r is not None:
                old = int(w["dest_warp_id"])
                if old not in r:
                    sys.exit("%s warp into removed warp %s:%d" % (m["name"], w["dest_map"], old))
                if r[old] != old:
                    w["dest_warp_id"] = str(r[old]); hit = True
        if hit:
            changed.add(mid)
    for mid in sorted(changed):
        f, m = maps[mid]
        print("edit", m["name"])
        if not dry:
            open(f, "w").write(json.dumps(m, indent=2, ensure_ascii=False) + "\n")
    if not dry:
        pc2f_to_attendants(maps)
        wall_doors_to_signs(maps)


main()
