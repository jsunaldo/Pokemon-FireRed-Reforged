#!/usr/bin/env python3
"""v3.0 Johto Safari Zone port (branch v3-johto-safari).  Ports HnS's Safari gate set + the six-area safari into FR.

Maps (HnS -> FR name; all in the new group gMapGroup_JohtoSafari):
  SafariZoneGate                      -> JohtoSafariGate              (outdoor gate, down-connects to Route 48)
  SafariZoneGate_PokemonCenter        -> JohtoSafariGate_PokemonCenter
  SafariZoneGate_SafariZoneEntrance   -> JohtoSafariGate_Lobby        (counter, Baoba; north door -> JohtoSafari_Entrance)
  SafariZone_Enterance                -> JohtoSafari_Entrance
  SafariZone_{Low,Top}_{Left,Mid,Right} -> JohtoSafari_{Low,Top}_{Left,Mid,Right}   (the six areas)
Not ported: HnS's North/South family (Emerald-geometry General/Lilycove tilesets, Route 121 gate: HnS's Hoenn safari).
Renamed with a Johto prefix so nothing can clash with vanilla FR's Fuchsia Safari Zone ids/layout dirs.

Only plain-msgbox NPCs, signs and rock-smash rocks are carried over automatically; the gate interior, Baoba, attendants
and every wild table are authored in the build (scripts.inc / safari_wild.py), not here.
Idempotent: rewrites its own outputs.  Env: nothing; the target is the worktree this file lives in.
"""
import json, os, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WT = HERE.parent.parent
os.environ["HOENN_FR"] = str(WT)
sys.path.insert(0, str(WT / "tools_hns"))
import hns_batch as B          # noqa: E402
import hns_port_tilesets as H  # noqa: E402

H.REG = WT / "tools_hns/hns_tilesets.json"        # worktree copy of the registry (the shared one lives outside the worktree)
FR, HNS = WT, WT.parent / "pokemonHnS"
GROUP = "gMapGroup_JohtoSafari"

NAMES = {
    "SafariZoneGate": "JohtoSafariGate",
    "SafariZoneGate_PokemonCenter": "JohtoSafariGate_PokemonCenter",
    "SafariZoneGate_SafariZoneEntrance": "JohtoSafariGate_Lobby",
    "SafariZone_Enterance": "JohtoSafari_Entrance",
    "SafariZone_Low_Left": "JohtoSafari_Low_Left",
    "SafariZone_Low_Mid": "JohtoSafari_Low_Mid",
    "SafariZone_Low_Right": "JohtoSafari_Low_Right",
    "SafariZone_Top_Left": "JohtoSafari_Top_Left",
    "SafariZone_Top_Mid": "JohtoSafari_Top_Mid",
    "SafariZone_Top_Right": "JohtoSafari_Top_Right",
}
ORDER = list(NAMES)
SNAKE = lambda n: re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "_", n).upper()
MAP_ID = lambda fr: "MAP_" + SNAKE(fr)
LAYOUT_ID = lambda fr: "LAYOUT_" + SNAKE(fr)

WARP_OVERRIDE = {}
MUSIC = {"SafariZoneGate_PokemonCenter": "MUS_POKE_CENTER"}
# gate interior: authored by hand (HnS ships Berry Blender / Route 121 / contest-lobby leftovers there)
HAND_OBJECTS = {"SafariZoneGate_SafariZoneEntrance", "SafariZoneGate", "SafariZoneGate_PokemonCenter"}
SPRITES = dict(B.SPRITE_MAP)
SPRITES.update({"NURSE": "NURSE", "CLERK": "CLERK", "GIRL": "LITTLE_GIRL", "LITTLE_GIRL": "LITTLE_GIRL", "MAN": "MAN",
                "CAMPER": "CAMPER", "PICNICKER": "PICNICKER", "FAT_MAN": "FAT_MAN", "CONSTRUCTION_WORKER": "WORKER_M",
                "TRAINER_TOWER_DUDE": "MAN", "WOMAN_2": "WOMAN_2", "WOMAN_3": "WOMAN_3"})


def hns_tilesets(src):
    """B.hns_tilesets + the tilesets HnS defines in src/graphics.c (primary General lives there)"""
    head = (src / "src/data/tilesets/headers.h").read_text()
    gfx = (src / "src/data/tilesets/graphics.h").read_text() + (src / "src/graphics.c").read_text()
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


