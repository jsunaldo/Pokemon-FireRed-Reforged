#!/usr/bin/env python3
"""Batch port of Emerald Legacy's Hoenn INTERIOR + CAVE maps into the FireRed worktree.  v3.0 Hoenn interiors job.

Follow-up to hoenn_batch.py (outdoor).  Steps:
  1. scope = closure over Emerald warps/connections starting at the stubbed outdoor warps (docs/hoenn_maps/outdoor_orig/stub_warps.json),
     skipping the out-of-scope families (Battle Frontier, contests, Secret Bases, hideouts, Sky Pillar, ...).  Every edge leaving the
     scope becomes a warp to the single stub map HoennOutOfRegionStub.
  2. tilesets: the Building primary + every secondary the interior layouts use, converted with hoenn_port_tilesets, pruned to the
     metatiles the layouts use (split into parts when needed).  Prefix hoenn_int_* so the outdoor tilesets are untouched.
  3. maps / layouts / scripts / wild tables written like the outdoor batch (plain msgbox NPCs + signs, item balls, hidden items,
     rocks/boulders/cut trees, trainers as hidden placeholders, nurse + clerk wired to FR's common scripts).
  4. outdoor maps rewired (placeholder warps -> real interiors, dropped connections restored, Emerald hidden items added).
Env: HOENN_FR is forced to this worktree.   Re-runnable: always reads docs/hoenn_maps/outdoor_orig/*.
"""
import json, os, re, shutil, struct, sys
from collections import Counter, defaultdict
from pathlib import Path

WT = Path(__file__).resolve().parent.parent
os.environ["HOENN_FR"] = str(WT)
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hoenn_port_tilesets as T
import hoenn_batch as B

FR, EM, ROOT = T.FR, T.EM, T.ROOT
OUT, DOCS = B.OUT, B.DOCS
ORIG = DOCS / "outdoor_orig"
GROUPS = ["gMapGroup_HoennInterior%d" % i for i in (1, 2, 3)]
GROUP_SIZE = 100
STUB, STUB_ID = "HoennOutOfRegionStub", "MAP_HOENN_OUT_OF_REGION_STUB"
STUB_EXIT = ("MAP_LITTLEROOT_TOWN", "0")
FLAG_BASE, FLAG_END = 1300, 1599
FLAGS_HDR = "include/constants/flags_hoenn_interiors.h"
INT_PREFIX = "int_"          # tileset dir prefix -> data/tilesets/*/hoenn_int_*

EXTRA_SEEDS = ["ShoalCave_HighTideEntranceRoom", "ShoalCave_HighTideInnerRoom"]
DENY = re.compile(
    r"^(BattleFrontier|BattleTent|.*_BattleTentLobby|SecretBase|TrainerHill|AquaHideout|MagmaHideout|SeafloorCavern|"
    r"CaveOfOrigin_(?!Entrance)|SkyPillar|MirageIsland|MirageTower|AbandonedShip|Underwater|SouthernIsland|FarawayIsland|"
    r"BirthIsland|NavelRock|TerraCave|MarineCave|DesertRuins|IslandCave|AncientTomb|SealedChamber|ArtisanCave|AlteringCave|"
    r"ScorchedSlab|LilycoveCity_ContestHall|InsideOfTruck|SSTidal|BattleColosseum|TradeCenter|RecordCorner|UnionRoom|"
    r".*Prototype)")
OOS_FAMILY = [  # (regex, family label) for the out-of-scope report
    (r"BattleFrontier|BattleTent|_BattleTentLobby", "Battle Frontier / battle tents"),
    (r"SecretBase", "Secret Bases"), (r"TrainerHill", "Trainer Hill"),
    (r"AquaHideout|MagmaHideout|SeafloorCavern", "Aqua / Magma hideouts, Seafloor Cavern"),
    (r"CaveOfOrigin", "Cave of Origin (beyond the entrance room)"), (r"SkyPillar", "Sky Pillar"),
    (r"MirageIsland|MirageTower", "Mirage Island / Tower"), (r"AbandonedShip", "Abandoned Ship"), (r"Underwater", "underwater"),
    (r"SouthernIsland|FarawayIsland|BirthIsland|NavelRock", "event islands"),
    (r"TerraCave|MarineCave|DesertRuins|IslandCave|AncientTomb|SealedChamber|ArtisanCave|AlteringCave|ScorchedSlab", "event caves / legend chambers"),
    (r"Contest", "contest hall rooms"), (r"TradeCenter|UnionRoom|RecordCorner|BattleColosseum", "link rooms"),
    (r"InsideOfTruck|SSTidal", "story vehicles")]

SPRITE_MAP = dict(B.SPRITE_MAP)
SPRITE_MAP.update({
    "NURSE": "NURSE", "NORMAN": "HOENN_NORMAN", "BRAWLY": "HOENN_BRAWLY", "FLANNERY": "HOENN_FLANNERY", "TATE": "HOENN_LIZA",
    "LIZA": "HOENN_LIZA", "WINONA": "HOENN_WINONA", "ROXANNE": "HOENN_ROXANNE", "JUAN": "HOENN_WALLACE",
    "DRAKE": "CROWN_DRAKE", "GLACIA": "CROWN_GLACIA", "PHOEBE": "CROWN_PHOEBE", "SIDNEY": "CROWN_SIDNEY",
    "TABITHA": "ROCKET_M", "MATT": "ROCKET_M", "SHELLY": "ROCKET_F", "COURTNEY": "ROCKET_F",
    "SCIENTIST_2": "SCIENTIST", "REPORTER_M": "WORKER_M", "ARTIST": "MAN", "ZAPDOS": "ZAPDOS", "ARTICUNO": "ARTICUNO",
    "PUSHABLE_BOULDER": "PUSHABLE_BOULDER", "ROOFTOP_SALE_WOMAN": "WOMAN_2",
    # no FR sprite (listed in sprite_unmapped_interiors.json)
    "TEALA": None, "TRICK_HOUSE_STATUE": None, "MYSTERY_GIFT_MAN": None, "WINGULL": None, "SKITTY": None, "SS_TIDAL": None,
    "VIGOROTH_CARRYING_BOX": None, "VIGOROTH_FACING_AWAY": None, "CABLE_CAR": None, "SUBMARINE_SHADOW": None,
    "SWABLU_DOLL": None, "PICHU_DOLL": None, "SKITTY_DOLL": None, "TREECKO_DOLL": None, "TORCHIC_DOLL": None,
    "MUDKIP_DOLL": None, "PIKACHU_DOLL": None, "VAR_5": None, "VAR_6": None, "VAR_7": None, "VAR_8": None, "VAR_9": None,
    "VAR_A": None, "VAR_B": None})
