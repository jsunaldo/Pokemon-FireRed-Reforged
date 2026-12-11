"""Raikou move, wiring: Lake of Rage cave mouth warp, Storm Cave 1F/2F map files, plateau exit, Route 43 warp removal,
AARON removal, wild table, item flag. Idempotent. Run from tools_hns/beasts AFTER build_raikou_cave.py / build_raikou_lake.py."""
import sys; sys.path.insert(0, ".")
import json, re
import lib
ROOT = lib.ROOT
C1, C2 = "Route43_StormCave_1F", "Route43_StormCave_2F"
M1, M2 = "MAP_ROUTE43_STORM_CAVE_1F", "MAP_ROUTE43_STORM_CAVE_2F"
LAKE_DOOR = (40, 1)
ITEM_XY = (18, 8)          # 2F item ball (floor in the top room)


def jload(p):
    return json.loads((ROOT / p).read_text())


def jsave(p, d):
    (ROOT / p).write_text(json.dumps(d, indent=2) + "\n")


def warp(x, y, dest, wid):
    return {"x": x, "y": y, "elevation": 0, "dest_map": dest, "dest_warp_id": str(wid)}


def lake():
    p = "data/maps/LakeOfRage/map.json"
    d = jload(p)
    d["object_events"] = [o for o in d["object_events"] if o.get("script") != "LakeOfRage_EventScript_Aaron"]
    d["warp_events"] = [w for w in d["warp_events"] if w["dest_map"] != M1] + [warp(LAKE_DOOR[0], LAKE_DOOR[1], M1, 0)]
    jsave(p, d)
    sp = ROOT / "data/maps/LakeOfRage/scripts.inc"
    s = sp.read_text()
    s = re.sub(r"LakeOfRage_EventScript_Aaron::\n.*?\tend\n\n", "", s, flags=re.S)
    s = re.sub(r"LakeOfRage_Text_CooltrainermAaron(Seen|Beaten|After):\n(\t\.string[^\n]*\n)+\n?", "", s)
    sp.write_text(s)
    return len(d["warp_events"]) - 1


def route43():
    p = "data/maps/Route43/map.json"
    d = jload(p)
    d["warp_events"] = [w for w in d["warp_events"] if w["dest_map"] != "MAP_ROUTE43_STORM_PLATEAU"]
    jsave(p, d)


def plateau():
    p = "data/maps/Route43_StormPlateau/map.json"
    d = jload(p)
    d["warp_events"][0]["dest_map"] = M2
    d["warp_events"][0]["dest_warp_id"] = "1"
    jsave(p, d)


def caves():
    w1 = [warp(6, 24, "MAP_LAKE_OF_RAGE", 2), warp(20, 3, M2, 0)]
    w2 = [warp(8, 20, M1, 1), warp(16, 6, "MAP_ROUTE43_STORM_PLATEAU", 0)]
    obj = [{"graphics_id": "OBJ_EVENT_GFX_ITEM_BALL", "x": ITEM_XY[0], "y": ITEM_XY[1], "elevation": 3, "movement_type": "MOVEMENT_TYPE_FACE_DOWN",
            "movement_range_x": 0, "movement_range_y": 0, "trainer_type": "TRAINER_TYPE_NONE", "trainer_sight_or_berry_tree_id": "0",
            "script": "JohtoItem_Find_Elixir", "flag": "FLAG_JITEM_ROUTE43_STORM_CAVE_2F_01"}]
    for name, lid, warps, objs in ((C1, "LAYOUT_ROUTE43_STORM_CAVE_1F", w1, []), (C2, "LAYOUT_ROUTE43_STORM_CAVE_2F", w2, obj)):
        lib.write_map_json(name, lid, "MUS_HG_UNION_CAVE", "MAPSEC_ROUTE_43", weather="WEATHER_NONE", map_type="MAP_TYPE_UNDERGROUND",
                           objects=objs, warps=warps)
        mp = ROOT / "data/maps" / name / "map.json"
        mj = json.loads(mp.read_text())
        mj["id"] = mj["id"].replace("1_F", "1F").replace("2_F", "2F")
        mp.write_text(json.dumps(mj, indent=2) + "\n")
        d = ROOT / "data/maps" / name
        (d / "scripts.inc").write_text(f"{name}_MapScripts::\n\t.byte 0\n")
        (d / "text.inc").write_text("@ no text\n")
        lib.add_to_group(name)
    lib.add_includes([C1, C2])


