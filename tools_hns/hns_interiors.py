#!/usr/bin/env python3
"""Batch port of Heart & Soul's Johto interior + dungeon maps into the FireRed worktree.  v3.0 Johto interiors job.

Builds on hns_batch.py (outdoor batch).  Steps:
  1. scope = closure over HnS warp events starting at the 36 outdoor maps (+ dropped-connection Johto maps), skipping Kanto /
     Battle Frontier / dev maps.  Every edge leaving the scope becomes a warp to the single stub map JohtoOutOfRegionStub.
  2. tilesets for every layout converted via hns_port_tilesets (palette 13-15 relocate/merge, prune when over the FR limit).
  3. maps/layouts/scripts/wild tables written like the outdoor batch (plain msgbox NPCs + signs only).
  4. the 36 outdoor maps are rewired: placeholder warps -> real interiors, dropped Johto connections restored.
Env: HOENN_FR = target worktree (default wt-jint).
"""
import json, os, re, sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
os.environ["HOENN_FR"] = os.environ.get("HOENN_FR", str(ROOT / "wt-jint"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hns_batch as B
import hns_port_tilesets as H

FR, HNS, OUT = B.FR, B.HNS, B.OUT
GROUP = "gMapGroup_JohtoHnSInterior"
GROUP2 = "gMapGroup_JohtoHnSInterior2"   # map numbers are s8 in the engine (warp/save data): max 127 per group, so the 181 maps are split
SPLIT = 100
GROUPS = (GROUP, GROUP2)
STUB = "JohtoOutOfRegionStub"
STUB_ID = "MAP_JOHTO_OUT_OF_REGION_STUB"
RENAME = {"RocketHideout_B1F": "MahoganyHideout_B1F", "RocketHideout_B2F": "MahoganyHideout_B2F",
          "RocketHideout_B3F": "MahoganyHideout_B3F"}       # name/ID/layout clash with vanilla FR Rocket Hideout
EXTRA_SEEDS = ["MtSilver_Outside", "OlivineCity_PortOutside", "BellchimeTrail", "RuinsOfAlph_Outside", "IlexForest"]
DENY_PREFIX = ("BattleFrontier", "VictoryRoadKanto", "TradeCenter", "UnionRoom", "ArtisanCave", "SafariZone", "TrainerHill",
               "SSAqua", "WorldHub", "Route22", "Route23", "MtMoon", "CeruleanCave", "Saffron", "Kanto")
DENY_GROUPS = ("gMapGroup_Emerald", "gMapGroup_SpecialArea", "gMapGroup_IndoorPallet", "gMapGroup_IndoorViridian",
               "gMapGroup_IndoorPewter", "gMapGroup_IndoorCerulean", "gMapGroup_IndoorVermilion", "gMapGroup_IndoorLavender",
               "gMapGroup_IndoorCeladon", "gMapGroup_IndoorSaffron", "gMapGroup_IndoorFuchsia", "gMapGroup_IndoorCinnabar",
               "gMapGroup_IndoorIndigo")
# extra HnS sprite -> FR graphics (plain-msgbox NPCs only matter)
SPRITE_MAP = dict(B.SPRITE_MAP)
SPRITE_MAP.update({"NURSE": "NURSE", "CLERK": "CLERK", "SCIENTIST": "SCIENTIST", "GUIDE": "OLD_MAN_1", "MAN": "MAN",
                   "GRANNY": "OLD_WOMAN", "OLD_WOMAN": "OLD_WOMAN", "GIRL": "LITTLE_GIRL", "LITTLE_GIRL": "LITTLE_GIRL",
                   "GAMER": "GAMER" if False else "BOY", "MONSTER": None})
RENAME_ID = {"RocketHideout_B1F": "MAP_MAHOGANY_HIDEOUT_B1F", "RocketHideout_B2F": "MAP_MAHOGANY_HIDEOUT_B2F", "RocketHideout_B3F": "MAP_MAHOGANY_HIDEOUT_B3F"}
FR_NAME = lambda n: RENAME.get(n, n)
# species FR lacks -> nearest FR-legal species (reported in problems)
SPECIES_SUBST = dict(B.SPECIES_SUBST)
SPECIES_SUBST.update({"SPECIES_MISMAGIUS": "SPECIES_MISDREAVUS", "SPECIES_WEAVILE": "SPECIES_SNEASEL", "SPECIES_MAMOSWINE": "SPECIES_PILOSWINE",
                      "SPECIES_ANNIHILAPE": "SPECIES_PRIMEAPE", "SPECIES_MANTYKE": "SPECIES_MANTINE"})


def music(n, j, kind):
    mt = j["map_type"]
    if kind == "center":
        return "MUS_POKE_CENTER"
    if kind == "gym":
        return "MUS_GYM"
    if "RocketHideout" in n:
        return "MUS_ROCKET_HIDEOUT"
    if "IlexForest" in n:
        return "MUS_VIRIDIAN_FOREST"
    if any(k in n for k in ("Tower", "Bellchime")):
        return "MUS_POKE_TOWER"
    if any(k in n for k in ("Ruins", "Whirl", "Dragons", "Mortar", "Tohjo")):
        return "MUS_SEVII_DUNGEON"
    if any(k in n for k in ("IcePath", "Union", "DarkCave", "Slowpoke", "CliffEdge", "Silver")):
        return "MUS_SEVII_CAVE"
    if mt == "MAP_TYPE_UNDERGROUND":
        return "MUS_MT_MOON"
    if mt == "MAP_TYPE_ROUTE" or "NationalPark" in n:
        return "MUS_ROUTE1"
    if "RadioTower" in n or "Underground" in n:
        return "MUS_SILPH"
    return "MUS_PALLET"


def compute_scope(J, ids, grp, outdoor):
    def deny(n):
        return n in outdoor or n.startswith(DENY_PREFIX) or grp[n].startswith(DENY_GROUPS) or grp[n] == "gMapGroup_IndoorKantoRoutes" and not n.startswith("Route26_")
    seen, q, stubs = set(), list(outdoor) + EXTRA_SEEDS, defaultdict(set)
    for s in EXTRA_SEEDS:
        seen.add(s)
    seen |= set(outdoor)
    while q:
        n = q.pop()
        for w in J[n].get("warp_events", []):
            d = ids.get(w["dest_map"])
            if d is None:
                continue
            if d in outdoor or d in seen:
                continue
            if deny(d):
                stubs[d].add(n)
                continue
            seen.add(d)
            q.append(d)
    inn = sorted(seen - set(outdoor))
    return inn, stubs


def main():
    src = HNS
    ids, groups, J = {}, {}, {}
    mg = json.loads((src / "data/maps/map_groups.json").read_text())
    for g in mg["group_order"]:
        for n in mg[g]:
            p = src / "data/maps" / n / "map.json"
            if p.exists():
                j = json.loads(p.read_text())
                J[n] = j
                ids[j["id"]] = n
                groups[j["id"]] = g
    grp = {n: groups[J[n]["id"]] for n in J}
    layouts = {l["id"]: l for l in json.loads((src / "data/layouts/layouts.json").read_text())["layouts"] if "id" in l}
    tsets = B.hns_tilesets(src)
    outdoor = list(B.SCOPE)
    inn, stub_edges = compute_scope(J, ids, grp, set(outdoor))
    scope_ids = {J[n]["id"]: n for n in outdoor + inn}
    in_ids = {J[n]["id"]: n for n in inn}
    print("interiors", len(inn), "stub targets", {k: sorted(v) for k, v in stub_edges.items()})

    # ---- tilesets
    need = {}
    for n in inn:
        l = layouts[J[n]["layout"]]
        for s in (l["primary_tileset"], l["secondary_tileset"]):
            t = tsets[s]
            need[s] = "%s/%s" % (t["kind"], t["dir"])
            H.PAL_PATHS[(t["kind"], t["dir"])] = t["pal_paths"]
    reg = json.loads(H.REG.read_text())
    srcobj = H.Source(src)
    pal_report, prune_report, tile_problems = {}, {}, []
    for sym, spec in sorted(need.items()):
        if spec in reg and "hns_sym" in reg[spec] and not os.environ.get("RECONVERT"):
            continue
        kind, name = spec.split("/")
        conv = H.convert(srcobj, kind, name, False)
        if not conv["info"]["limit_ok"]:
            conv = H.convert(srcobj, kind, name, True)
            prune_report[spec] = {"tiles_in": conv["info"]["tiles_in"], "tiles_out": conv["info"].get("tiles_out")}
        i = conv["info"]
        if not i["limit_ok"] and kind == "secondary":
            ok_tiles = i.get("tiles_out", i["tiles_in"]) <= 384 and i["metatiles"] <= 384
            i["limit_ok"] = ok_tiles
        if not i["limit_ok"]:
            tile_problems.append("%s over limit after prune: tiles %s metatiles %s" % (spec, i.get("tiles_out", i["tiles_in"]), i["metatiles"]))
        H.write(kind, name, conv)
        reg[spec] = {"kind": kind, "dir": name, "sym": "".join(w.capitalize() for w in name.split("_")), "hns_sym": sym, "info": i}
        if i["palette_above_12_original"]:
            pal_report[spec] = {"relocated": i["palette_relocated"], "merged_into_nearest": i["palette_merged_into_nearest"]}
        print("tileset", spec, "tiles", i["tiles_in"], "->", i.get("tiles_out"), "meta", i["metatiles"], "ok", i["limit_ok"],
              "pal>12", i["palette_above_12_original"], "reloc", i["palette_relocated"], "merged", i["palette_merged_into_nearest"])
    syms = [v["sym"] for v in reg.values()]
    assert len(syms) == len(set(syms)), "tileset symbol clash"
    H.REG.write_text(json.dumps(reg, indent=1))
    H.headers(list(reg.values()))
    ts_sym = {s: "gTileset_Hns" + reg[spec]["sym"] for s, spec in need.items()}
    # outdoor-batch tilesets already registered (for layouts shared with outdoor maps)
    for s, t in tsets.items():
        spec = "%s/%s" % (t["kind"], t["dir"])
        if spec in reg and s not in ts_sym:
            ts_sym[s] = "gTileset_Hns" + reg[spec]["sym"]
    (OUT / "interior_tilesets_report.json").write_text(json.dumps({"palette": pal_report, "pruned": prune_report, "problems": tile_problems}, indent=1))
    assert not tile_problems, tile_problems

    # ---- warp index tables (HnS idx -> FR idx).  Outdoor from warps.json; interiors computed here.
    import shutil
    (OUT / "orig").mkdir(exist_ok=True)
    for f in ("warps.json", "dropped_scripts.json"):
        if not (OUT / "orig" / f).exists():
            shutil.copy(OUT / f, OUT / "orig" / f)
    wj = json.loads((OUT / "orig/warps.json").read_text())
    remap = {}
    for n, recs in wj.items():
        remap[n] = {r["index"]: r["fr_index"] for r in recs if "fr_index" in r}
    for n in inn:
        k, r = 0, {}
        for idx, w in enumerate(J[n].get("warp_events", [])):
            if w["dest_map"] == "MAP_WORLD_HUB":
                continue
            r[idx] = k
            k += 1
        remap[n] = r

    # ---- FR vocab
    fr_gfx = B.fr_enum(FR / "include/constants/event_objects.h", "OBJ_EVENT_GFX_")
    fr_mov = B.fr_enum(FR / "include/constants/event_object_movement.h", "MOVEMENT_TYPE_")
    fr_species = B.fr_enum(FR / "include/constants/species.h", "SPECIES_")
    fr_weather = B.fr_enum(FR / "include/constants/weather.h", "WEATHER_")
    fr_scene = B.fr_enum(FR / "include/constants/map_types.h", "MAP_BATTLE_SCENE_")
    fr_mt = B.fr_enum(FR / "include/constants/map_types.h", "MAP_TYPE_")
    fr_groups = json.loads((FR / "data/maps/map_groups.json").read_text())
    taken = {x for g, v in fr_groups.items() if g.startswith("gMapGroup") and g != GROUP for x in v}
    lp = FR / "data/layouts/layouts.json"
    L = json.loads(lp.read_text())
    vanilla_ldirs = {Path(l["blockdata_filepath"]).parent.name for l in L["layouts"] if "blockdata_filepath" in l}
    W = json.loads((src / "src/data/wild_encounters.json").read_text())
    wild_by_map = {}
    for g in W["wild_encounter_groups"]:
        if g["label"] == "gWildMonHeaders":
            for e in g["encounters"]:
                wild_by_map.setdefault(e["map"], []).append(e)
    def id_of(n):
        i = J[n]["id"]
        return RENAME_ID.get(n, i)

    def lay_of(n):
        l = layouts[J[n]["layout"]]
        d = Path(l["blockdata_filepath"]).parent.name
        return ("LAYOUT_" + FR_NAME(n).upper() if n in RENAME else l["id"]), (FR_NAME(n) if n in RENAME else d)

    # stub destination: elevator's DYNAMIC warp becomes Dept Store 1F; everything else leaving scope -> stub
    dept1f = "GoldenrodCity_DepartmentStore_1F"
    elev = "GoldenrodCity_DepartmentStoreElevator"
    elev_back = next(i for i, w in enumerate(J[dept1f]["warp_events"]) if ids.get(w["dest_map"]) == elev)

    dropped, warps_out, wild_day, wild_night = {}, {}, [], []
    sprite_report = {"mapped": {}, "unmapped": {}}
    layouts_out, meta_report, problems, maps_state = {}, {}, [], {}
    stub_users = []

    for n in inn:
        assert FR_NAME(n) not in taken, "name clash: " + n
        j = J[n]
        scripts_src = (src / "data/maps" / n / "scripts.inc").read_text()
        l = layouts[j["layout"]]
        lid, ldir_name = lay_of(n)
        ldir = FR / "data/layouts" / ldir_name
        assert n in RENAME or ldir_name not in vanilla_ldirs or any(x.get("id") == lid and "Hns" in str(x.get("primary_tileset")) for x in L["layouts"]), "layout dir clash " + ldir_name
        ldir.mkdir(parents=True, exist_ok=True)
        (ldir / "map.bin").write_bytes((src / l["blockdata_filepath"]).read_bytes())
        (ldir / "border.bin").write_bytes((src / l["border_filepath"]).read_bytes())
        assert (src / l["border_filepath"]).stat().st_size == 8
        assert (l["width"] + 15) * (l["height"] + 14) <= 0x2800, "map too big for VMap: " + n
        layouts_out[lid] = {
            "id": lid, "name": ("%s_Layout" % FR_NAME(n)) if n in RENAME else l["name"], "width": l["width"], "height": l["height"], "border_width": 2,
            "border_height": 2, "primary_tileset": ts_sym[l["primary_tileset"]], "secondary_tileset": ts_sym[l["secondary_tileset"]],
            "border_filepath": "data/layouts/%s/border.bin" % ldir_name, "blockdata_filepath": "data/layouts/%s/map.bin" % ldir_name}

        kind = B.kind_of(j["id"], groups)
        if "GYM" in j["id"] or n.endswith("Gym") or "Gym" in n:
            kind = "gym"
        if "POKEMON_CENTER" in j["id"] or "Pokecenter" in n or n.endswith("PokemonCenter"):
            kind = "center"
        m = {"id": id_of(n), "name": FR_NAME(n), "layout": lid}
        m["music"] = music(n, j, kind)
        m["region_map_section"] = "MAPSEC_NONE"
        meta_report[n] = {"id": m["id"], "fr_name": FR_NAME(n), "hns_music": j["music"], "hns_mapsec": j["region_map_section"], "fr_music": m["music"],
                          "size": [l["width"], l["height"]], "hns_weather": j["weather"], "hns_map_type": j["map_type"], "layout": lid}
        for k in ("requires_flash", "allow_cycling", "allow_escaping", "allow_running"):
            m[k] = j[k]
        m["map_type"] = j["map_type"] if j["map_type"] in ("MAP_TYPE_" + x[9:] for x in fr_mt) else "MAP_TYPE_INDOOR"
        if m["map_type"] != j["map_type"]:
            problems.append("%s map_type %s -> MAP_TYPE_INDOOR" % (n, j["map_type"]))
        m["show_map_name"] = False
        m["weather"] = j["weather"] if j["weather"] in fr_weather else "WEATHER_NONE"
        if m["weather"] != j["weather"]:
            problems.append("%s weather %s -> WEATHER_NONE" % (n, j["weather"]))
        m["floor_number"] = 0
        m["battle_scene"] = j["battle_scene"] if j["battle_scene"] in fr_scene else ("MAP_BATTLE_SCENE_GYM" if kind == "gym" else "MAP_BATTLE_SCENE_NORMAL")

        d = {"hns_map_id": j["id"], "fr_name": FR_NAME(n), "connections": [], "objects": [], "bg_events": [], "coord_events": [],
             "map_scripts_commands": B.script_commands(B.extract_block(scripts_src, n + "_MapScripts"))}
        conns = []
        for c in (j.get("connections") or []):
            if c["map"] in scope_ids:
                c2 = dict(c)
                c2["map"] = id_of(scope_ids[c["map"]])
                conns.append(c2)
            else:
                d["connections"].append({"dropped": c, "hns_map_name": ids.get(c["map"])})
        if conns:
            m["connections"] = conns

        objs, want = [], []
        for idx, o in enumerate(j.get("object_events", [])):
            gfx = o["graphics_id"].replace("OBJ_EVENT_GFX_", "")
            rec = {"index": idx, "gfx": o["graphics_id"], "x": o["x"], "y": o["y"], "script": o["script"], "flag": o["flag"],
                   "trainer_type": o["trainer_type"], "raw": o}
            reason, frg, tb = None, None, None
            if gfx.startswith("MON_BASE"):
                reason = "overworld Pokemon sprite (no FR sprite; Phase 4 follower/cry scripts)"
                sprite_report["unmapped"].setdefault(o["graphics_id"], []).append(n)
            elif gfx in SPRITE_MAP:
                frg = SPRITE_MAP[gfx]
                if frg is None:
                    reason = "no FR sprite for " + gfx
                    sprite_report["unmapped"].setdefault(o["graphics_id"], []).append(n)
            else:
                reason = "sprite not in map table: " + gfx
                sprite_report["unmapped"].setdefault(o["graphics_id"], []).append(n)
            port, why, cmds = B.classify_script(o["script"], scripts_src)
            rec["commands"] = cmds
            if reason is None and gfx in B.NEEDS_FLAG_SPRITES:
                reason = "pickup/field obstacle needs a persistent flag (Phase 4 flag allocation)"
            if reason is None and o["trainer_type"] != "TRAINER_TYPE_NONE":
                reason = "trainer (needs trainer table entry, Phase 4)"
            if reason is None and o["flag"] not in B.NO_HIDE_FLAG:
                reason = "story-flagged NPC (hide flag %s)" % o["flag"]
            if reason is None and port is None:
                reason = why
            if reason is None:
                tb = B.text_block(scripts_src, port["text"])
                if tb is None:
                    reason = "text label not a plain .string block in map scripts.inc: " + port["text"]
            if reason is None and ("OBJ_EVENT_GFX_" + frg) not in fr_gfx:
                reason = "FR sprite missing: " + str(frg)
            if reason:
                rec["reason"] = reason
                d["objects"].append(rec)
                continue
            sprite_report["mapped"].setdefault(o["graphics_id"], "OBJ_EVENT_GFX_" + frg)
            o2 = dict(o)
            o2["type"] = "object"
            o2["graphics_id"] = "OBJ_EVENT_GFX_" + frg
            o2["flag"] = "0"
            if o2["movement_type"] not in fr_mov:
                problems.append("%s object movement %s -> MOVEMENT_TYPE_FACE_DOWN" % (n, o2["movement_type"]))
                o2["movement_type"] = "MOVEMENT_TYPE_FACE_DOWN"
            objs.append(o2)
            want.append((o["script"], port, tb))
        m["object_events"] = objs

        bgs = []
        for idx, b in enumerate(j.get("bg_events", [])):
            if b["type"] == "sign":
                port, why, cmds = B.classify_script(b["script"], scripts_src)
            else:
                port, why, cmds = None, "bg type " + b["type"], []
            tb = B.text_block(scripts_src, port["text"]) if port else None
            if port is None or tb is None:
                d["bg_events"].append({"index": idx, "raw": b, "reason": why or "text not plain", "commands": cmds})
                continue
            bgs.append(b)
            want.append((b["script"], port, tb))
        m["bg_events"] = bgs
        for idx, c in enumerate(j.get("coord_events", [])):
            d["coord_events"].append({"index": idx, "raw": c, "reason": "coord/plot script dropped",
                                      "commands": B.script_commands(B.extract_block(scripts_src, c.get("script", "")))})
        m["coord_events"] = []

        warps, wl = [], []
        for idx, wv in enumerate(j.get("warp_events", [])):
            dest = wv["dest_map"]
            rec = {"index": idx, "x": wv["x"], "y": wv["y"], "elevation": wv["elevation"], "hns_dest_map": dest,
                   "hns_dest_name": ids.get(dest), "hns_dest_warp_id": wv["dest_warp_id"]}
            if dest == "MAP_WORLD_HUB":
                rec["kind"], rec["status"] = "dev", "dropped (HnS developer hub warp)"
                wl.append(rec)
                continue
            rec["fr_index"] = remap[n][idx]
            if dest == "MAP_DYNAMIC":
                rec["kind"], rec["status"] = "elevator_dynamic", "real (HnS MAP_DYNAMIC -> fixed Dept Store 1F; floor choice is a dropped script)"
                rec["fr_dest_map"], rec["fr_dest_warp_id"] = id_of(dept1f), str(remap[dept1f][elev_back])
                warps.append({"x": wv["x"], "y": wv["y"], "elevation": wv["elevation"], "dest_map": rec["fr_dest_map"], "dest_warp_id": rec["fr_dest_warp_id"]})
            elif dest in scope_ids:
                dn = scope_ids[dest]
                rec["kind"], rec["status"] = "johto", "real"
                di = int(wv["dest_warp_id"])
                if di not in remap[dn]:
                    problems.append("%s warp %d -> %s warp %d dropped; using 0" % (n, idx, dn, di))
                    di = 0
                    nd = "0"
                else:
                    nd = str(remap[dn][di])
                rec["fr_dest_map"], rec["fr_dest_warp_id"] = id_of(dn) if dn in in_ids.values() else J[dn]["id"], nd
                warps.append({"x": wv["x"], "y": wv["y"], "elevation": wv["elevation"], "dest_map": rec["fr_dest_map"], "dest_warp_id": nd})
            else:
                rec["kind"], rec["status"] = "out_of_johto_stub", "stub"
                rec["fr_dest_map"], rec["fr_dest_warp_id"] = STUB_ID, "0"
                warps.append({"x": wv["x"], "y": wv["y"], "elevation": wv["elevation"], "dest_map": STUB_ID, "dest_warp_id": "0"})
                stub_users.append((n, idx, ids.get(dest)))
            wl.append(rec)
        m["warp_events"] = warps
        maps_state[n] = m
        warps_out[n] = wl

        seen, out, txt = set(), ["%s_MapScripts::\n\t.byte 0\n\n" % FR_NAME(n)], []
        for lab, port, tb in want:
            if lab in seen:
                continue
            seen.add(lab)
            out.append("%s::\n\tmsgbox %s, %s\n\tend\n\n" % (lab, port["text"], port["type"]))
            if tb not in txt:
                txt.append(tb)
        (FR / "data/maps" / FR_NAME(n)).mkdir(parents=True, exist_ok=True)
        (FR / "data/maps" / FR_NAME(n) / "scripts.inc").write_text("".join(out) + "\n".join(txt))
        dropped[n] = d

        for e in wild_by_map.get(j["id"], []):
            e2 = {k: v for k, v in e.items() if k in ("map", "base_label", "land_mons", "water_mons", "rock_smash_mons", "fishing_mons")}
            e2["map"] = id_of(n)
            for fld in ("land_mons", "water_mons", "rock_smash_mons", "fishing_mons"):
                for mon in e2.get(fld, {}).get("mons", []):
                    if mon["species"] in SPECIES_SUBST:
                        problems.append("%s wild species %s -> %s (not in FR)" % (n, mon["species"], SPECIES_SUBST[mon["species"]]))
                        mon["species"] = SPECIES_SUBST[mon["species"]]
                    if mon["species"] not in fr_species:
                        problems.append("%s wild species %s missing in FR" % (n, mon["species"]))
            if e["base_label"].endswith("_Night"):
                wild_night.append(e2)
            else:
                e2["base_label"] = "gHns" + e["base_label"][1:] + ("Int" if e["base_label"] in [x["base_label"] for x in wild_day] else "")
                wild_day.append(e2)

    # ---- the stub map (shares the NewBarkTown_House1 layout)
    h1 = "NewBarkTown_House1"
    hl_id, _ = lay_of(h1)
    hw = J[h1]["warp_events"][0]
    stub_script = ("%s_MapScripts::\n\t.byte 0\n\n%s_EventScript_Sign::\n\tmsgbox %s_Text_Sign, MSGBOX_NPC\n\tend\n\n"
                   "%s_Text_Sign:\n\t.string \"This door leads out of Johto.\\n\"\n\t.string \"It is not open yet.\\p\"\n\t.string \"Use the door to head back.$\"\n"
                   % (STUB, STUB, STUB, STUB))
    maps_state[STUB] = {
        "id": STUB_ID, "name": STUB, "layout": hl_id, "music": "MUS_PALLET", "region_map_section": "MAPSEC_NONE", "requires_flash": False,
        "map_type": "MAP_TYPE_INDOOR", "allow_cycling": False, "allow_escaping": False, "allow_running": False, "show_map_name": False,
        "weather": "WEATHER_NONE", "floor_number": 0, "battle_scene": "MAP_BATTLE_SCENE_NORMAL",
        "object_events": [{"graphics_id": "OBJ_EVENT_GFX_OLD_MAN_1", "x": hw["x"] - 1, "y": hw["y"] - 3, "elevation": 3, "movement_type": "MOVEMENT_TYPE_FACE_DOWN",
                           "movement_range_x": 0, "movement_range_y": 0, "trainer_type": "TRAINER_TYPE_NONE", "trainer_sight_or_berry_tree_id": "0",
                           "script": STUB + "_EventScript_Sign", "flag": "0", "type": "object"}],
        "bg_events": [], "coord_events": [],
        "warp_events": [{"x": hw["x"], "y": hw["y"], "elevation": hw["elevation"], "dest_map": "MAP_NEW_BARK_TOWN", "dest_warp_id": "0"}]}
    (FR / "data/maps" / STUB).mkdir(parents=True, exist_ok=True)
    (FR / "data/maps" / STUB / "scripts.inc").write_text(stub_script)

    # ---- write interior map.json files
    for n, m in maps_state.items():
        (FR / "data/maps" / m["name"] / "map.json").write_text(json.dumps(m, indent=2) + "\n")

    # ---- outdoor rewiring
    outdoor_new = {}
    for n in outdoor:
        mp = FR / "data/maps" / n / "map.json"
        m = json.loads(mp.read_text())
        recs = wj[n]
        for r in recs:
            if "fr_index" not in r:
                continue
            w = m["warp_events"][r["fr_index"]]
            if r["status"] == "placeholder":
                dest = r["hns_dest_map"]
                if dest in in_ids:
                    dn = in_ids[dest]
                    di = int(r["hns_dest_warp_id"])
                    if di not in remap[dn]:
                        problems.append("%s outdoor warp %d -> %s warp %d dropped; 0" % (n, r["index"], dn, di))
                        nd = "0"
                    else:
                        nd = str(remap[dn][di])
                    w["dest_map"], w["dest_warp_id"] = id_of(dn), nd
                    r["status"] = "real"
                    r["kind"] = "johto_interior"
                else:
                    w["dest_map"], w["dest_warp_id"] = STUB_ID, "0"
                    r["status"] = "stub"
                    r["kind"] = "out_of_johto_stub"
                    stub_users.append((n, r["index"], ids.get(dest)))
                r["fr_dest_map"], r["fr_dest_warp_id"] = w["dest_map"], w["dest_warp_id"]
            elif r["status"] == "real":
                dn = scope_ids[r["hns_dest_map"]]
                di = int(r["hns_dest_warp_id"])
                r["fr_dest_map"], r["fr_dest_warp_id"] = w["dest_map"], w["dest_warp_id"]
        # restore dropped connections whose target is now ported
        dn = json.loads((OUT / "orig/dropped_scripts.json").read_text())[n]
        restored = []
        for c in dn["connections"]:
            tgt = c["hns_map_name"]
            if tgt in in_ids.values() or (tgt in inn):
                cc = dict(c["dropped"])
                cc["map"] = id_of(tgt)
                m.setdefault("connections", []).append(cc)
                c["restored_in_interiors_batch"] = True
                restored.append((n, tgt))
        outdoor_new[n] = (m, dn, restored)
    all_restored = [r for _, (_, _, rs) in outdoor_new.items() for r in rs]
    for n, (m, dn, rs) in outdoor_new.items():
        (FR / "data/maps" / n / "map.json").write_text(json.dumps(m, indent=2) + "\n")

    # ---- registrations
    L["layouts"] = [x for x in L["layouts"] if x.get("id") not in layouts_out] + list(layouts_out.values())
    lp.write_text(json.dumps(L, indent=2) + "\n")
    gp = FR / "data/maps/map_groups.json"
    G = json.loads(gp.read_text())
    for g_ in GROUPS:
        if g_ not in G["group_order"]:
            G["group_order"].append(g_)
    names = [FR_NAME(n) for n in inn] + [STUB]
    G[GROUP] = names[:SPLIT]
    G[GROUP2] = names[SPLIT:]
    for nm, m in list(maps_state.items()):
        if m.get("connections") and m["name"] not in G["connections_include_order"]:
            G["connections_include_order"].append(m["name"])
    gp.write_text(json.dumps(G, indent=2) + "\n")
    (FR / "data/maps/hns_interior_map_scripts.inc").write_text("".join('\t.include "data/maps/%s/scripts.inc"\n' % nm for nm in names))
    es = FR / "data/event_scripts.s"
    t = es.read_text()
    line = '\t.include "data/maps/hns_interior_map_scripts.inc"\n'
    if line not in t:
        anchor = '\t.include "data/maps/hns_map_scripts.inc"\n'
        assert anchor in t
        es.write_text(t.replace(anchor, anchor + line, 1))
    wp = FR / "src/data/wild_encounters.json"
    WW = json.loads(wp.read_text())
    ents = WW["wild_encounter_groups"][0]["encounters"]
    have = {e["map"] for e in wild_day}
    ents[:] = [e for e in ents if e["map"] not in have] + wild_day
    wp.write_text(json.dumps(WW, indent=2) + "\n")

    # ---- reports
    dp = OUT / "dropped_scripts.json"
    D = json.loads((OUT / "orig/dropped_scripts.json").read_text())
    for n, (m, dn, rs) in outdoor_new.items():
        D[n] = dn
    D.update(dropped)
    dp.write_text(json.dumps(D, indent=1))
    # outdoor warps.json updated in place; interiors separate
    (OUT / "warps.json").write_text(json.dumps(wj, indent=1))
    (OUT / "warps_interiors.json").write_text(json.dumps(warps_out, indent=1))
    sm = json.loads((OUT / "sprite_map.json").read_text())
    sm["interiors_used_mapped"] = sprite_report["mapped"]
    sm["interiors_unmapped"] = {k: sorted(set(v)) for k, v in sprite_report["unmapped"].items()}
    (OUT / "sprite_map.json").write_text(json.dumps(sm, indent=1))
    (OUT / "wild_night_interiors.json").write_text(json.dumps(wild_night, indent=1))
    (OUT / "map_meta_interiors.json").write_text(json.dumps(meta_report, indent=1))
    (OUT / "problems_interiors.txt").write_text("\n".join(problems) + "\n")
    (OUT / "stub_warps.json").write_text(json.dumps([{"map": a, "warp_index": b, "hns_dest": c} for a, b, c in stub_users], indent=1))
    (OUT / "interior_scope.json").write_text(json.dumps({"interiors": inn, "stub_targets": {k: sorted(v) for k, v in stub_edges.items()},
                                                          "restored_connections": all_restored}, indent=1))
    print(json.dumps({"interiors": len(inn), "restored_connections": all_restored, "stub_warps": len(stub_users), "wild_day": len(wild_day), "problems": problems}, indent=1))


if __name__ == "__main__":
    main()