PLOT_TEXT = re.compile(r"TEAM (AQUA|MAGMA)|AQUA|MAGMA|ARCHIE|MAXIE|GROUDON|KYOGRE|RAYQUAZA|METEORITE|DEVON GOODS", re.I)
BATTLE_SCENE = {"MAP_BATTLE_SCENE_SIDNEY": "MAP_BATTLE_SCENE_BRUNO", "MAP_BATTLE_SCENE_PHOEBE": "MAP_BATTLE_SCENE_AGATHA",
                "MAP_BATTLE_SCENE_GLACIA": "MAP_BATTLE_SCENE_LORELEI", "MAP_BATTLE_SCENE_DRAKE": "MAP_BATTLE_SCENE_LANCE"}
CAMEL = lambda s: "".join(w.capitalize() for w in s.split("_"))


def music(n, j, kind):
    mt = j["map_type"]
    if kind == "center":
        return "MUS_POKE_CENTER"
    if kind == "gym":
        return "MUS_GYM"
    if "VictoryRoad" in n:
        return "MUS_VICTORY_ROAD"
    if "MtPyre" in n:
        return "MUS_POKE_TOWER"
    if n.startswith("EverGrande") and ("Room" in n or "Hall" in n):
        return "MUS_SEVII_DUNGEON"
    if "SafariZone" in n:
        return "MUS_ROUTE1"
    if mt == "MAP_TYPE_UNDERGROUND":
        return "MUS_MT_MOON"
    if mt == "MAP_TYPE_ROUTE":
        return "MUS_ROUTE1"
    return "MUS_PALLET"


def load_em():
    ids, grp, J = {}, {}, {}
    mg = json.loads((EM / "data/maps/map_groups.json").read_text())
    for g in mg["group_order"]:
        for n in mg[g]:
            p = EM / "data/maps" / n / "map.json"
            if p.exists():
                j = json.loads(p.read_text())
                J[n], ids[j["id"]], grp[n] = j, n, g
    layouts = {l["id"]: l for l in json.loads((EM / "data/layouts/layouts.json").read_text())["layouts"]}
    return ids, grp, J, layouts


def compute_scope(J, ids, outdoor, stub_warps, dropped):
    seeds = {w["emerald_dest_name"] for ws in stub_warps.values() for w in ws if w["status"] == "placeholder"}
    seeds |= {ids[c["dropped"]["map"]] for d in dropped.values() for c in d["connections"] if c["dropped"]["map"] in ids}
    seeds |= {s for s in EXTRA_SEEDS if s in J}
    scope, oos, q = set(), defaultdict(set), sorted(seeds)
    while q:
        n = q.pop()
        if n in scope or n in outdoor:
            continue
        if DENY.match(n):
            continue
        scope.add(n)
        for w in J[n].get("warp_events", []):
            d = ids.get(w["dest_map"])
            if d and d not in scope and d not in outdoor:
                q.append(d)
        for c in J[n].get("connections") or []:
            d = ids.get(c["map"])
            if d and d not in scope and d not in outdoor:
                q.append(d)
    # underwater / dive-only connections never enter the scope (dive maps are Underwater_*, denied)
    return sorted(scope)


def family(n):
    for rx, lab in OOS_FAMILY:
        if re.search(rx, n):
            return lab
    return "other"


# ================================================================================ tilesets
def em_tileset_dirs():
    """gTileset_X -> (kind, dir), resolved through the Tileset struct's .tiles symbol (Building's tiles are gTilesetTiles_InsideBuilding)."""
    g = (EM / "src/data/tilesets/graphics.h").read_text() + (EM / "src/graphics.c").read_text()
    tiles = {m.group(1): (m.group(2), m.group(3)) for m in re.finditer(
        r'gTilesetTiles_(\w+)\[\] = INCBIN_U32\("data/tilesets/(\w+)/(\w+)/tiles\.4bpp(?:\.lz)?"\)', g)}
    h = (EM / "src/data/tilesets/headers.h").read_text()
    out = {}
    for m in re.finditer(r"const struct Tileset (gTileset_\w+) =\s*\{(.*?)\};", h, re.S):
        t = re.search(r"\.tiles = gTilesetTiles_(\w+)", m.group(2))
        if t and t.group(1) in tiles:
            out[m.group(1)] = tiles[t.group(1)]
    return out