def flag():
    p = ROOT / "include/constants/flags.h"
    s = p.read_text()
    if "FLAG_JITEM_ROUTE43_STORM_CAVE_2F_01" not in s:
        anchor = "#define FLAG_JHID_ROUTE43_STORM_PLATEAU_02           FLAG_EXT_GENERAL(995)  // hidden, pocket\n"
        s = s.replace(anchor, anchor + "#define FLAG_JITEM_ROUTE43_STORM_CAVE_2F_01         FLAG_EXT_GENERAL(996)  // ELIXIR, Storm Cave 2F\n")
        p.write_text(s)


def wild():
    p = "src/data/wild_encounters.json"
    d = jload(p)
    grp = [g for g in d["wild_encounter_groups"] if g["label"] == "gWildMonHeaders"][0]
    mons = lambda *a: {"encounter_rate": 5, "mons": [{"min_level": lo, "max_level": hi, "species": sp} for sp, lo, hi in a]}
    t1 = mons(("SPECIES_ZUBAT", 22, 24), ("SPECIES_GEODUDE", 22, 24), ("SPECIES_MACHOP", 23, 25), ("SPECIES_ZUBAT", 22, 24),
              ("SPECIES_GEODUDE", 23, 25), ("SPECIES_ONIX", 24, 26), ("SPECIES_MACHOP", 22, 24), ("SPECIES_ZUBAT", 23, 25),
              ("SPECIES_GOLBAT", 25, 26), ("SPECIES_GRAVELER", 25, 26), ("SPECIES_ONIX", 24, 26), ("SPECIES_GOLBAT", 25, 27))
    t2 = mons(("SPECIES_ZUBAT", 23, 25), ("SPECIES_GEODUDE", 24, 26), ("SPECIES_MACHOP", 24, 26), ("SPECIES_GOLBAT", 25, 27),
              ("SPECIES_GRAVELER", 25, 27), ("SPECIES_ONIX", 25, 27), ("SPECIES_MACHOP", 24, 26), ("SPECIES_ZUBAT", 24, 26),
              ("SPECIES_GOLBAT", 26, 27), ("SPECIES_GRAVELER", 26, 28), ("SPECIES_MACHOKE", 26, 28), ("SPECIES_GOLBAT", 26, 28))
    have = {e["map"] for e in grp["encounters"]}
    idx = [i for i, e in enumerate(grp["encounters"]) if e["map"] == "MAP_ROUTE43_STORM_PLATEAU"][0]
    new = []
    for mp, lab, t in ((M1, "gHnsRoute43_StormCave_1F", t1), (M2, "gHnsRoute43_StormCave_2F", t2)):
        if mp not in have:
            new.append({"map": mp, "base_label": lab, "land_mons": t})
    grp["encounters"][idx + 1:idx + 1] = new
    jsave(p, d)


def wildcheck():
    p = ROOT / "tools_hns/check_wild_legacy.py"
    s = p.read_text()
    if "ROUTE43_STORM_CAVE_1F" not in s:
        s = s.replace('    "ROUTE43_STORM_PLATEAU": "HnS-only plateau (no Crystal Legacy map)",\n',
                      '    "ROUTE43_STORM_PLATEAU": "HnS-only plateau (no Crystal Legacy map)",\n'
                      '    "ROUTE43_STORM_CAVE_1F": "v3-only climb cave from Lake of Rage up to Raikou\'s plateau (no Crystal Legacy map; Johto cave species, Gen 1-2 only)",\n'
                      '    "ROUTE43_STORM_CAVE_2F": "v3-only climb cave from Lake of Rage up to Raikou\'s plateau (no Crystal Legacy map; Johto cave species, Gen 1-2 only)",\n')
        p.write_text(s)


if __name__ == "__main__":
    print("lake warp id", lake())
    route43(); plateau(); caves(); flag(); wild(); wildcheck()
    print("ok")
