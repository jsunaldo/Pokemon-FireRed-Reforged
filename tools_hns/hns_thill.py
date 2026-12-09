#!/usr/bin/env python3
"""Port Heart & Soul's Trainer Hill (courtyard + entrance + 1F-4F + roof + elevator) into the FireRed worktree.  v3 Trainer Hill job.

Follows the Johto interiors pipeline (hns_interiors.py): HnS tilesets are converted with hns_port_tilesets.py, layouts are copied
verbatim (HnS and FR share tile/metatile/palette geometry), warps are rewritten to FR indices.  Trainers, NPCs, signs and scripts are
NOT ported from HnS (HnS spawns the hill trainers from Emerald's e-Reader trainer_hill.c); thill_gen.py adds them.

  * map group gMapGroup_JohtoTrainerHill (9 maps; src checks name a member map)
  * 3 Battle Tent warps in the courtyard point at Hoenn lobbies that do not exist here -> dropped (recorded in thill_port_report.json)
  * Route 40 gets back its HnS `up` connection (offset -2) to the courtyard
Env: HOENN_FR defaults to this worktree.  Idempotent.   Usage: python3 tools_hns/hns_thill.py
"""
import json, os, struct, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WT = HERE.parent
os.environ["HOENN_FR"] = str(WT)
sys.path.insert(0, str(HERE))
import hns_port_tilesets as H
import hns_batch as B

H.REG = HERE / "hns_tilesets.json"          # the tracked registry (the shared tools_legacy/v3 copy is stale)
FR, HNS = H.FR, H.HNS
GROUP = "gMapGroup_JohtoTrainerHill"
MAPS = ["TrainerHill_Courtyard", "TrainerHill_Entrance", "TrainerHill_1F", "TrainerHill_2F", "TrainerHill_3F", "TrainerHill_4F",
        "TrainerHill_Roof", "TrainerHill_Elevator"]
# HnS layout / music -> ours.  HnS music (Platinum fight area, HG Pokeathlon) is not in this build -> existing tracks.
LAYOUT_RENAME = {"LAYOUT_BATTLE_ELEVATOR": ("LAYOUT_TRAINER_HILL_ELEVATOR", "TrainerHill_Elevator", "TrainerHill_Elevator_Layout")}
MUSIC = {"TrainerHill_Courtyard": "MUS_HG_ROUTE38"}      # Route 40's own track; indoors: Seven Island's Trainer Tower track
# pokefirered draws a garbage tile (0x3014) on BG3 under every NORMAL-layer metatile and relies on the bottom layer being opaque.  The HnS
# elevator border is metatile 0 of BuildingFrontier (fully transparent, NORMAL) -> the garbage tile showed as a magenta field around the room.
# Metatile 856 of the BattleFrontier secondary is fully transparent with layer type COVERED (no garbage layer): a clean black border.
BORDER_FIX = {"TrainerHill_Elevator": 856}
INDOOR_MUSIC = "MUS_TRAINER_TOWER"
MAPSEC = "MAPSEC_ROUTE_40"                                # Johto section (Route 40); a new section would need region-map art/layout
TENT_DEST = ("MAP_FALLARBOR_TOWN_BATTLE_TENT_LOBBY", "MAP_VERDANTURF_TOWN_BATTLE_TENT_LOBBY", "MAP_SLATEPORT_CITY_BATTLE_TENT_LOBBY")