def stage_tilesets(J, layouts, scope):
    symdir = em_tileset_dirs()
    used = {}      # layout id -> {"l", "blocks", "border", "sec_used", "maps"}
    for n in scope:
        l = layouts[J[n]["layout"]]
        if l["id"] not in used:
            blk = [v for (v,) in struct.iter_unpack("<H", (EM / l["blockdata_filepath"]).read_bytes())]
            brd = [v for (v,) in struct.iter_unpack("<H", (EM / l["border_filepath"]).read_bytes())]
            used[l["id"]] = {"l": l, "blocks": blk, "border": brd, "maps": [],
                             "sec_used": sorted({v & 0x3FF for v in blk + brd if (v & 0x3FF) >= 512})}
        used[l["id"]]["maps"].append(n)
    prim_ts, prim_fr, report, entries = {}, {}, {"tilesets": {}}, []

    def prim(sym):
        if sym in prim_ts:
            return prim_ts[sym]
        kind, d = symdir[sym]
        prim_ts[sym] = T.Tileset(kind, d)
        if sym == "gTileset_General":
            prim_fr[sym] = "gTileset_HoennGeneral"          # already converted by the outdoor job (all 512 metatiles)
        else:
            conv = T.convert_primary(prim_ts[sym])
            T.write_tileset("primary", INT_PREFIX + d, conv, "Int" + CAMEL(d))
            entries.append({"kind": "primary", "dir": INT_PREFIX + d, "sym": "Int" + CAMEL(d)})
            prim_fr[sym] = "gTileset_HoennInt" + CAMEL(d)
            report["tilesets"]["primary/" + INT_PREFIX + d] = conv["info"]
        return prim_ts[sym]

    by = defaultdict(list)
    for lid, u in used.items():
        by[(u["l"]["primary_tileset"], u["l"]["secondary_tileset"])].append(lid)
    assign = {}      # layout id -> (primary FR sym, secondary FR sym, em id -> fr id)
    for (psym, ssym), lids in sorted(by.items()):
        P = prim(psym)
        kind, dname = symdir[ssym]
        ts = T.Tileset(kind, dname)
        items = [(lid, set(used[lid]["sec_used"]) or {512}) for lid in lids]
        for _, s in items:
            assert all((i - 512) < len(ts.metatiles) for i in s), (ssym, "dangling metatile id")
        parts = []
        for lid, s in sorted(items, key=lambda x: -len(x[1])):
            placed = False
            for p in parts:
                m, t = B.part_size(ts, p[1] | s)
                if m <= T.FR_SECONDARY_METATILES and t <= T.FR_SECONDARY_TILES:
                    p[0].append(lid)
                    p[1] |= s
                    placed = True
                    break
            if not placed:
                m, t = B.part_size(ts, s)
                assert m <= T.FR_SECONDARY_METATILES and t <= T.FR_SECONDARY_TILES, (ssym, lid, m, t)
                parts.append([[lid], set(s)])
        pname = "" if psym == "gTileset_General" else "_" + symdir[psym][1]       # keep names unique per primary pairing
        for gi, (g, s) in enumerate(parts):
            keep = sorted(i - 512 for i in s)
            pruned = B.prune(ts, keep)
            conv = T.convert_secondary(pruned, P)
            inf = conv["info"]
            assert inf["tile_limit_ok"] and inf["metatile_limit_ok"], (ssym, gi, inf)
            name = INT_PREFIX + dname + pname + ("" if len(parts) == 1 else "_" + "abcd"[gi])
            sym = "Int" + CAMEL(dname) + CAMEL(pname) + ("" if len(parts) == 1 else "abcd"[gi].upper())
            T.write_tileset("secondary", name, conv, sym)
            entries.append({"kind": "secondary", "dir": name, "sym": sym})
            newid = {512 + k: 640 + idx for idx, k in enumerate(keep)}
            for lid in g:
                assign[lid] = (prim_fr[psym], "gTileset_Hoenn" + sym, newid)
            report["tilesets"]["secondary/" + name] = {
                "emerald": ssym, "primary": psym, "layouts": g, "metatiles_in": len(ts.metatiles), "metatiles_out": len(conv["metatiles"]),
                "tiles_in": len(ts.tiles), "tiles_out": len(conv["tiles"]), "pals_used": inf["pals_used"], "merge": inf["merge"],
                "dup_tiles": inf["dup_tiles"], "dangling_tile_refs": inf["dangling_tile_refs"]}
            print("tileset", name, "<-", ssym, "+", psym, "layouts", len(g), "metatiles", len(ts.metatiles), "->", len(conv["metatiles"]),
                  "tiles", len(ts.tiles), "->", len(conv["tiles"]), "pals", inf["pals_used"], "merge", bool(inf["merge"]))
    write_headers(entries)
    B.write_json("tileset_report_interiors.json", report)
    return used, assign


def write_headers(entries):
    g, m, h = [], [], []
    cbs = T.anim_callbacks()
    for e in entries:
        rel = "data/tilesets/%s/hoenn_%s" % (e["kind"], e["dir"])
        s = e["sym"]
        g.append('const u32 gTilesetTiles_Hoenn%s[] = INCBIN_U32("%s/tiles.4bpp.lz");\n' % (s, rel))
        g.append("const u16 gTilesetPalettes_Hoenn%s[][16] =\n{\n" % s)
        for i in range(16):
            g.append('    INCBIN_U16("%s/palettes/%02d.gbapal"),\n' % (rel, i))
        g.append("};\n\n")
        m.append('const u16 gMetatiles_Hoenn%s[] = INCBIN_U16("%s/metatiles.bin");\n' % (s, rel))
        m.append('const u32 gMetatileAttributes_Hoenn%s[] = INCBIN_U32("%s/metatile_attributes.bin");\n\n' % (s, rel))
        h.append("const struct Tileset gTileset_Hoenn%s =\n{\n    .isCompressed = TRUE,\n    .isSecondary = %s,\n"
                 "    .tiles = gTilesetTiles_Hoenn%s,\n    .palettes = gTilesetPalettes_Hoenn%s,\n"
                 "    .metatiles = gMetatiles_Hoenn%s,\n    .metatileAttributes = gMetatileAttributes_Hoenn%s,\n"
                 "    .callback = %s,\n};\n\n" % (s, "TRUE" if e["kind"] == "secondary" else "FALSE", s, s, s, s, cbs.get(e["dir"], "NULL")))
    hdr = "// GENERATED by tools_hns/hoenn_interiors.py - do not edit\n"
    (T.GEN_DIR / "hoenn_int_graphics.h").write_text(hdr + "".join(g))
    (T.GEN_DIR / "hoenn_int_metatiles.h").write_text(hdr + "".join(m))
    (T.GEN_DIR / "hoenn_int_headers.h").write_text(hdr + "".join(h))
    for fn, inc in (("graphics.h", "hoenn_int_graphics.h"), ("metatiles.h", "hoenn_int_metatiles.h"), ("headers.h", "hoenn_int_headers.h")):
        p = T.GEN_DIR / fn
        t = p.read_text()
        line = '#include "%s"\n' % inc
        if line not in t:
            p.write_text(t.rstrip("\n") + "\n\n" + line)


# ================================================================================ clerk / nurse helpers
def reachable_marts(scripts_src, label, depth=0, seen=None):
    """pokemart list labels referenced by `label` or by scripts it calls / goes to (postgame list preferred)."""
    seen = seen if seen is not None else set()
    if label in seen or depth > 4:
        return []
    seen.add(label)
    blk = B.extract_block(scripts_src, label) or ""
    out = re.findall(r"pokemart (\w+)", blk)
    for tgt in re.findall(r"(?:call|goto|call_if_\w+|goto_if_\w+)\s+(?:[\w]+,\s*)?(\w+)", blk):
        out += reachable_marts(scripts_src, tgt, depth + 1, seen)
    return out


def mart_items(scripts_src, lab):
    m = re.search(r"^%s::?[ \t]*\n((?:[ \t]+.*\n|\n)*)" % re.escape(lab), scripts_src, re.M)
    return [x for x in re.findall(r"\.2byte (ITEM_\w+)", m.group(1)) if x != "ITEM_NONE"] if m else []