def main():
    src = HNS
    J, ids = {}, {}
    for n in ORDER:
        J[n] = json.loads((src / "data/maps" / n / "map.json").read_text())
    for p in (src / "data/maps").glob("*/map.json"):
        ids[json.loads(p.read_text())["id"]] = p.parent.name
    layouts = {l["id"]: l for l in json.loads((src / "data/layouts/layouts.json").read_text())["layouts"] if "id" in l}
    tsets = hns_tilesets(src)

    # ---- tilesets (registry lives in the worktree)
    need = {}
    for n in ORDER:
        l = layouts[J[n]["layout"]]
        for s in (l["primary_tileset"], l["secondary_tileset"]):
            t = tsets[s]
            need[s] = "%s/%s" % (t["kind"], t["dir"])
            H.PAL_PATHS[(t["kind"], t["dir"])] = t["pal_paths"]
    reg = json.loads(H.REG.read_text())
    srcobj = H.Source(src)
    report = {}
    for sym, spec in sorted(need.items()):
        if spec in reg and "hns_sym" in reg[spec]:
            continue
        kind, name = spec.split("/")
        conv = H.convert(srcobj, kind, name, False)
        if not conv["info"]["limit_ok"]:
            conv = H.convert(srcobj, kind, name, True)
        i = conv["info"]
        i["limit_ok"] = i["limit_ok"] or (kind == "secondary" and i.get("tiles_out", i["tiles_in"]) <= 384 and i["metatiles"] <= 384)
        assert i["limit_ok"], (spec, i)
        H.write(kind, name, conv)
        reg[spec] = {"kind": kind, "dir": name, "sym": "".join(w.capitalize() for w in name.split("_")), "hns_sym": sym, "info": i}
        report[spec] = {k: i[k] for k in ("tiles_in", "metatiles", "palette_above_12_original", "palette_relocated", "palette_merged_into_nearest")}
        print("tileset", spec, report[spec])
    syms = [v["sym"] for v in reg.values()]
    assert len(syms) == len(set(syms)), "tileset symbol clash"
    H.REG.write_text(json.dumps(reg, indent=1))
    H.headers(list(reg.values()))
    ts_sym = {s: "gTileset_Hns" + reg[spec]["sym"] for s, spec in need.items()}

    fr_gfx = B.fr_enum(FR / "include/constants/event_objects.h", "OBJ_EVENT_GFX_")
    fr_mov = B.fr_enum(FR / "include/constants/event_object_movement.h", "MOVEMENT_TYPE_")
    fr_weather = B.fr_enum(FR / "include/constants/weather.h", "WEATHER_")
    fr_scene = B.fr_enum(FR / "include/constants/map_types.h", "MAP_BATTLE_SCENE_")
    lp = FR / "data/layouts/layouts.json"
    L = json.loads(lp.read_text())
    gp = FR / "data/maps/map_groups.json"
    G = json.loads(gp.read_text())
    taken = {x for g, v in G.items() if g.startswith("gMapGroup") and g != GROUP for x in v}

    layouts_out, problems, dropped, sprite_seen = {}, [], {}, {}
    for n in ORDER:
        fr = NAMES[n]
        assert fr not in taken and LAYOUT_ID(fr) not in {x.get("id") for x in L["layouts"] if "gTileset_Hns" not in str(x.get("primary_tileset"))}
        j, l = J[n], layouts[J[n]["layout"]]
        scripts_src = (src / "data/maps" / n / "scripts.inc").read_text()
        ldir = FR / "data/layouts" / fr
        ldir.mkdir(parents=True, exist_ok=True)
        (ldir / "map.bin").write_bytes((src / l["blockdata_filepath"]).read_bytes())
        (ldir / "border.bin").write_bytes((src / l["border_filepath"]).read_bytes())
        assert (src / l["border_filepath"]).stat().st_size == 8
        assert (l["width"] + 15) * (l["height"] + 14) <= 0x2800, "map too big for VMap: " + n
        layouts_out[LAYOUT_ID(fr)] = {
            "id": LAYOUT_ID(fr), "name": fr + "_Layout", "width": l["width"], "height": l["height"], "border_width": 2, "border_height": 2,
            "primary_tileset": ts_sym[l["primary_tileset"]], "secondary_tileset": ts_sym[l["secondary_tileset"]],
            "border_filepath": "data/layouts/%s/border.bin" % fr, "blockdata_filepath": "data/layouts/%s/map.bin" % fr}

        R = lambda x, n=n, fr=fr: (fr + x[len(n):]) if x.startswith(n) else x
        indoor = j["map_type"] == "MAP_TYPE_INDOOR"
        m = {"id": MAP_ID(fr), "name": fr, "layout": LAYOUT_ID(fr), "music": MUSIC.get(n, "MUS_FUCHSIA"),
             "region_map_section": "MAPSEC_ROUTE_48", "requires_flash": False,
             "allow_cycling": j["allow_cycling"], "allow_escaping": j["allow_escaping"], "allow_running": j["allow_running"],
             "map_type": "MAP_TYPE_INDOOR" if indoor else ("MAP_TYPE_ROUTE" if "ROUTE" in j["map_type"] else "MAP_TYPE_TOWN"),
             "show_map_name": False, "weather": "WEATHER_NONE", "floor_number": 0,
             "battle_scene": j["battle_scene"] if j["battle_scene"] in fr_scene else "MAP_BATTLE_SCENE_NORMAL"}
        d = {"hns_map_id": j["id"], "fr_name": fr, "objects": [], "bg_events": [], "coord_events": [], "connections": []}

        conns = []
        for c in j.get("connections") or []:
            tgt = ids.get(c["map"])
            if tgt in NAMES:
                conns.append({"map": MAP_ID(NAMES[tgt]), "offset": c["offset"], "direction": c["direction"]})
            elif tgt == "Route48":
                conns.append({"map": "MAP_ROUTE48", "offset": c["offset"], "direction": c["direction"]})
            else:
                d["connections"].append({"dropped": c, "hns_map_name": tgt})
        if conns:
            m["connections"] = conns

        objs, want = [], []
        for idx, o in enumerate(j.get("object_events", [])):
            gfx = o["graphics_id"].replace("OBJ_EVENT_GFX_", "")
            rec = {"index": idx, "gfx": o["graphics_id"], "x": o["x"], "y": o["y"], "script": o["script"], "flag": o["flag"], "raw": o}
            if n in HAND_OBJECTS:
                rec["reason"] = "authored by hand in scripts.inc / map.json"
                d["objects"].append(rec)
                continue
            if gfx == "BREAKABLE_ROCK":
                o2 = dict(o, type="object", graphics_id="OBJ_EVENT_GFX_ROCK_SMASH_ROCK")
                o2["movement_type"] = "MOVEMENT_TYPE_LOOK_AROUND"
                objs.append(o2)
                continue
            reason, frg = None, SPRITES.get(gfx)
            if gfx.startswith("MON_BASE"):
                reason = "overworld Pokemon sprite"
            elif gfx not in SPRITES:
                reason = "sprite not in table: " + gfx
            elif frg is None:
                reason = "no FR sprite for " + gfx
            port, why, cmds = B.classify_script(o["script"], scripts_src)
            if reason is None and gfx in ("ITEM_BALL", "POKE_BALL"):
                reason = "item ball (no flag allocated; items are out of scope for this job)"
            if reason is None and o["trainer_type"] != "TRAINER_TYPE_NONE":
                reason = "trainer"
            if reason is None and o["flag"] not in B.NO_HIDE_FLAG:
                reason = "story-flagged NPC (hide flag %s)" % o["flag"]
            if reason is None and port is None:
                reason = why
            tb = B.text_block(scripts_src, port["text"]) if (reason is None) else None
            if reason is None and tb is None:
                reason = "text not a plain .string block: " + port["text"]
            if reason is None and ("OBJ_EVENT_GFX_" + frg) not in fr_gfx:
                reason = "FR sprite missing: " + str(frg)
            if reason:
                rec["reason"] = reason
                d["objects"].append(rec)
                continue
            o2 = dict(o, type="object", graphics_id="OBJ_EVENT_GFX_" + frg, flag="0", script=R(o["script"]))
            if o2["movement_type"] not in fr_mov:
                o2["movement_type"] = "MOVEMENT_TYPE_FACE_DOWN"
            sprite_seen[o["graphics_id"]] = o2["graphics_id"]
            objs.append(o2)
            want.append((o["script"], port, tb))
        m["object_events"] = objs

        bgs = []
        for idx, b in enumerate(j.get("bg_events", [])):
            port = tb = None
            if b["type"] == "sign" and n not in HAND_OBJECTS:
                port, why, cmds = B.classify_script(b["script"], scripts_src)
                tb = B.text_block(scripts_src, port["text"]) if port else None
            if port is None or tb is None:
                d["bg_events"].append({"index": idx, "raw": b})
                continue
            bgs.append(dict(b, script=R(b["script"])))
            want.append((b["script"], port, tb))
        m["bg_events"] = bgs
        m["coord_events"] = []
        for idx, c in enumerate(j.get("coord_events", [])):
            d["coord_events"].append({"index": idx, "raw": c})

        warps = []
        for idx, wv in enumerate(j.get("warp_events", [])):
            if (n, idx) in WARP_OVERRIDE:
                dn, di = WARP_OVERRIDE[(n, idx)]
            else:
                tgt = ids.get(wv["dest_map"])
                assert tgt in NAMES, (n, idx, tgt)
                dn, di = NAMES[tgt], int(wv["dest_warp_id"])
            warps.append({"x": wv["x"], "y": wv["y"], "elevation": wv["elevation"], "dest_map": MAP_ID(dn), "dest_warp_id": str(di)})
        m["warp_events"] = warps

        (FR / "data/maps" / fr).mkdir(parents=True, exist_ok=True)
        sp = FR / "data/maps" / fr / "scripts.inc"
        if not (sp.exists() and n in HAND_OBJECTS):     # hand-authored scripts.inc are never overwritten
            seen, out, txt = set(), ["%s_MapScripts::\n\t.byte 0\n\n" % fr], []
            for lab, port, tb in want:
                if lab in seen:
                    continue
                seen.add(lab)
                out.append("%s::\n\tmsgbox %s, %s\n\tend\n\n" % (R(lab), R(port["text"]), port["type"]))
                tb2 = R(tb)
                if tb2 not in txt:
                    txt.append(tb2)
            sp.write_text("".join(out) + "\n".join(txt))
        mp = FR / "data/maps" / fr / "map.json"
        if mp.exists() and os.environ.get("KEEP_HAND"):
            old = json.loads(mp.read_text())
            if n in HAND_OBJECTS:
                for k in ("object_events", "bg_events", "coord_events", "warp_events"):
                    m[k] = old[k]
        mp.write_text(json.dumps(m, indent=2) + "\n")
        dropped[fr] = d

    # ---- registrations
    L["layouts"] = [x for x in L["layouts"] if x.get("id") not in layouts_out] + list(layouts_out.values())
    lp.write_text(json.dumps(L, indent=2) + "\n")
    frnames = [NAMES[n] for n in ORDER]
    if GROUP not in G["group_order"]:
        G["group_order"].append(GROUP)
    G[GROUP] = frnames
    for nm in frnames:
        if nm not in G["connections_include_order"]:
            G["connections_include_order"].append(nm)
    gp.write_text(json.dumps(G, indent=2) + "\n")
    (FR / "data/maps/johto_safari_map_scripts.inc").write_text("".join('\t.include "data/maps/%s/scripts.inc"\n' % nm for nm in frnames))
    es = FR / "data/event_scripts.s"
    t = es.read_text()
    line = '\t.include "data/maps/johto_safari_map_scripts.inc"\n'
    if line not in t:
        anchor = '\t.include "data/maps/hns_map_scripts.inc"\n'
        assert anchor in t
        es.write_text(t.replace(anchor, anchor + line, 1))

    # ---- Route 48 <-> gate connection (HnS: gate sits at offset 7 above Route 48)
    rp = FR / "data/maps/Route48/map.json"
    r = json.loads(rp.read_text())
    cs = [c for c in r.get("connections", []) if c["map"] != "MAP_JOHTO_SAFARI_GATE"]
    cs.append({"map": "MAP_JOHTO_SAFARI_GATE", "offset": 7, "direction": "up"})
    r["connections"] = cs
    rp.write_text(json.dumps(r, indent=2) + "\n")

    out = HERE / "port_report.json"
    out.write_text(json.dumps({"tilesets": report, "dropped": dropped, "sprites": sprite_seen}, indent=1))
    print("ported", len(frnames), "maps; report ->", out)


if __name__ == "__main__":
    main()
