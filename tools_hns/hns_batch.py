#!/usr/bin/env python3
"""Batch port of Heart & Soul's Johto outdoor maps into the FireRed worktree.  v3.0 Johto maps job.

Scope (36 maps): 10 towns + Route26..48 + Route26North + LakeOfRage + LakeOfRageLowTide.
  * every tileset the maps use is converted in one run (hns_port_tilesets.py) -> registry tools_legacy/v3/hns_tilesets.json
  * layouts copied verbatim (HnS and FR share tile/metatile/palette geometry)
  * Johto<->Johto connections kept, all others recorded in the JSON and dropped
  * wild tables: day table ROM, night table recorded in hns_johto/wild_night.json (FR has no day/night)
  * object events: kept only if the script is a plain msgbox NPC AND the sprite maps to an FR sprite AND no hide-flag
  * bg events: kept if plain msgbox sign
  * warps: kept in order with a placeholder FR interior per kind; real HnS dest in the warps JSON
  * everything dropped is written to dropped_scripts.json (Phase 4 needs it)
Env: HOENN_FR = target worktree (default wt-jmaps).
Usage: hns_batch.py [--tilesets-only] [--no-tilesets]
"""
import argparse, json, os, re, struct, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
os.environ.setdefault("HOENN_FR", str(ROOT / "wt-jmaps"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hoenn_port_tilesets as T
import hns_port_tilesets as H

FR = T.FR
HNS = ROOT / "pokemonHnS"
OUT = ROOT / "hns_johto"
GROUP = "gMapGroup_JohtoHnS"

TOWNS = ["NewBarkTown", "CherrygroveCity", "VioletCity", "AzaleaTown", "GoldenrodCity", "EcruteakCity", "OlivineCity",
         "CianwoodCity", "Mahoganytown", "BlackthornCity"]
SCOPE = TOWNS + ["Route%d" % i for i in range(26, 49)] + ["Route26North", "LakeOfRage", "LakeOfRageLowTide"]

# FR placeholder interiors, one per kind.  (dest map, dest warp id).  Phase 4 rewires every one of these.
PLACEHOLDER = {
    "house": ("MAP_VIRIDIAN_CITY_HOUSE", "0"),
    "center": ("MAP_VIRIDIAN_CITY_POKEMON_CENTER_1F", "0"),
    "mart": ("MAP_VIRIDIAN_CITY_MART", "0"),
    "gym": ("MAP_VIRIDIAN_CITY_GYM", "0"),
    "cave": ("MAP_MT_MOON_1F", "0"),
}
MUSIC = {"MAP_TYPE_TOWN": "MUS_PALLET", "MAP_TYPE_CITY": "MUS_CELADON", "MAP_TYPE_ROUTE": "MUS_ROUTE1"}

# HnS OBJ_EVENT_GFX_* -> FR graphics id (None = no sensible FR sprite; objects using it are dropped and listed)
SPRITE_MAP = {
    "FAT_MAN": "FAT_MAN", "LASS": "LASS", "YOUNGSTER": "YOUNGSTER", "WOMAN_1": "WOMAN_1", "WOMAN_2": "WOMAN_2",
    "WOMAN_3": "WOMAN_3", "BOY": "BOY", "HIKER": "HIKER", "COOLTRAINER_F": "COOLTRAINER_F",
    "COOLTRAINER_M": "COOLTRAINER_M", "FISHER": "FISHER", "OLD_MAN_1": "OLD_MAN_1", "OLD_MAN_2": "OLD_MAN_2",
    "SUPER_NERD": "SCIENTIST", "BATTLE_GIRL": "CRUSH_GIRL", "PSYCHIC_M": "MAN", "ROCKER": "ROCKER",
    "PICNICKER": "PICNICKER", "CAMPER": "CAMPER", "SWIMMER_F_WATER": "SWIMMER_F_WATER",
    "SWIMMER_M_WATER": "SWIMMER_M_WATER", "TWIN": "LITTLE_GIRL", "SAGE": "OLD_MAN_2", "SAILOR": "SAILOR",
    "BALDING_MAN": "BALDING_MAN", "BLACK_BELT": "BLACK_BELT", "LITTLE_BOY": "LITTLE_BOY", "BUG_CATCHER": "BUG_CATCHER",
    "BEAUTY": "BEAUTY", "POLICEMAN": "POLICEMAN", "KIMONO_GIRL": "LASS", "KURT": "OLD_MAN_1",
    "ROCKET_F": "ROCKET_F", "ROCKET_M": "ROCKET_M", "ATTENDANT": "CLERK", "ENGINEER": "WORKER_M",
    "GENTLEMAN": "GENTLEMAN", "JUGGLER": "ROCKER", "FIREBREATHER": "HIKER", "WORKER_M": "WORKER_M",
    "WORKER_F": "WORKER_F", "LANCE": "LANCE", "PRYCE": "JOHTO_PRYCE", "EUSINE": "MAN",
    "SLOWPOKE_NO_TAIL": "SLOWPOKE", "SILVER": "BLUE", "ITEM_BALL": "ITEM_BALL", "POKE_BALL": "ITEM_BALL",
    "BREAKABLE_ROCK": "ROCK_SMASH_ROCK", "CUTTABLE_TREE": "CUT_TREE",
    # no FR equivalent
    "ARCHER": None, "LIGHT_SPRITE": None, "BERRY_TREE": None, "WHIRLPOOL": None, "LEGENDARY_SHADOW": None,
    "SHINY_GYARADOS": None,
}
# sprites that exist in FR but whose objects are pickups / field obstacles needing persistent flags FR lacks (Phase 4)
NEEDS_FLAG_SPRITES = {"ITEM_BALL", "POKE_BALL", "BREAKABLE_ROCK", "CUTTABLE_TREE"}
NO_HIDE_FLAG = {"0", "FLAG_0"}
SPECIES_SUBST = {"SPECIES_AMBIPOM": "SPECIES_AIPOM"}   # Gen 4 species FR lacks -> pre-evolution (reported in problems.txt)


# ---------------------------------------------------------------- HnS source resolution
def hns_tilesets(src):
    """gTileset_X -> {kind, dir, pal_paths}  parsed from HnS's own headers/graphics tables"""
    head = (src / "src/data/tilesets/headers.h").read_text()
    gfx = (src / "src/data/tilesets/graphics.h").read_text()
    out = {}
    for m in re.finditer(r"const struct Tileset (gTileset_\w+) =\s*\{(.*?)\};", head, re.S):
        body = m.group(2)
        f = lambda k: re.search(r"\.%s = (\w+)" % k, body).group(1)
        tm = re.search(r'%s\[\] = INCBIN_U32\("data/tilesets/(primary|secondary)/(\w+)/tiles' % f("tiles"), gfx)
        if not tm:
            continue
        pm = re.search(r"%s\[\]\[16\] =\s*\{(.*?)\};" % f("palettes"), gfx, re.S)
        pals = [src / x.replace(".gbapal", ".pal") for x in re.findall(r'INCBIN_U16\("([^"]+)"\)', pm.group(1))]
        out[m.group(1)] = {"kind": tm.group(1), "dir": tm.group(2), "pal_paths": pals}
    return out


def fr_enum(path, prefix):
    return set(re.findall(r"#define (%s\w+)" % prefix, Path(path).read_text()))


# ---------------------------------------------------------------- scripts
def extract_block(text, label):
    m = re.search(r"^%s::?[ \t]*\n((?:(?!^\w+::?).*\n?)*)" % re.escape(label), text, re.M)
    return m.group(0) if m else None


def script_commands(block):
    cmds = []
    for ln in (block or "").splitlines()[1:]:
        ln = ln.split("@")[0].strip()
        if ln:
            cmds.append(ln)
    return cmds


def classify_script(label, scripts_src):
    """-> (port_dict | None, reason, cmds).  Plain msgbox scripts only."""
    if label in ("NULL", "0x0", "0"):
        return None, "no script", []
    blk = extract_block(scripts_src, label)
    if blk is None:
        return None, "script label not in map scripts.inc (common/other file): " + label, []
    cmds = script_commands(blk)
    body = [c for c in cmds if c.split()[0] not in ("lock", "faceplayer", "release", "end", "lockall", "releaseall")]
    if len(body) == 1 and body[0].startswith("msgbox ") and cmds[-1].split()[0] == "end":
        a = [x.strip() for x in body[0][7:].split(",")]
        mtype = a[1] if len(a) > 1 else "MSGBOX_DEFAULT"
        if mtype in ("MSGBOX_NPC", "MSGBOX_SIGN", "MSGBOX_DEFAULT", "MSGBOX_AUTOCLOSE"):
            return {"text": a[0], "type": mtype}, "", cmds
    return None, "non-plain script (%s)" % ",".join(sorted({c.split()[0] for c in cmds})), cmds


def text_block(scripts_src, label):
    b = extract_block(scripts_src, label)
    if b is None:
        return None
    for ln in b.splitlines()[1:]:
        ln = ln.split("@")[0].strip()
        if ln and not ln.startswith(".string"):
            return None
    return b.rstrip() + "\n"


def kind_of(dest, groups):
    d = dest.upper()
    if "POKEMON_CENTER" in d or "POKECENTER" in d:
        return "center"
    if "GYM" in d:
        return "gym"
    if "MART" in d or "_SHOP" in d or "DEPARTMENT_STORE" in d:
        return "mart"
    if groups.get(dest) == "gMapGroup_Dungeons":
        return "cave"
    return "house"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tilesets-only", action="store_true")
    ap.add_argument("--no-tilesets", action="store_true")
    a = ap.parse_args()
    OUT.mkdir(exist_ok=True)
    src = HNS
    ids, groups, jsons = {}, {}, {}
    for p in (src / "data/maps").glob("*/map.json"):
        ids[json.loads(p.read_text())["id"]] = p.parent.name
    mg = json.loads((src / "data/maps/map_groups.json").read_text())
    for g in mg["group_order"]:
        for n in mg[g]:
            jp = src / "data/maps" / n / "map.json"
            if jp.exists():
                groups[json.loads(jp.read_text())["id"]] = g
    layouts = {l["id"]: l for l in json.loads((src / "data/layouts/layouts.json").read_text())["layouts"]}
    tsets = hns_tilesets(src)
    for n in SCOPE:
        jsons[n] = json.loads((src / "data/maps" / n / "map.json").read_text())
    scope_ids = {jsons[n]["id"]: n for n in SCOPE}

    # ---- tilesets
    need = set()
    for n in SCOPE:
        l = layouts[jsons[n]["layout"]]
        need |= {l["primary_tileset"], l["secondary_tileset"]}
    ts_entries = {}
    for sym in sorted(need):
        t = tsets[sym]
        ts_entries[sym] = "%s/%s" % (t["kind"], t["dir"])
        H.PAL_PATHS[(t["kind"], t["dir"])] = t["pal_paths"]
    if not a.no_tilesets:
        srcobj = H.Source(src)
        reg = json.loads(H.REG.read_text()) if H.REG.exists() else {}
        for sym, spec in sorted(ts_entries.items()):
            kind, name = spec.split("/")
            conv = H.convert(srcobj, kind, name, False)
            H.write(kind, name, conv)
            reg[spec] = {"kind": kind, "dir": name, "sym": "".join(w.capitalize() for w in name.split("_")),
                         "hns_sym": sym, "info": conv["info"]}
            i = conv["info"]
            print("tileset", spec, "tiles", i["tiles_in"], "limit_ok", i["limit_ok"], "pal>12", i["palette_above_12_original"],
                  "relocated", i["palette_relocated"], "clamped", i["palette_merged_into_nearest"])
            assert i["limit_ok"], spec
        H.REG.write_text(json.dumps(reg, indent=1))
        H.headers(list(reg.values()))
    if a.tilesets_only:
        return
    reg = json.loads(H.REG.read_text())
    ts_sym = {s: "gTileset_Hns" + reg[spec]["sym"] for s, spec in ts_entries.items()}

    # ---- FR vocab
    fr_gfx = fr_enum(FR / "include/constants/event_objects.h", "OBJ_EVENT_GFX_")
    fr_mov = fr_enum(FR / "include/constants/event_object_movement.h", "MOVEMENT_TYPE_")
    fr_species = fr_enum(FR / "include/constants/species.h", "SPECIES_")
    fr_weather = fr_enum(FR / "include/constants/weather.h", "WEATHER_")
    fr_groups = json.loads((FR / "data/maps/map_groups.json").read_text())
    taken = {n for g, v in fr_groups.items() if g.startswith("gMapGroup") and g != GROUP for n in v}

    dropped, warps_out, wild_day, wild_night = {}, {}, [], []
    sprite_report = {"mapped": {}, "unmapped": {}}
    layouts_out, maps_state, warp_remap, meta_report, problems = {}, {}, {}, {}, []

    W = json.loads((src / "src/data/wild_encounters.json").read_text())
    wild_by_map = {}
    for g in W["wild_encounter_groups"]:
        if g["label"] == "gWildMonHeaders":
            for e in g["encounters"]:
                wild_by_map.setdefault(e["map"], []).append(e)

    for n in SCOPE:
        assert n not in taken, "name clash with vanilla/other map: " + n
        j = jsons[n]
        scripts_src = (src / "data/maps" / n / "scripts.inc").read_text()
        l = layouts[j["layout"]]
        ldir_name = Path(l["blockdata_filepath"]).parent.name
        assert (src / l["border_filepath"]).stat().st_size == 8
        ldir = FR / "data/layouts" / ldir_name
        ldir.mkdir(parents=True, exist_ok=True)
        (ldir / "map.bin").write_bytes((src / l["blockdata_filepath"]).read_bytes())
        (ldir / "border.bin").write_bytes((src / l["border_filepath"]).read_bytes())
        assert (l["width"] + 15) * (l["height"] + 14) <= 0x2800, "map too big for VMap: " + n
        layouts_out[l["id"]] = {
            "id": l["id"], "name": l["name"], "width": l["width"], "height": l["height"], "border_width": 2,
            "border_height": 2, "primary_tileset": ts_sym[l["primary_tileset"]], "secondary_tileset": ts_sym[l["secondary_tileset"]],
            "border_filepath": "data/layouts/%s/border.bin" % ldir_name, "blockdata_filepath": "data/layouts/%s/map.bin" % ldir_name}

        m = {k: j[k] for k in ("id", "name", "layout")}
        m["music"] = MUSIC[j["map_type"]]
        m["region_map_section"] = "MAPSEC_NONE"
        meta_report[n] = {"id": j["id"], "hns_music": j["music"], "hns_mapsec": j["region_map_section"], "fr_music": m["music"],
                          "size": [l["width"], l["height"]], "hns_weather": j["weather"]}
        for k in ("requires_flash", "map_type", "allow_cycling", "allow_escaping", "allow_running"):
            m[k] = j[k]
        m["show_map_name"] = False       # MAPSEC_NONE placeholder: no popup until Johto names exist
        m["weather"] = j["weather"] if j["weather"] in fr_weather else "WEATHER_NONE"
        if m["weather"] != j["weather"]:
            problems.append("%s weather %s -> WEATHER_NONE" % (n, j["weather"]))
        m["floor_number"] = 0
        m["battle_scene"] = j["battle_scene"]

        d = {"hns_map_id": j["id"], "connections": [], "objects": [], "bg_events": [], "coord_events": [],
             "map_scripts_commands": script_commands(extract_block(scripts_src, n + "_MapScripts"))}
        conns = []
        for c in j.get("connections", []):
            if c["map"] in scope_ids:
                conns.append(c)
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
            port, why, cmds = classify_script(o["script"], scripts_src)
            rec["commands"] = cmds
            if reason is None and gfx in NEEDS_FLAG_SPRITES:
                reason = "pickup/field obstacle needs a persistent flag (Phase 4 flag allocation)"
            if reason is None and o["trainer_type"] != "TRAINER_TYPE_NONE":
                reason = "trainer (needs trainer table entry, Phase 4)"
            if reason is None and o["flag"] not in NO_HIDE_FLAG:
                reason = "story-flagged NPC (hide flag %s)" % o["flag"]
            if reason is None and port is None:
                reason = why
            if reason is None:
                tb = text_block(scripts_src, port["text"])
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
                port, why, cmds = classify_script(b["script"], scripts_src)
            else:
                port, why, cmds = None, "bg type " + b["type"], []
            tb = text_block(scripts_src, port["text"]) if port else None
            if port is None or tb is None:
                d["bg_events"].append({"index": idx, "raw": b, "reason": why or "text not plain", "commands": cmds})
                continue
            bgs.append(b)
            want.append((b["script"], port, tb))
        m["bg_events"] = bgs
        for idx, c in enumerate(j.get("coord_events", [])):
            d["coord_events"].append({"index": idx, "raw": c, "reason": "coord/plot script dropped",
                                      "commands": script_commands(extract_block(scripts_src, c.get("script", "")))})
        m["coord_events"] = []

        warps, remap, wl = [], {}, []
        for idx, wv in enumerate(j.get("warp_events", [])):
            dest = wv["dest_map"]
            rec = {"index": idx, "x": wv["x"], "y": wv["y"], "elevation": wv["elevation"], "hns_dest_map": dest,
                   "hns_dest_name": ids.get(dest), "hns_dest_warp_id": wv["dest_warp_id"]}
            if dest == "MAP_WORLD_HUB":
                rec["kind"], rec["status"] = "dev", "dropped (HnS developer hub warp)"
                wl.append(rec)
                continue
            remap[idx] = len(warps)
            if dest in scope_ids:
                rec["kind"], rec["status"] = "johto_outdoor", "real"
                warps.append({"x": wv["x"], "y": wv["y"], "elevation": wv["elevation"], "dest_map": dest, "dest_warp_id": wv["dest_warp_id"]})
            else:
                k = kind_of(dest, groups)
                rec["kind"], rec["status"], rec["placeholder_dest"] = k, "placeholder", PLACEHOLDER[k][0]
                warps.append({"x": wv["x"], "y": wv["y"], "elevation": wv["elevation"], "dest_map": PLACEHOLDER[k][0], "dest_warp_id": PLACEHOLDER[k][1]})
            rec["fr_index"] = remap[idx]
            wl.append(rec)
        warp_remap[n] = remap
        m["warp_events"] = warps
        maps_state[n] = m
        warps_out[n] = wl

        seen, out, txt = set(), ["%s_MapScripts::\n\t.byte 0\n\n" % n], []
        for lab, port, tb in want:
            if lab in seen:
                continue
            seen.add(lab)
            out.append("%s::\n\tmsgbox %s, %s\n\tend\n\n" % (lab, port["text"], port["type"]))
            if tb not in txt:
                txt.append(tb)
        (FR / "data/maps" / n).mkdir(parents=True, exist_ok=True)
        (FR / "data/maps" / n / "scripts.inc").write_text("".join(out) + "\n".join(txt))
        dropped[n] = d

        for e in wild_by_map.get(j["id"], []):
            e2 = {k: v for k, v in e.items() if k in ("map", "base_label", "land_mons", "water_mons", "rock_smash_mons", "fishing_mons")}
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
                e2["base_label"] = "gHns" + e["base_label"][1:]
                wild_day.append(e2)

    # second pass: intra-Johto dest_warp_id follows the index remap
    for n, m in maps_state.items():
        for wv in m["warp_events"]:
            if wv["dest_map"] in scope_ids:
                dn = scope_ids[wv["dest_map"]]
                old = int(wv["dest_warp_id"])
                if old not in warp_remap[dn]:
                    problems.append("%s warp -> %s warp %d was dropped" % (n, dn, old))
                    wv["dest_warp_id"] = "0"
                else:
                    wv["dest_warp_id"] = str(warp_remap[dn][old])
        (FR / "data/maps" / n / "map.json").write_text(json.dumps(m, indent=2) + "\n")

    # ---- registrations
    lp = FR / "data/layouts/layouts.json"
    L = json.loads(lp.read_text())
    L["layouts"] = [l for l in L["layouts"] if l.get("id") not in layouts_out] + list(layouts_out.values())
    lp.write_text(json.dumps(L, indent=2) + "\n")
    gp = FR / "data/maps/map_groups.json"
    G = json.loads(gp.read_text())
    if GROUP not in G["group_order"]:
        G["group_order"].append(GROUP)
    cur = G.get(GROUP, [])
    for n in SCOPE:
        if n not in cur:
            cur.append(n)
        if n not in G["connections_include_order"]:
            G["connections_include_order"].append(n)
    G[GROUP] = cur
    gp.write_text(json.dumps(G, indent=2) + "\n")
    (FR / "data/maps/hns_map_scripts.inc").write_text("".join('\t.include "data/maps/%s/scripts.inc"\n' % n for n in cur))
    es = FR / "data/event_scripts.s"
    t = es.read_text()
    line = '\t.include "data/maps/hns_map_scripts.inc"\n'
    if line not in t:
        anchor = '\t.include "data/maps/hoenn_map_scripts.inc"\n'
        assert anchor in t
        es.write_text(t.replace(anchor, anchor + line, 1))
    wp = FR / "src/data/wild_encounters.json"
    WW = json.loads(wp.read_text())
    ents = WW["wild_encounter_groups"][0]["encounters"]
    have = {e["map"] for e in wild_day}
    ents[:] = [e for e in ents if e["map"] not in have] + wild_day
    wp.write_text(json.dumps(WW, indent=2) + "\n")

    # ---- reports
    (OUT / "dropped_scripts.json").write_text(json.dumps(dropped, indent=1))
    (OUT / "warps.json").write_text(json.dumps(warps_out, indent=1))
    (OUT / "sprite_map.json").write_text(json.dumps({
        "table": {"OBJ_EVENT_GFX_" + k: (None if v is None else "OBJ_EVENT_GFX_" + v) for k, v in SPRITE_MAP.items()},
        "used_mapped": sprite_report["mapped"],
        "unmapped_in_scope_maps": {k: sorted(set(v)) for k, v in sprite_report["unmapped"].items()}}, indent=1))
    (OUT / "wild_night.json").write_text(json.dumps(wild_night, indent=1))
    (OUT / "map_meta.json").write_text(json.dumps(meta_report, indent=1))
    (OUT / "problems.txt").write_text("\n".join(problems) + "\n")
    print(json.dumps({"maps": len(SCOPE), "tilesets": len(ts_entries), "wild_day": len(wild_day), "wild_night": len(wild_night), "problems": problems}, indent=1))


if __name__ == "__main__":
    main()