# ================================================================================ main
def main():
    ORIG.mkdir(parents=True, exist_ok=True)
    for f in ("stub_warps.json", "dropped_scripts.json", "hidden_items.json"):
        if not (ORIG / f).exists():
            shutil.copy(DOCS / f, ORIG / f)
    stub_warps = json.loads((ORIG / "stub_warps.json").read_text())
    dropped_out = json.loads((ORIG / "dropped_scripts.json").read_text())
    hidden_out = json.loads((ORIG / "hidden_items.json").read_text())
    outdoor = list(B.SCOPE)
    ids, grp, J, layouts = load_em()
    scope = compute_scope(J, ids, set(outdoor), stub_warps, dropped_out)
    # FR names/ids already used by anything that is not ours
    fr_groups = json.loads((FR / "data/maps/map_groups.json").read_text())
    taken = {x for g, v in fr_groups.items() if g.startswith("gMapGroup") and g not in GROUPS for x in v}
    taken_ids = set()
    for x in taken:
        try:
            taken_ids.add(json.loads((FR / "data/maps" / x / "map.json").read_text())["id"])
        except Exception:
            pass
    RENAME = {n: "Hoenn" + n for n in scope if n in taken or J[n]["id"] in taken_ids}
    FRN = lambda n: RENAME.get(n, n)
    id_of = lambda n: "MAP_HOENN_" + J[n]["id"][4:] if n in RENAME else J[n]["id"]
    scope_ids = {J[n]["id"]: n for n in outdoor + scope}
    in_ids = {J[n]["id"]: n for n in scope}
    print("interiors", len(scope), "renamed", RENAME)
    # ---------------------------------------------------------------- tilesets
    used, assign = stage_tilesets(J, layouts, scope)
    # ---------------------------------------------------------------- FR vocab
    fr_gfx = B.fr_enum(FR / "include/constants/event_objects.h", "OBJ_EVENT_GFX_")
    fr_mov = B.fr_enum(FR / "include/constants/event_object_movement.h", "MOVEMENT_TYPE_")
    fr_species = B.fr_enum(FR / "include/constants/species.h", "SPECIES_")
    fr_items = B.fr_enum(FR / "include/constants/items.h", "ITEM_")
    fr_weather = B.fr_enum(FR / "include/constants/weather.h", "WEATHER_")
    fr_scene = B.fr_enum(FR / "include/constants/map_types.h", "MAP_BATTLE_SCENE_")
    fr_secs = {x["id"] for x in json.loads((FR / "src/data/region_map/region_map_sections.json").read_text())["map_sections"]}
    fr_flags_txt = (FR / "include/constants/flags.h").read_text()
    prev_hdr = (FR / FLAGS_HDR).read_text() if (FR / FLAGS_HDR).exists() else ""
    fr_flags_txt = fr_flags_txt.replace('#include "constants/flags_hoenn_interiors.h"', "")
    item_scripts = (EM / "data/scripts/item_ball_scripts.inc").read_text()
    wild_src = json.loads((EM / "src/data/wild_encounters.json").read_text())["wild_encounter_groups"][0]["encounters"]
    wild_by_map = {e["map"]: e for e in wild_src}
    lp = FR / "data/layouts/layouts.json"
    L = json.loads(lp.read_text())
    # ids/dirs already taken by the committed tree (vanilla FR + Hoenn outdoor).  Emerald's shared ids (LAYOUT_POKEMON_CENTER_1F, ...)
    # clash with vanilla FR's, so they are renamed LAYOUT_HOENN_* and written to Hoenn_* dirs.
    import subprocess
    mb = subprocess.run(["git", "merge-base", "HEAD", "v3"], cwd=str(FR), capture_output=True, text=True, check=True).stdout.strip()
    base = json.loads(subprocess.run(["git", "show", mb + ":data/layouts/layouts.json"], cwd=str(FR), capture_output=True, text=True, check=True).stdout)
    other_ldirs = {Path(x["blockdata_filepath"]).parent.name for x in base["layouts"] if "blockdata_filepath" in x}
    other_lids = {x.get("id") for x in base["layouts"]}

    flag_defs, seen_flag, next_flag = [], {}, FLAG_BASE
    def alloc(name, note):
        nonlocal next_flag
        assert next_flag <= FLAG_END, "out of flags 1300..1599"
        assert name not in seen_flag and not re.search(r"#define %s\b" % re.escape(name), fr_flags_txt), "flag name taken: " + name
        seen_flag[name] = next_flag
        flag_defs.append((name, next_flag, note))
        next_flag += 1
        return name

    # layouts -> files
    layouts_out, lay_name = {}, {}
    for lid, u in used.items():
        l = u["l"]
        lid2 = lid if lid not in other_lids else lid.replace("LAYOUT_", "LAYOUT_HOENN_", 1)
        ld = Path(l["blockdata_filepath"]).parent.name
        ld2 = ld if ld not in other_ldirs else "Hoenn_" + ld
        psym, ssym, newid = assign[lid]
        conv = B.block_mapper(newid)
        d = FR / "data/layouts" / ld2
        d.mkdir(parents=True, exist_ok=True)
        (d / "map.bin").write_bytes(b"".join(struct.pack("<H", v) for v in conv(u["blocks"])))
        (d / "border.bin").write_bytes(b"".join(struct.pack("<H", v) for v in conv(u["border"])))
        assert (l["width"] + 15) * (l["height"] + 14) <= 0x2800, "map too big for VMap: " + lid
        layouts_out[lid2] = {"id": lid2, "name": l["name"] if lid2 == lid else l["name"] + "_Hoenn", "width": l["width"], "height": l["height"],
                             "border_width": 2, "border_height": 2, "primary_tileset": psym, "secondary_tileset": ssym,
                             "border_filepath": "data/layouts/%s/border.bin" % ld2, "blockdata_filepath": "data/layouts/%s/map.bin" % ld2}
        lay_name[lid] = lid2

    # ---------------------------------------------------------------- map loop
    dropped, warps_out, wild_out, trainers, npcs, item_list, hidden_list = {}, {}, [], [], [], [], []
    problems, mech, maps_state = [], {}, {}
    sprite_unmapped = defaultdict(list)
    stub_users, oos_edges = [], defaultdict(set)
    elev_1f = "LilycoveCity_DepartmentStore_1F"
    elev = "LilycoveCity_DepartmentStoreElevator"
    elev_back = next(i for i, w in enumerate(J[elev_1f]["warp_events"]) if ids.get(w["dest_map"]) == elev)

    for n in scope:
        j = J[n]
        fn = FRN(n)
        ren = lambda s: re.sub(r"\b%s_" % re.escape(n), fn + "_", s) if fn != n else s
        scripts_src = (EM / "data/maps" / n / "scripts.inc").read_text()
        l = layouts[j["layout"]]
        kind = "house"
        if "Gym" in n:
            kind = "gym"
        if "PokemonCenter" in n:
            kind = "center"
        m = {"id": id_of(n), "name": fn, "layout": lay_name[l["id"]], "music": music(n, j, kind)}
        sec = j["region_map_section"]
        if sec not in fr_secs:
            problems.append("%s mapsec %s not in FR -> MAPSEC_ROUTE_114 (Desert Underpass has no Hoenn-page entry)" % (n, sec))
            sec = "MAPSEC_ROUTE_114"
        m["region_map_section"] = sec
        for k in ("requires_flash", "map_type", "allow_cycling", "allow_escaping", "allow_running", "show_map_name"):
            m[k] = j[k]
        m["weather"] = j["weather"] if j["weather"] in fr_weather else "WEATHER_NONE"
        if m["weather"] != j["weather"]:
            problems.append("%s weather %s -> WEATHER_NONE" % (n, j["weather"]))
        m["floor_number"] = 0
        bs = BATTLE_SCENE.get(j["battle_scene"], j["battle_scene"])
        m["battle_scene"] = bs if bs in fr_scene else ("MAP_BATTLE_SCENE_GYM" if kind == "gym" else "MAP_BATTLE_SCENE_NORMAL")
        rec = {"emerald_id": j["id"], "fr_name": fn, "emerald_music": j["music"], "connections": [], "objects": [], "bg_events": [],
               "coord_events": [], "map_scripts": B.script_commands(B.extract_block(scripts_src, n + "_MapScripts"))}
        conns = []
        for c in (j.get("connections") or []):
            if c["map"] in scope_ids and c["direction"] in ("up", "down", "left", "right"):
                c2 = dict(c)
                c2["map"] = id_of(scope_ids[c["map"]]) if c["map"] in in_ids else c["map"]
                conns.append(c2)
            else:
                rec["connections"].append({"dropped": c, "name": ids.get(c["map"])})
        if conns:
            m["connections"] = conns

        # ---------------- objects
        objs, want, needs_stub_flag, rock_i = [], [], False, 0
        on_transition = []
        for idx, o in enumerate(j.get("object_events", [])):
            gfx = o["graphics_id"].replace("OBJ_EVENT_GFX_", "")
            r = {"index": idx, "gfx": o["graphics_id"], "x": o["x"], "y": o["y"], "script": o["script"], "flag": o["flag"],
                 "trainer_type": o["trainer_type"], "movement_type": o["movement_type"], "sight": o["trainer_sight_or_berry_tree_id"]}
            port, why, cmds = B.classify_script(o["script"], scripts_src)
            if o["script"] not in ("EventScript_CutTree", "EventScript_RockSmash", "EventScript_StrengthBoulder"):
                r["commands"] = cmds
            frg = SPRITE_MAP.get(gfx, "__unknown__")
            if frg == "__unknown__" or frg is None or ("OBJ_EVENT_GFX_" + frg) not in fr_gfx:
                r["reason"] = ("sprite not in map table: " if frg == "__unknown__" else "no FR sprite for " if frg is None else "FR sprite missing: ") + gfx
                sprite_unmapped[o["graphics_id"]].append(n)
                rec["objects"].append(r)
                continue
            o2 = {k: v for k, v in o.items() if k != "local_id"}
            o2["type"] = "object"
            o2["graphics_id"] = "OBJ_EVENT_GFX_" + frg
            mt = B.MOVEMENT_FIX.get(o2["movement_type"], o2["movement_type"])
            if mt not in fr_mov:
                problems.append("%s object %d movement %s -> MOVEMENT_TYPE_FACE_DOWN" % (n, idx, mt))
                mt = "MOVEMENT_TYPE_FACE_DOWN"
            o2["movement_type"] = mt
            if gfx == "ITEM_BALL":
                fm = re.search(r"finditem (ITEM_\w+)(?:, (\d+))?", B.extract_block(item_scripts, o["script"]) or B.extract_block(scripts_src, o["script"]) or "")
                if fm:
                    fi = B.fr_item(fm.group(1), fr_items)
                    if fi != fm.group(1):
                        problems.append("%s item %s -> %s" % (n, fm.group(1), fi))
                    fm = (fi, fm.group(2)) if fi else None
                if not fm or fm[0] not in fr_items or o["flag"] == "0" or o["flag"] in seen_flag:
                    r["reason"] = "item ball unreadable / item missing in FR / no or duplicate flag: %s" % (fm[0] if fm else None)
                    rec["objects"].append(r)
                    continue
                fname = alloc(o["flag"], "%s %s" % (fn, fm[0]))
                o2["flag"] = fname
                o2["script"] = "%s_EventScript_Item%d" % (fn, idx)
                want.append((o2["script"], "item", (fm[0], fm[1] or "1")))
                item_list.append({"map": fn, "x": o["x"], "y": o["y"], "item": fm[0], "qty": fm[1] or "1", "flag": fname,
                                  "ext_flag_n": seen_flag[fname], "emerald_script": o["script"]})
                objs.append(o2)
                continue
            if gfx == "CUTTABLE_TREE":
                fname = alloc("FLAG_HOENN_CUT_TREE_%s_%d" % (re.sub(r"(?<!^)(?=[A-Z])", "_", fn).upper(), idx), "cut tree " + fn)
                o2["flag"], o2["script"] = fname, "EventScript_CutTree"
                objs.append(o2)
                continue
            if gfx == "BREAKABLE_ROCK":
                assert rock_i < 15, "too many rocks on " + n
                o2["flag"] = "FLAG_TEMP_%X" % (0x11 + rock_i)
                rock_i += 1
                o2["script"] = "EventScript_RockSmash"
                objs.append(o2)
                continue
            if gfx == "PUSHABLE_BOULDER":
                o2["flag"], o2["script"] = "0", "EventScript_StrengthBoulder"
                o2["movement_type"] = "MOVEMENT_TYPE_FACE_DOWN"
                objs.append(o2)
                continue
            if o["trainer_type"] != "TRAINER_TYPE_NONE":
                blk = B.extract_block(scripts_src, o["script"]) or ""
                tm = re.search(r"trainerbattle_\w+ (TRAINER_\w+)", blk)
                trainers.append({"map": fn, "index": idx, "x": o["x"], "y": o["y"], "gfx": o["graphics_id"], "fr_gfx": o2["graphics_id"],
                                 "movement_type": o["movement_type"], "sight": o["trainer_sight_or_berry_tree_id"],
                                 "trainer_const": tm.group(1) if tm else None, "emerald_script": o["script"],
                                 "trainer_type": o["trainer_type"], "elevation": o["elevation"]})
                o2.update({"trainer_type": "TRAINER_TYPE_NONE", "trainer_sight_or_berry_tree_id": "0",
                           "script": "Hoenn_EventScript_TrainerStub", "flag": B.TRAINER_STUB_FLAG})
                needs_stub_flag = True
                objs.append(o2)
                continue
            if o["flag"] != "0":
                r["reason"] = "story-flagged NPC (hide flag %s)" % o["flag"]
                rec["objects"].append(r)
                continue
            # nurse: FR's common nurse script
            if frg == "NURSE" and "PkmnCenterNurse" in (B.extract_block(scripts_src, o["script"]) or ""):
                o2["script"] = "%s_EventScript_Nurse" % fn
                want.append((o2["script"], "nurse", None))
                objs.append(o2)
                npcs.append({"map": fn, "index": idx, "x": o["x"], "y": o["y"], "gfx": o["graphics_id"], "fr_gfx": o2["graphics_id"],
                             "script": o["script"], "status": "wired", "note": "FR EventScript_PkmnCenterNurse (heals; no respawn point yet)"})
                continue
            # clerk: FR pokemart with the postgame list of Emerald Legacy
            if frg == "CLERK":
                marts = reachable_marts(scripts_src, o["script"])
                post = [x for x in marts if "PostGame" in x] or marts
                items = []
                if post:
                    pick = [x for x in post if "PostGame" in x] or post
                    for it in mart_items(scripts_src, pick[0]):
                        fi = B.fr_item(it, fr_items)
                        if fi:
                            items.append(fi)
                        else:
                            problems.append("%s mart item %s missing in FR" % (n, it))
                if items:
                    o2["script"] = "%s_EventScript_Clerk%d" % (fn, idx)
                    want.append((o2["script"], "clerk", (fn, idx, items)))
                    objs.append(o2)
                    npcs.append({"map": fn, "index": idx, "x": o["x"], "y": o["y"], "gfx": o["graphics_id"], "fr_gfx": o2["graphics_id"],
                                 "script": o["script"], "status": "wired", "note": "FR pokemart, %d items (EL postgame list %s)" % (len(items), post[0])})
                    continue
            if o["script"] in ("0x0", "NULL"):
                objs.append(o2)
                continue
            if port is not None:
                tb = B.text_block(scripts_src, port["text"])
                if tb is not None and PLOT_TEXT.search(tb):
                    why, tb = "plot text (Aqua/Magma/legend story) kept out of the postgame", None
                    port = None
                if tb is not None:
                    want.append((o["script"], "msgbox", (port, tb)))
                    objs.append(o2)
                    npcs.append({"map": fn, "index": idx, "x": o["x"], "y": o["y"], "gfx": o["graphics_id"], "fr_gfx": o2["graphics_id"],
                                 "script": o["script"], "status": "ported", "text_label": port["text"]})
                    continue
            if B.extract_block(scripts_src, o["script"]) is None:
                o2["script"] = "%s_EventScript_NpcStub%d" % (fn, idx)
            want.append((o2["script"], "stub", None))
            objs.append(o2)
            npcs.append({"map": fn, "index": idx, "x": o["x"], "y": o["y"], "gfx": o["graphics_id"], "fr_gfx": o2["graphics_id"],
                         "script": o["script"], "status": "stub", "reason": why, "commands": cmds})
        for o_ in objs:
            o_["script"] = ren(o_["script"])
        m["object_events"] = objs

        # ---------------- bg events
        bgs = []
        for idx, b in enumerate(j.get("bg_events", [])):
            if b["type"] == "sign":
                port, why, cmds = B.classify_script(b["script"], scripts_src)
                tb = B.text_block(scripts_src, port["text"]) if port else None
                if port and tb:
                    bgs.append(b)
                    want.append((b["script"], "msgbox", (port, tb)))
                elif b["script"] in B.COMMON_SIGNS:
                    b2 = dict(b)
                    b2["script"] = B.COMMON_SIGNS[b["script"]]
                    bgs.append(b2)
                else:
                    b2 = dict(b)
                    b2["script"] = "%s_EventScript_SignStub%d" % (fn, idx)
                    bgs.append(b2)
                    want.append((b2["script"], "sign_stub", None))
                    rec["bg_events"].append({"index": idx, "raw": b, "status": "stub", "stub_label": b2["script"],
                                             "reason": why or "text not plain", "commands": cmds})
            elif b["type"] == "hidden_item":
                fi = B.fr_item(b["item"], fr_items)
                if not fi:
                    rec["bg_events"].append({"index": idx, "type": "hidden_item", "reason": "item %s missing in FR" % b["item"]})
                    continue
                fname = alloc("FLAG_HHID_" + re.sub(r"^FLAG_(HIDDEN_ITEM_)?", "", b["flag"]), "hidden %s %s" % (fn, fi))
                bgs.append({"type": "hidden_item", "x": b["x"], "y": b["y"], "elevation": b["elevation"], "item": fi, "flag": fname,
                            "quantity": int(b.get("quantity") or 1), "underfoot": bool(b.get("underfoot"))})
                hidden_list.append({"map": fn, "x": b["x"], "y": b["y"], "item": fi, "flag": fname, "ext_flag_n": seen_flag[fname]})
            else:
                rec["bg_events"].append({"index": idx, "type": b["type"], "raw": b, "reason": "secret base: cut"})
        for b_ in bgs:
            if "script" in b_:
                b_["script"] = ren(b_["script"])
        m["bg_events"] = bgs
        for idx, c in enumerate(j.get("coord_events", [])):
            rec["coord_events"].append({"index": idx, "raw": c, "reason": "coord/plot script dropped",
                                        "commands": B.script_commands(B.extract_block(scripts_src, c.get("script", "")))})
        m["coord_events"] = []

        # ---------------- warps
        warps, wl = [], []
        for idx, wv in enumerate(j.get("warp_events", [])):
            dest = wv["dest_map"]
            wr = {"index": idx, "x": wv["x"], "y": wv["y"], "elevation": wv["elevation"], "emerald_dest_map": dest,
                  "emerald_dest_name": ids.get(dest), "emerald_dest_warp_id": wv["dest_warp_id"], "fr_index": idx}
            w2 = {"x": wv["x"], "y": wv["y"], "elevation": wv["elevation"]}
            if dest == "MAP_DYNAMIC":
                wr["kind"], wr["status"] = "elevator_dynamic", "real (Emerald MAP_DYNAMIC -> fixed Dept Store 1F; floor choice is a later script)"
                w2["dest_map"], w2["dest_warp_id"] = id_of(elev_1f), str(elev_back)
            elif dest in scope_ids:
                dn = scope_ids[dest]
                wr["kind"], wr["status"] = ("hoenn_interior" if dest in in_ids else "hoenn_outdoor"), "real"
                w2["dest_map"] = id_of(dn) if dest in in_ids else dest
                assert str(wv["dest_warp_id"]).isdigit(), (n, wv)
                w2["dest_warp_id"] = str(wv["dest_warp_id"])
            else:
                wr["kind"], wr["status"] = "out_of_scope_stub", "stub"
                w2["dest_map"], w2["dest_warp_id"] = STUB_ID, "0"
                stub_users.append((fn, idx, ids.get(dest)))
                oos_edges[ids.get(dest)].add(fn)
            wr["fr_dest_map"], wr["fr_dest_warp_id"] = w2["dest_map"], w2["dest_warp_id"]
            warps.append(w2)
            wl.append(wr)
        m["warp_events"] = warps
        maps_state[n] = m
        warps_out[fn] = wl

        # ---------------- scripts.inc
        out = ["%s_MapScripts::\n" % fn]
        if needs_stub_flag:
            out.append("\tmap_script MAP_SCRIPT_ON_TRANSITION, Hoenn_OnTransition_HideTrainerStubs\n")
        out.append("\t.byte 0\n\n")
        txt, seen = [], set()
        for lab, kd, arg in want:
            if lab in seen:
                continue
            seen.add(lab)
            if kd == "msgbox":
                port, tb = arg
                out.append("%s::\n\tmsgbox %s, %s\n\tend\n\n" % (ren(lab), ren(port["text"]), port["type"]))
                if tb not in txt:
                    txt.append(ren(tb))
            elif kd == "item":
                out.append("%s::\n\tfinditem %s%s\n\tend\n\n" % (lab, arg[0], "" if arg[1] == "1" else ", " + arg[1]))
            elif kd == "stub":
                out.append("%s::\n\tmsgbox Hoenn_Text_NpcStub, MSGBOX_NPC\n\tend\n\n" % ren(lab))
            elif kd == "sign_stub":
                out.append("%s::\n\tmsgbox Hoenn_Text_SignStub, MSGBOX_SIGN\n\tend\n\n" % lab)
            elif kd == "nurse":
                out.append("%s::\n\tlock\n\tfaceplayer\n\tcall EventScript_PkmnCenterNurse\n\trelease\n\tend\n\n" % lab)
            elif kd == "clerk":
                f_, i_, its = arg
                out.append("%s::\n\tgoto_if_questlog EventScript_ReleaseEnd\n\tlock\n\tfaceplayer\n\tmessage Text_MayIHelpYou\n\twaitmessage\n"
                           "\tpokemart %s_Mart_Items%d\n\tmsgbox Text_PleaseComeAgain\n\trelease\n\tend\n\n"
                           "\t.align 2\n%s_Mart_Items%d::\n%s\t.2byte ITEM_NONE\n\trelease\n\tend\n\n"
                           % (lab, f_, i_, f_, i_, "".join("\t.2byte %s\n" % x for x in its)))
        (FR / "data/maps" / fn).mkdir(parents=True, exist_ok=True)
        (FR / "data/maps" / fn / "scripts.inc").write_text("".join(out) + "\n".join(txt))
        dropped[fn] = rec

        # ---------------- wild
        e = wild_by_map.get(j["id"])
        if e:
            e2 = json.loads(json.dumps(e))
            e2["map"] = id_of(n)
            e2["base_label"] = "gHoenn" + e["base_label"][1:]
            for fld in ("land_mons", "water_mons", "rock_smash_mons", "fishing_mons"):
                for mon in e2.get(fld, {}).get("mons", []):
                    if mon["species"] not in fr_species:
                        problems.append("%s wild species %s missing in FR" % (n, mon["species"]))
            wild_out.append(e2)

    # ---------------------------------------------------------------- the stub map (shares OldaleTown_House1's layout)
    h1 = "OldaleTown_House1"
    hw = J[h1]["warp_events"][0]
    maps_state[STUB] = {
        "id": STUB_ID, "name": STUB, "layout": lay_name[J[h1]["layout"]], "music": "MUS_PALLET", "region_map_section": "MAPSEC_NONE",
        "requires_flash": False, "map_type": "MAP_TYPE_INDOOR", "allow_cycling": False, "allow_escaping": False, "allow_running": False,
        "show_map_name": False, "weather": "WEATHER_NONE", "floor_number": 0, "battle_scene": "MAP_BATTLE_SCENE_NORMAL",
        "object_events": [{"graphics_id": "OBJ_EVENT_GFX_OLD_MAN_1", "x": hw["x"] - 1, "y": hw["y"] - 3, "elevation": 3,
                           "movement_type": "MOVEMENT_TYPE_FACE_DOWN", "movement_range_x": 0, "movement_range_y": 0,
                           "trainer_type": "TRAINER_TYPE_NONE", "trainer_sight_or_berry_tree_id": "0",
                           "script": STUB + "_EventScript_Sign", "flag": "0", "type": "object"}],
        "bg_events": [], "coord_events": [],
        "warp_events": [{"x": hw["x"], "y": hw["y"], "elevation": hw["elevation"], "dest_map": STUB_EXIT[0], "dest_warp_id": STUB_EXIT[1]}]}
    (FR / "data/maps" / STUB).mkdir(parents=True, exist_ok=True)
    (FR / "data/maps" / STUB / "scripts.inc").write_text(
        "%s_MapScripts::\n\t.byte 0\n\n%s_EventScript_Sign::\n\tmsgbox %s_Text_Sign, MSGBOX_NPC\n\tend\n\n%s_Text_Sign:\n"
        "\t.string \"This door leads somewhere HOENN\\n\"\n\t.string \"has not opened yet.\\p\"\n\t.string \"Use the door to head back.$\"\n" % (STUB, STUB, STUB, STUB))
    for n, m in maps_state.items():
        nm = m["name"]
        (FR / "data/maps" / nm / "map.json").write_text(json.dumps(m, indent=2) + "\n")

    # ---------------------------------------------------------------- outdoor rewiring
    rewired, restored = [], []
    for n in outdoor:
        mp = FR / "data/maps" / n / "map.json"
        m = json.loads(mp.read_text())
        for r in stub_warps[n]:
            w = m["warp_events"][r["fr_index"]]
            if r["status"] == "placeholder":
                dest = r["emerald_dest_map"]
                if dest in in_ids:
                    dn = in_ids[dest]
                    w["dest_map"], w["dest_warp_id"] = id_of(dn), str(r["emerald_dest_warp_id"])
                    r["status"], r["kind"] = "real", "hoenn_interior"
                else:
                    w["dest_map"], w["dest_warp_id"] = STUB_ID, "0"
                    r["status"], r["kind"] = "stub", "out_of_scope_stub"
                    stub_users.append((n, r["index"], r["emerald_dest_name"]))
                    oos_edges[r["emerald_dest_name"]].add(n)
                r["fr_dest_map"], r["fr_dest_warp_id"] = w["dest_map"], w["dest_warp_id"]
                rewired.append((n, r["index"], r["status"], r["emerald_dest_name"]))
        # restore dropped connections whose target is now ported
        have = {(c["direction"], c["map"]) for c in m.get("connections", [])}
        for c in dropped_out[n]["connections"]:
            tgt = c.get("name")
            if tgt in scope:
                cc = dict(c["dropped"])
                cc["map"] = id_of(tgt)
                if (cc["direction"], cc["map"]) not in have:
                    m.setdefault("connections", []).append(cc)
                restored.append((n, tgt))
        # Emerald hidden items the outdoor job could not carry (v3 widened the packing)
        bgs = [b for b in m.get("bg_events", []) if not (b["type"] == "hidden_item" and str(b.get("flag", "")).startswith("FLAG_HHID_"))]
        for hi in hidden_out:
            if hi["map"] != n:
                continue
            fi = B.fr_item(hi["item"], fr_items)
            if not fi:
                problems.append("%s hidden item %s missing in FR" % (n, hi["item"]))
                continue
            fname = alloc("FLAG_HHID_" + re.sub(r"^FLAG_(HIDDEN_ITEM_)?", "", hi["flag"]), "hidden %s %s" % (n, fi))
            bgs.append({"type": "hidden_item", "x": hi["x"], "y": hi["y"], "elevation": hi["elevation"], "item": fi, "flag": fname,
                        "quantity": int(hi.get("quantity") or 1), "underfoot": bool(hi.get("underfoot"))})
            hidden_list.append({"map": n, "x": hi["x"], "y": hi["y"], "item": fi, "flag": fname, "ext_flag_n": seen_flag[fname]})
        m["bg_events"] = bgs
        mp.write_text(json.dumps(m, indent=2) + "\n")

    # ---------------------------------------------------------------- registrations
    L["layouts"] = [x for x in L["layouts"] if x.get("id") not in layouts_out] + list(layouts_out.values())
    lp.write_text(json.dumps(L, indent=2) + "\n")
    gp = FR / "data/maps/map_groups.json"
    G = json.loads(gp.read_text())
    names = [FRN(n) for n in scope] + [STUB]
    chunks = [names[i:i + GROUP_SIZE] for i in range(0, len(names), GROUP_SIZE)]
    assert len(chunks) <= len(GROUPS)
    for g_, ch in zip(GROUPS, chunks):
        if g_ not in G["group_order"]:
            G["group_order"].append(g_)
        G[g_] = ch
        assert len(ch) <= 127
    for nm, m in list(maps_state.items()):
        if m.get("connections") and m["name"] not in G["connections_include_order"]:
            G["connections_include_order"].append(m["name"])
    for nm in outdoor:
        if nm not in G["connections_include_order"]:
            G["connections_include_order"].append(nm)
    gp.write_text(json.dumps(G, indent=2) + "\n")
    (FR / "data/maps/hoenn_interior_map_scripts.inc").write_text("".join('\t.include "data/maps/%s/scripts.inc"\n' % nm for nm in names))
    es = FR / "data/event_scripts.s"
    t = es.read_text()
    line = '\t.include "data/maps/hoenn_interior_map_scripts.inc"\n'
    if line not in t:
        anchor = '\t.include "data/maps/hoenn_map_scripts.inc"\n'
        assert anchor in t
        es.write_text(t.replace(anchor, anchor + line, 1))
    wp = FR / "src/data/wild_encounters.json"
    W = json.loads(wp.read_text())
    ents = W["wild_encounter_groups"][0]["encounters"]
    have = {e["map"] for e in wild_out}
    ents[:] = [e for e in ents if e["map"] not in have] + wild_out
    wp.write_text(json.dumps(W, indent=2) + "\n")
    # flags header
    lines = ["// GENERATED by tools_hns/hoenn_interiors.py - Hoenn interior/cave flags (v3.0 Hoenn interiors job).\n",
             "// FLAG_EXT_GENERAL(%d..%d): item balls, cut trees, hidden items (interiors + the outdoor maps' Emerald hidden items).\n" % (FLAG_BASE, FLAG_END)]
    for fname, num, note in flag_defs:
        lines.append("#define %-52s FLAG_EXT_GENERAL(%d) // %s\n" % (fname, num, note))
    (FR / FLAGS_HDR).write_text("".join(lines))
    fl = FR / "include/constants/flags.h"
    t = fl.read_text()
    inc = '#include "%s"\n' % FLAGS_HDR.replace("include/", "")
    if inc not in t:
        idx = t.rindex("#endif")
        fl.write_text(t[:idx] + inc + "\n" + t[idx:])

    # ---------------------------------------------------------------- reports
    oos = {}
    for tgt, users in sorted(oos_edges.items()):
        oos[tgt] = {"family": family(tgt), "choice": "warp -> %s (stub; exit returns to Littleroot Town)" % STUB, "used_by": sorted(users)}
    fam = defaultdict(list)
    for nm, g in grp.items():
        if nm in scope or nm in outdoor:
            continue
        if DENY.match(nm) or re.search("|".join(r for r, _ in OOS_FAMILY), nm):
            fam[family(nm)].append(nm)
    B.write_json("interior_scope.json", {"interiors": scope, "renamed": RENAME, "out_of_scope_doors": oos,
                                          "out_of_scope_families": {k: len(v) for k, v in sorted(fam.items())},
                                          "restored_connections": restored})
    B.write_json("stub_warps.json", stub_warps)
    B.write_json("stub_warps_interiors.json", warps_out)
    B.write_json("trainers_interiors.json", trainers)
    B.write_json("npcs_interiors.json", npcs)
    B.write_json("item_balls_interiors.json", item_list)
    B.write_json("hidden_items_ported.json", hidden_list)
    B.write_json("dropped_scripts_interiors.json", dropped)
    B.write_json("sprite_unmapped_interiors.json", {k: sorted(set(v)) for k, v in sprite_unmapped.items()})
    (DOCS / "problems_interiors.txt").write_text("\n".join(problems) + "\n")
    summary = {"interiors": len(scope), "stub": 1, "groups": {g_: len(ch) for g_, ch in zip(GROUPS, chunks)}, "wild_tables": len(wild_out),
               "item_balls": len(item_list), "hidden_items_added": len(hidden_list),
               "hidden_interiors": sum(1 for h in hidden_list if h["map"] in [FRN(x) for x in scope]),
               "trainer_placeholders": len(trainers), "npcs": dict(Counter(x["status"] for x in npcs)),
               "warps": dict(Counter(w["status"] for ws in warps_out.values() for w in ws)),
               "outdoor_rewired": dict(Counter(x[2] for x in rewired)), "oos_doors": len(oos), "restored_connections": restored,
               "next_flag": next_flag, "problems": len(problems)}
    B.write_json("summary_interiors.json", summary)
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