def main():
    J = {n: json.loads((HNS / "data/maps" / n / "map.json").read_text()) for n in MAPS}
    layouts = {l["id"]: l for l in json.loads((HNS / "data/layouts/layouts.json").read_text())["layouts"] if "id" in l}
    tsets = B.hns_tilesets(HNS)
    need = {}
    for n in MAPS:
        l = layouts[J[n]["layout"]]
        for s in (l["primary_tileset"], l["secondary_tileset"]):
            t = tsets[s]
            need[s] = "%s/%s" % (t["kind"], t["dir"])
            H.PAL_PATHS[(t["kind"], t["dir"])] = t["pal_paths"]
    reg = json.loads(H.REG.read_text())
    srcobj = H.Source(HNS)
    report = {"tilesets": {}, "dropped_warps": [], "maps": {}}
    for sym, spec in sorted(need.items()):
        if spec in reg and not os.environ.get("RECONVERT"):
            continue
        kind, name = spec.split("/")
        conv = H.convert(srcobj, kind, name, False)
        i = conv["info"]
        if kind == "secondary" and i["metatiles"] > 384:
            # a map block holds a 10-bit metatile id (secondary = 640..1023), so metatiles past index 383 can never be placed
            # (HnS trainer_hill ships 486 entries); keep the 384 reachable ones.  NO tile pruning here: primary metatiles
            # (building_Trainerhill) reference secondary tile numbers directly, so the tile sheet must keep its numbering.
            i["metatiles_truncated_from"] = i["metatiles"]
            conv["metatiles"], conv["attrs"], i["metatiles"] = conv["metatiles"][:384], conv["attrs"][:384], 384
            i["limit_ok"] = i["tiles_in"] <= 384
            i["tiles_out"] = i["tiles_in"]
        if not i["limit_ok"]:
            conv = H.convert(srcobj, kind, name, True)
            i = conv["info"]
        assert i["limit_ok"] or (kind == "secondary" and i.get("tiles_out", i["tiles_in"]) <= 384 and i["metatiles"] <= 384), spec
        H.write(kind, name, conv)
        reg[spec] = {"kind": kind, "dir": name, "sym": "".join(w.capitalize() for w in name.split("_")), "hns_sym": sym, "info": i}
        report["tilesets"][spec] = {"tiles_in": i["tiles_in"], "tiles_out": i.get("tiles_out"), "metatiles": i["metatiles"],
                                    "pal>12": i["palette_above_12_original"], "relocated": i["palette_relocated"],
                                    "merged": i["palette_merged_into_nearest"]}
        print("tileset", spec, report["tilesets"][spec])
    syms = [v["sym"] for v in reg.values()]
    assert len(syms) == len(set(syms)), "tileset symbol clash"
    H.REG.write_text(json.dumps(reg, indent=1))
    H.headers(list(reg.values()))
    ts_sym = {s: "gTileset_Hns" + reg[spec]["sym"] for s, spec in need.items()}

    # ---- layouts + maps
    lp = FR / "data/layouts/layouts.json"
    L = json.loads(lp.read_text())
    lay_out = {}
    ids = {J[n]["id"]: n for n in MAPS}
    remap = {}
    for n in MAPS:                                       # HnS warp idx -> FR warp idx (tent warps dropped)
        k, r = 0, {}
        for idx, w in enumerate(J[n]["warp_events"]):
            if w["dest_map"] in TENT_DEST:
                continue
            r[idx] = k
            k += 1
        remap[n] = r
    for n in MAPS:
        j = J[n]
        l = layouts[j["layout"]]
        lid, ldir, lname = LAYOUT_RENAME.get(l["id"], (l["id"], Path(l["blockdata_filepath"]).parent.name, l["name"]))
        d = FR / "data/layouts" / ldir
        d.mkdir(parents=True, exist_ok=True)
        (d / "map.bin").write_bytes((HNS / l["blockdata_filepath"]).read_bytes())
        (d / "border.bin").write_bytes((HNS / l["border_filepath"]).read_bytes())
        if n in BORDER_FIX:
            (d / "border.bin").write_bytes(struct.pack("<4H", *([BORDER_FIX[n]] * 4)))
        assert (l["width"] + 15) * (l["height"] + 14) <= 0x2800
        lay_out[lid] = {"id": lid, "name": lname, "width": l["width"], "height": l["height"], "border_width": 2, "border_height": 2,
                        "primary_tileset": ts_sym[l["primary_tileset"]], "secondary_tileset": ts_sym[l["secondary_tileset"]],
                        "border_filepath": "data/layouts/%s/border.bin" % ldir, "blockdata_filepath": "data/layouts/%s/map.bin" % ldir}
        warps = []
        for idx, w in enumerate(j["warp_events"]):
            if w["dest_map"] in TENT_DEST:
                report["dropped_warps"].append({"map": n, "hns_index": idx, "x": w["x"], "y": w["y"], "hns_dest": w["dest_map"]})
                continue
            dn = ids[w["dest_map"]]
            warps.append({"x": w["x"], "y": w["y"], "elevation": w["elevation"], "dest_map": w["dest_map"],
                          "dest_warp_id": str(remap[dn][int(w["dest_warp_id"])])})
        m = {"id": j["id"], "name": n, "layout": lid, "music": MUSIC.get(n, INDOOR_MUSIC), "region_map_section": MAPSEC,
             "requires_flash": False, "weather": "WEATHER_NONE", "map_type": j["map_type"], "allow_cycling": j["allow_cycling"],
             "allow_escaping": j["allow_escaping"], "allow_running": j["allow_running"], "show_map_name": n == "TrainerHill_Courtyard",
             "floor_number": 0, "battle_scene": j["battle_scene"]}
        if n == "TrainerHill_Courtyard":
            m["connections"] = [{"map": "MAP_ROUTE40", "offset": 2, "direction": "down"}]
        m.update({"object_events": [], "bg_events": [], "coord_events": [], "warp_events": warps})
        mp = FR / "data/maps" / n
        mp.mkdir(parents=True, exist_ok=True)
        old = mp / "map.json"
        if old.exists():                                  # keep generator-owned events on re-run
            o = json.loads(old.read_text())
            for k in ("object_events", "bg_events", "coord_events"):
                m[k] = o.get(k, [])
        old.write_text(json.dumps(m, indent=2) + "\n")
        if not (mp / "scripts.inc").exists():
            (mp / "scripts.inc").write_text("%s_MapScripts::\n\t.byte 0\n" % n)
        report["maps"][n] = {"size": [l["width"], l["height"]], "hns_music": j["music"], "music": m["music"],
                             "hns_mapsec": j["region_map_section"], "mapsec": MAPSEC, "layout": lid}
    L["layouts"] = [x for x in L["layouts"] if x.get("id") not in lay_out] + list(lay_out.values())
    lp.write_text(json.dumps(L, indent=2) + "\n")

    # ---- group + connections + includes
    gp = FR / "data/maps/map_groups.json"
    G = json.loads(gp.read_text())
    if GROUP not in G["group_order"]:
        G["group_order"].append(GROUP)
    G[GROUP] = MAPS
    if "TrainerHill_Courtyard" not in G["connections_include_order"]:
        G["connections_include_order"].append("TrainerHill_Courtyard")
    gp.write_text(json.dumps(G, indent=2) + "\n")
    (FR / "data/maps/trainer_hill_map_scripts.inc").write_text("".join('\t.include "data/maps/%s/scripts.inc"\n' % n for n in MAPS))
    es = FR / "data/event_scripts.s"
    t = es.read_text()
    line = '\t.include "data/maps/trainer_hill_map_scripts.inc"\n'
    if line not in t:
        anchor = '\t.include "data/maps/johto_safari_map_scripts.inc"\n'
        assert anchor in t
        es.write_text(t.replace(anchor, anchor + line, 1))

    # ---- Route 40: restore the HnS `up` connection
    rp = FR / "data/maps/Route40/map.json"
    r = json.loads(rp.read_text())
    conns = [c for c in r.get("connections", []) if c["map"] != "MAP_TRAINER_HILL_COURTYARD"]
    hc = next(c for c in json.loads((HNS / "data/maps/Route40/map.json").read_text())["connections"] if c["map"] == "MAP_TRAINER_HILL_COURTYARD")
    conns.append({"map": "MAP_TRAINER_HILL_COURTYARD", "offset": hc["offset"], "direction": hc["direction"]})
    r["connections"] = conns
    rp.write_text(json.dumps(r, indent=2) + "\n")
    (HERE / "thill_port_report.json").write_text(json.dumps(report, indent=1))
    print("ported", len(MAPS), "maps; dropped tent warps:", len(report["dropped_warps"]))


if __name__ == "__main__":
    main()
