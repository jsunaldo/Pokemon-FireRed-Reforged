#!/usr/bin/env python3
"""Batch port of Emerald Legacy's Hoenn OUTDOOR maps into the FireRed worktree.  v3.0 Hoenn maps job.

Scope (50 maps): 16 towns/cities + Route101..Route134 (surface only; Underwater_* skipped).

Tilesets  every primary/secondary tileset the scope uses is converted by hoenn_port_tilesets.py's converters, but
          secondaries are PRUNED to the metatiles/tiles the in-scope layouts actually use, and split into parts when a
          pruned set still exceeds FR's 384 tile / 384 metatile secondary limits.  Block ids in the layouts are
          renumbered to match (secondary 512+i -> 640+newIndex).
Maps      layouts, header, Hoenn<->Hoenn connections (dive links dropped), wild tables, signs, plain NPCs, item balls
          (flags FLAG_EXT_GENERAL 1024..1279), cut trees / rocks (FLAG_TEMP_*), trainers as hidden placeholders,
          every warp into a not-yet-ported interior pointed at an FR placeholder interior (real dest recorded in json).
Reports   hoenn_maps/*.json (and a copy in docs/hoenn_maps/) for the interiors / trainers / NPC / mechanics jobs.
Usage     hoenn_batch.py [--tilesets] [--maps]   (default both)
Env       HOENN_FR is forced to this worktree.
"""
import argparse, json, os, re, struct, sys
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path

WT = Path(__file__).resolve().parent.parent
os.environ["HOENN_FR"] = str(WT)
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hoenn_port_tilesets as T

FR, EM, ROOT = T.FR, T.EM, T.ROOT
OUT = ROOT / "hoenn_maps"
DOCS = FR / "docs/hoenn_maps"
GROUP = "gMapGroup_Hoenn"

TOWNS = ["LittlerootTown", "OldaleTown", "PetalburgCity", "RustboroCity", "DewfordTown", "SlateportCity", "MauvilleCity",
         "VerdanturfTown", "FallarborTown", "LavaridgeTown", "FortreeCity", "LilycoveCity", "MossdeepCity",
         "SootopolisCity", "PacifidlogTown", "EverGrandeCity"]
SCOPE = TOWNS + ["Route%d" % i for i in range(101, 135)]

EXT_ITEM_BASE = 1024            # FLAG_EXT_GENERAL(1024..1279): item balls
EXT_ITEM_END = 1279
TRAINER_STUB_FLAG_N = 1280      # one shared "hide every trainer placeholder" flag (set by each map's OnTransition)
TRAINER_STUB_FLAG = "FLAG_HIDE_HOENN_TRAINER_STUBS"
FLAGS_HDR = "include/constants/flags_hoenn_maps.h"

# FR placeholder interiors, one per kind.  Outdoor warps into a not-yet-ported Hoenn interior point here.
PLACEHOLDER = {
    "house": ("MAP_VIRIDIAN_CITY_HOUSE", "0"),
    "center": ("MAP_VIRIDIAN_CITY_POKEMON_CENTER_1F", "0"),
    "mart": ("MAP_VIRIDIAN_CITY_MART", "0"),
    "gym": ("MAP_VIRIDIAN_CITY_GYM", "0"),
    "cave": ("MAP_MT_MOON_1F", "0"),
}
MUSIC = {"MAP_TYPE_TOWN": "MUS_PALLET", "MAP_TYPE_CITY": "MUS_CELADON", "MAP_TYPE_ROUTE": "MUS_ROUTE1",
         "MAP_TYPE_OCEAN_ROUTE": "MUS_SURF"}

# Emerald OBJ_EVENT_GFX_* -> FR graphics (suffix after OBJ_EVENT_GFX_).  None = no sensible FR sprite.
SPRITE_MAP = {
    "ITEM_BALL": "ITEM_BALL", "CUTTABLE_TREE": "CUT_TREE", "BREAKABLE_ROCK": "ROCK_SMASH_ROCK",
    "SWIMMER_F": "SWIMMER_F_WATER", "SWIMMER_M": "SWIMMER_M_WATER",
    "AQUA_MEMBER_M": "ROCKET_M", "AQUA_MEMBER_F": "ROCKET_F", "MAGMA_MEMBER_M": "ROCKET_M", "MAGMA_MEMBER_F": "ROCKET_F",
    "MAN_1": "MAN", "MAN_2": "MAN", "MAN_3": "MAN", "MAN_4": "MAN", "MAN_5": "MAN",
    "WOMAN_1": "WOMAN_1", "WOMAN_2": "WOMAN_2", "WOMAN_3": "WOMAN_3", "WOMAN_4": "WOMAN_1", "WOMAN_5": "WOMAN_2",
    "FISHERMAN": "FISHER", "MANIAC": "POKE_MANIAC", "EXPERT_M": "COOLTRAINER_M", "EXPERT_F": "COOLTRAINER_F",
    "NINJA_BOY": "BOY", "HIKER": "HIKER", "TWIN": "LITTLE_GIRL", "CAMPER": "CAMPER", "PICNICKER": "PICNICKER",
    "SAILOR": "SAILOR", "BLACK_BELT": "BLACK_BELT", "YOUNGSTER": "YOUNGSTER", "LASS": "LASS",
    "GIRL_1": "LASS", "GIRL_2": "BEAUTY", "GIRL_3": "LASS", "BOY_1": "BOY", "BOY_2": "BOY", "BOY_3": "BOY",
    "CAMERAMAN": "WORKER_M", "REPORTER_F": "WORKER_F", "POKEFAN_F": "WOMAN_3", "POKEFAN_M": "OLD_MAN_1",
    "CYCLING_TRIATHLETE_M": "BIKER", "CYCLING_TRIATHLETE_F": "CRUSH_GIRL", "RUNNING_TRIATHLETE_M": "BOY",
    "RUNNING_TRIATHLETE_F": "LASS", "FAT_MAN": "FAT_MAN", "GENTLEMAN": "GENTLEMAN", "BUG_CATCHER": "BUG_CATCHER",
    "SCOTT": "GENTLEMAN", "TUBER_F": "TUBER_F", "TUBER_M": "TUBER_M_LAND", "TUBER_M_SWIMMING": "TUBER_M_WATER",
    "MART_EMPLOYEE": "CLERK", "RICH_BOY": "GENTLEMAN", "OLD_MAN": "OLD_MAN_1", "OLD_WOMAN": "OLD_WOMAN",
    "LITTLE_BOY": "LITTLE_BOY", "LITTLE_GIRL": "LITTLE_GIRL", "SCHOOL_KID_M": "BOY", "BEAUTY": "BEAUTY",
    "HEX_MANIAC": "CHANNELER", "SCIENTIST_1": "SCIENTIST", "HOT_SPRINGS_OLD_WOMAN": "OLD_WOMAN", "MOM": "MOM",
    "DEVON_EMPLOYEE": "WORKER_M", "COOK": "CHEF", "WATTSON": "HOENN_WATTSON", "WALLACE": "HOENN_WALLACE",
    "GAMEBOY_KID": "GBA_KID", "PSYCHIC_M": "MAN", "STEVEN": "CROWN_STEVEN", "MAXIE": "NAVEL_MAXIE",
    "ARCHIE": "NAVEL_ARCHIE", "RIVAL_BRENDAN_NORMAL": "RS_BRENDAN", "RIVAL_MAY_NORMAL": "RS_MAY",
    "WALLY": "BOY", "PROF_BIRCH": "PROF_OAK", "FOSSIL": "FOSSIL",
    "JIRACHI": "JIRACHI", "GROUDON_SIDE": "GROUDON", "KYOGRE_SIDE": "KYOGRE", "RAYQUAZA": "RAYQUAZA",
    "RAIKOU": "RAIKOU", "CELEBI": "CELEBI", "PIKACHU": "PIKACHU",
    # no FR equivalent
    "BERRY_TREE": None, "KECLEON": None, "KECLEON_BRIDGE_SHADOW": None, "AZURILL": None, "AZUMARILL": None,
    "ZIGZAGOON_1": None, "ZIGZAGOON_2": None, "POOCHYENA": None, "TRUCK": None, "MR_BRINEYS_BOAT": None,
    "BIRCHS_BAG": None, "VAR_0": None, "VAR_1": None, "VAR_2": None, "VAR_3": None, "VAR_4": None,
}
# FR movement types that replace Emerald-only ones
MOVEMENT_FIX = {"MOVEMENT_TYPE_WALK_SLOWLY_IN_PLACE_RIGHT": "MOVEMENT_TYPE_WALK_IN_PLACE_RIGHT",
                "MOVEMENT_TYPE_WALK_SLOWLY_IN_PLACE_LEFT": "MOVEMENT_TYPE_WALK_IN_PLACE_LEFT"}
COMMON_SIGNS = {"Common_EventScript_ShowPokemartSign": "Hoenn_EventScript_PokemartSign",
                "Common_EventScript_ShowPokemonCenterSign": "Hoenn_EventScript_PokemonCenterSign"}
KEEP_EXTRA_FIELD_SPRITES = {"ITEM_BALL", "CUTTABLE_TREE", "BREAKABLE_ROCK"}


def write_json(name, obj):
    for d in (OUT, DOCS):
        d.mkdir(parents=True, exist_ok=True)
        (d / name).write_text(json.dumps(obj, indent=1, sort_keys=False) + "\n")


def fr_enum(path, prefix):
    return set(re.findall(r"#define (%s\w+)" % prefix, Path(path).read_text()))


# ======================================================================================= tilesets
def em_sym_dirs():
    g = (EM / "src/data/tilesets/graphics.h").read_text() + (EM / "src/graphics.c").read_text()
    return {"gTileset_" + m.group(1): (m.group(2), m.group(3)) for m in re.finditer(
        r'gTilesetTiles_(\w+)\[\] = INCBIN_U32\("data/tilesets/(\w+)/(\w+)/tiles\.4bpp\.lz"\)', g)}


def load_scope():
    layouts = {l["id"]: l for l in json.loads((EM / "data/layouts/layouts.json").read_text())["layouts"]}
    info = {}
    for n in SCOPE:
        j = json.loads((EM / "data/maps" / n / "map.json").read_text())
        l = layouts[j["layout"]]
        blk = [v for (v,) in struct.iter_unpack("<H", (EM / l["blockdata_filepath"]).read_bytes())]
        brd = [v for (v,) in struct.iter_unpack("<H", (EM / l["border_filepath"]).read_bytes())]
        info[n] = {"json": j, "layout": l, "blocks": blk, "border": brd,
                   "sec_used": sorted({v & 0x3FF for v in blk + brd if (v & 0x3FF) >= 512})}
    return info


def prune(ts, keep):
    """Pruned copy of an Emerald secondary tileset holding only metatiles `keep` (secondary indices, ascending)."""
    ntiles = len(ts.tiles)
    ref = set()
    for i in keep:
        for e in ts.metatiles[i]:
            t = e & 0x3FF
            if t >= 512 and t - 512 < ntiles:
                ref.add(t - 512)
    tl = sorted(ref)
    newidx = {o: n for n, o in enumerate(tl)}
    P = T.Tileset.__new__(T.Tileset)
    P.kind, P.name, P.dir = ts.kind, ts.name, ts.dir
    P.tiles = [ts.tiles[o] for o in tl]
    P.pals = ts.pals
    mts = []
    for i in keep:
        row = []
        for e in ts.metatiles[i]:
            t, hf, vf, p = T.entry_fields(e)
            if t >= 512:
                j = t - 512
                t = 512 + newidx.get(j, len(tl))     # dangling refs stay past the end (convert_secondary blanks them)
            row.append(T.make_entry(t, hf, vf, p))
        mts.append(row)
    P.metatiles = mts
    P.attrs = [ts.attrs[i] for i in keep]
    return P


def part_size(ts, used_union):
    keep = sorted(i - 512 for i in used_union)
    p = prune(ts, keep)
    return len(p.metatiles), len(p.tiles)


def partition(ts, items):
    """items: [(map, used set)].  Smallest number of parts (then smallest max) meeting the FR limits."""
    names = [n for n, _ in items]
    for k in (1, 2, 3, 4):
        best = None
        for assign in product(range(k), repeat=len(items)):
            if k > 1 and assign[0] != 0:
                continue
            parts = [set() for _ in range(k)]
            for (n, s), a in zip(items, assign):
                parts[a] |= s
            if any(not p for p in parts):
                continue
            sizes = [part_size(ts, p) for p in parts]
            if all(m <= T.FR_SECONDARY_METATILES and t <= T.FR_SECONDARY_TILES for m, t in sizes):
                score = max(max(m, t) for m, t in sizes)
                if best is None or score < best[0]:
                    best = (score, assign)
        if best:
            groups = [[] for _ in range(k)]
            for n, a in zip(names, best[1]):
                groups[a].append(n)
            return groups
    raise RuntimeError("cannot partition " + str(names))


def block_mapper(sec_ids_new):
    """sec_ids_new: dict old em id (512+i) -> new FR id."""
    def conv(blocks):
        out = []
        for v in blocks:
            mid = v & 0x3FF
            if mid >= 512:
                mid = sec_ids_new[mid]
            out.append((v & 0xFC00) | mid)
        return out
    return conv


def stage_tilesets(info):
    symdir = em_sym_dirs()
    prim = T.Tileset("primary", "general")
    entries, report = [], {"tilesets": {}}
    # primary
    pconv = T.convert_primary(prim)
    T.write_tileset("primary", "general", pconv, "General")
    entries.append({"kind": "primary", "dir": "general", "sym": "General"})
    report["tilesets"]["primary/general"] = pconv["info"]
    # secondaries
    by_sec = defaultdict(list)
    for n, d in info.items():
        assert d["layout"]["primary_tileset"] == "gTileset_General", (n, d["layout"]["primary_tileset"])
        by_sec[d["layout"]["secondary_tileset"]].append(n)
    # a layout whose pruned set is empty (Route130 = Cave) joins the Pacifidlog set (same ocean region)
    for sec in list(by_sec):
        if all(not info[n]["sec_used"] for n in by_sec[sec]):
            tgt = "gTileset_Pacifidlog"
            by_sec[tgt] += by_sec.pop(sec)
            report.setdefault("reassigned", {}).update({n: tgt for n in by_sec[tgt] if info[n]["layout"]["secondary_tileset"] == sec})
    assign = {}                                   # map -> (tileset sym, em id -> fr id)
    for sec, maps in sorted(by_sec.items()):
        kind, dname = symdir[sec]
        ts = T.Tileset(kind, dname)
        items = [(n, set(info[n]["sec_used"])) for n in maps]
        groups = partition(ts, items)
        suffixes = "abcd"
        for gi, g in enumerate(groups):
            used = sorted(set().union(*[set(info[n]["sec_used"]) for n in g]))
            keep = [i - 512 for i in used]
            assert all(k < len(ts.metatiles) for k in keep), (sec, "dangling metatile id in a layout")
            pruned = prune(ts, keep)
            conv = T.convert_secondary(pruned, prim)
            inf = conv["info"]
            assert inf["tile_limit_ok"] and inf["metatile_limit_ok"], (sec, gi, inf)
            name = dname if len(groups) == 1 else "%s_%s" % (dname, suffixes[gi])
            sym = "".join(w.capitalize() for w in name.split("_"))
            T.write_tileset("secondary", name, conv, sym)
            entries.append({"kind": "secondary", "dir": name, "sym": sym})
            newid = {512 + k: 640 + idx for idx, k in enumerate(keep)}
            for n in g:
                assign[n] = ("gTileset_Hoenn" + sym, newid)
            report["tilesets"]["secondary/" + name] = {
                "emerald": sec, "maps": g, "metatiles_in": len(ts.metatiles), "metatiles_out": len(conv["metatiles"]),
                "tiles_in": len(ts.tiles), "tiles_out": len(conv["tiles"]), "pals_used": inf["pals_used"],
                "pal_to_fr": {str(k): v for k, v in inf["pal_to_fr"].items()}, "dup_tiles": inf["dup_tiles"],
                "dangling_tile_refs": inf["dangling_tile_refs"], "merge": inf["merge"]}
            print("tileset", name, "maps", g, "metatiles", len(ts.metatiles), "->", len(conv["metatiles"]),
                  "tiles", len(ts.tiles), "->", len(conv["tiles"]), "pals", inf["pals_used"])
    T.regenerate_headers(entries)
    T.ensure_includes()
    write_json("tileset_report.json", report)
    return assign


# ======================================================================================= scripts / text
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
    if label in ("NULL", "0x0", "0"):
        return None, "no script", []
    blk = extract_block(scripts_src, label)
    if blk is None:
        return None, "script label not in map scripts.inc: " + label, []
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


def fr_labels():
    out = set()
    for q in list((FR / "data/scripts").glob("*.inc")) + list((FR / "data").glob("*.inc")) + [FR / "data/event_scripts.s"]:
        out |= set(re.findall(r"^(\w+)::", q.read_text(), re.M))
    return out


def fr_item(name, fr_items):
    """Emerald item constant -> FR constant (TMs/HMs are named by move in Emerald, by number+move in FR)."""
    if name in fr_items:
        return name
    m = re.match(r"ITEM_(TM|HM)_(\w+)$", name)
    if m:
        c = [x for x in fr_items if re.match(r"ITEM_%s\d+_%s$" % (m.group(1), re.escape(m.group(2))), x)]
        if len(c) == 1:
            return c[0]
    return None


def kind_of(dest, dungeon_ids):
    d = dest.upper()
    if "POKEMON_CENTER" in d:
        return "center"
    if "GYM" in d:
        return "gym"
    if "MART" in d:
        return "mart"
    if dest in dungeon_ids:
        return "cave"
    return "house"


# ======================================================================================= maps
def stage_maps(info, assign):
    fr_gfx = fr_enum(FR / "include/constants/event_objects.h", "OBJ_EVENT_GFX_")
    fr_mov = fr_enum(FR / "include/constants/event_object_movement.h", "MOVEMENT_TYPE_")
    fr_species = fr_enum(FR / "include/constants/species.h", "SPECIES_")
    fr_items = fr_enum(FR / "include/constants/items.h", "ITEM_")
    fr_flags_txt = (FR / "include/constants/flags.h").read_text()
    fr_secs = {x["id"] for x in json.loads((FR / "src/data/region_map/region_map_sections.json").read_text())["map_sections"]}
    fr_groups = json.loads((FR / "data/maps/map_groups.json").read_text())
    taken = {n for g, v in fr_groups.items() if g.startswith("gMapGroup") and g != GROUP for n in v}

    ids, em_groups = {}, {}
    mg = json.loads((EM / "data/maps/map_groups.json").read_text())
    for g in mg["group_order"]:
        for n in mg[g]:
            jp = EM / "data/maps" / n / "map.json"
            if jp.exists():
                jj = json.loads(jp.read_text())
                ids[jj["id"]] = n
                em_groups[jj["id"]] = g
    scope_ids = {info[n]["json"]["id"]: n for n in SCOPE}
    dungeon_ids = {jid for jid, g in em_groups.items() if g == "gMapGroup_Dungeons"}
    item_scripts = (EM / "data/scripts/item_ball_scripts.inc").read_text()
    frl = fr_labels()

    wild_src = json.loads((EM / "src/data/wild_encounters.json").read_text())["wild_encounter_groups"][0]["encounters"]
    wild_by_map = {e["map"]: e for e in wild_src}

    dropped, warps_out, hidden_items, trainers, npcs, item_list = {}, {}, [], [], [], []
    problems, mech, wild_out = [], {}, []
    sprite_unmapped = defaultdict(list)
    layouts_out, maps_state, warp_remap = {}, {}, {}
    next_flag = EXT_ITEM_BASE
    rock_n = {}
    flag_defs = []
    seen_flag_names = {}

    for n in SCOPE:
        assert n not in taken, "name clash with another map: " + n
        d = info[n]
        j = d["json"]
        l = d["layout"]
        scripts_src = (EM / "data/maps" / n / "scripts.inc").read_text()
        tsym, newid = assign[n]
        conv = block_mapper(newid)
        ldir_name = Path(l["blockdata_filepath"]).parent.name
        ldir = FR / "data/layouts" / ldir_name
        ldir.mkdir(parents=True, exist_ok=True)
        (ldir / "map.bin").write_bytes(b"".join(struct.pack("<H", v) for v in conv(d["blocks"])))
        (ldir / "border.bin").write_bytes(b"".join(struct.pack("<H", v) for v in conv(d["border"])))
        assert (l["width"] + 15) * (l["height"] + 14) <= 0x2800, "map too big for VMap: " + n
        layouts_out[l["id"]] = {
            "id": l["id"], "name": l["name"], "width": l["width"], "height": l["height"], "border_width": 2,
            "border_height": 2, "primary_tileset": "gTileset_HoennGeneral", "secondary_tileset": tsym,
            "border_filepath": "data/layouts/%s/border.bin" % ldir_name,
            "blockdata_filepath": "data/layouts/%s/map.bin" % ldir_name}

        m = {k: j[k] for k in ("id", "name", "layout")}
        m["music"] = MUSIC[j["map_type"]]
        assert j["region_map_section"] in fr_secs, (n, j["region_map_section"])
        m["region_map_section"] = j["region_map_section"]
        for k in ("requires_flash", "map_type", "allow_cycling", "allow_escaping", "allow_running", "show_map_name",
                  "weather", "battle_scene"):
            m[k] = j[k]
        m["floor_number"] = 0

        rec = {"emerald_id": j["id"], "emerald_music": j["music"], "connections": [], "objects": [], "bg_events": [],
               "coord_events": [], "map_scripts": script_commands(extract_block(scripts_src, n + "_MapScripts"))}
        conns = []
        for c in (j.get("connections") or []):
            if c["map"] in scope_ids and c["direction"] in ("up", "down", "left", "right"):
                conns.append(c)
            else:
                rec["connections"].append({"dropped": c, "name": ids.get(c["map"])})
        if conns:
            m["connections"] = conns

        # ---------------- objects
        objs, want, needs_stub_flag = [], [], False
        for idx, o in enumerate(j.get("object_events", [])):
            gfx = o["graphics_id"].replace("OBJ_EVENT_GFX_", "")
            r = {"index": idx, "gfx": o["graphics_id"], "x": o["x"], "y": o["y"], "script": o["script"],
                 "flag": o["flag"], "trainer_type": o["trainer_type"], "movement_type": o["movement_type"],
                 "sight": o["trainer_sight_or_berry_tree_id"]}
            port, why, cmds = classify_script(o["script"], scripts_src)
            if o["script"] == "EventScript_CutTree" or o["script"] == "EventScript_RockSmash":
                cmds = []
            else:
                r["commands"] = cmds
            frg = SPRITE_MAP.get(gfx, "__unknown__")
            if frg == "__unknown__":
                r["reason"] = "sprite not in map table: " + gfx
                sprite_unmapped[o["graphics_id"]].append(n)
                rec["objects"].append(r)
                continue
            if frg is None:
                r["reason"] = "no FR sprite for " + gfx
                sprite_unmapped[o["graphics_id"]].append(n)
                rec["objects"].append(r)
                continue
            if ("OBJ_EVENT_GFX_" + frg) not in fr_gfx:
                r["reason"] = "FR sprite missing: " + frg
                sprite_unmapped[o["graphics_id"]].append(n)
                rec["objects"].append(r)
                continue
            o2 = dict(o)
            o2["type"] = "object"
            o2["graphics_id"] = "OBJ_EVENT_GFX_" + frg
            mt = MOVEMENT_FIX.get(o2["movement_type"], o2["movement_type"])
            if mt not in fr_mov:
                problems.append("%s object %d movement %s -> MOVEMENT_TYPE_FACE_DOWN" % (n, idx, mt))
                mt = "MOVEMENT_TYPE_FACE_DOWN"
            o2["movement_type"] = mt
            # --- item balls
            if gfx == "ITEM_BALL":
                fm = re.search(r"finditem (ITEM_\w+)(?:, (\d+))?", extract_block(item_scripts, o["script"]) or
                               extract_block(scripts_src, o["script"]) or "")
                if fm:
                    fi = fr_item(fm.group(1), fr_items)
                    if fi != fm.group(1):
                        problems.append("%s item %s -> %s" % (n, fm.group(1), fi))
                    fm = (fi, fm.group(2)) if fi else None
                if not fm or fm[0] not in fr_items or o["flag"] == "0":
                    r["reason"] = "item ball script unreadable / item missing in FR: %s" % (fm[0] if fm else None)
                    rec["objects"].append(r)
                    continue
                fname = o["flag"]
                if fname in seen_flag_names:
                    r["reason"] = "duplicate item flag " + fname
                    rec["objects"].append(r)
                    continue
                if next_flag > EXT_ITEM_END:
                    raise RuntimeError("out of item flags (1024..1279)")
                if re.search(r"#define %s\b" % re.escape(fname), fr_flags_txt):
                    raise RuntimeError("flag name already in FR: " + fname)
                seen_flag_names[fname] = next_flag
                flag_defs.append((fname, next_flag, n, fm[0]))
                o2["flag"] = fname
                nitem = fm[1] or "1"
                want.append(("%s_EventScript_Item%d" % (n, idx), "item", (fm[0], nitem)))
                o2["script"] = "%s_EventScript_Item%d" % (n, idx)
                item_list.append({"map": n, "x": o["x"], "y": o["y"], "item": fm[0], "qty": nitem,
                                  "flag": fname, "ext_flag_n": next_flag, "emerald_script": o["script"]})
                next_flag += 1
                objs.append(o2)
                continue
            # --- cut trees (persistent flag, FR's SetCutTreePermanentlyRemoved) / rocks (temp flag, FR rocks regrow)
            if gfx == "CUTTABLE_TREE":
                if o["flag"].startswith("FLAG_HIDE_"):
                    fname = o["flag"]
                else:
                    fname = "FLAG_HOENN_CUT_TREE_%s_%d" % (re.sub(r"(?<!^)(?=[A-Z])", "_", n).upper(), idx)
                if fname in seen_flag_names or re.search(r"#define %s\b" % re.escape(fname), fr_flags_txt):
                    r["reason"] = "duplicate / existing flag " + fname
                    rec["objects"].append(r)
                    continue
                if next_flag > EXT_ITEM_END:
                    raise RuntimeError("out of ext flags (1024..1279)")
                seen_flag_names[fname] = next_flag
                flag_defs.append((fname, next_flag, n, "cut tree"))
                next_flag += 1
                o2["flag"] = fname
                o2["script"] = "EventScript_CutTree"
                objs.append(o2)
                continue
            if gfx == "BREAKABLE_ROCK":
                if not o["flag"].startswith("FLAG_TEMP_"):
                    o2["flag"] = "FLAG_TEMP_%X" % (0x11 + rock_n.setdefault(n, 0))
                    rock_n[n] += 1
                    problems.append("%s rock %d flag %s -> %s (rocks regrow in FR)" % (n, idx, o["flag"], o2["flag"]))
                o2["script"] = "EventScript_RockSmash"
                objs.append(o2)
                continue
            # --- trainers: hidden placeholders
            if o["trainer_type"] != "TRAINER_TYPE_NONE":
                blk = extract_block(scripts_src, o["script"]) or ""
                tm = re.search(r"trainerbattle_\w+ (TRAINER_\w+)", blk)
                trainers.append({"map": n, "index": idx, "x": o["x"], "y": o["y"], "gfx": o["graphics_id"], "fr_gfx": o2["graphics_id"],
                                 "movement_type": o["movement_type"], "sight": o["trainer_sight_or_berry_tree_id"],
                                 "trainer_const": tm.group(1) if tm else None, "emerald_script": o["script"],
                                 "trainer_type": o["trainer_type"], "elevation": o["elevation"]})
                o2["trainer_type"] = "TRAINER_TYPE_NONE"
                o2["trainer_sight_or_berry_tree_id"] = "0"
                o2["script"] = "Hoenn_EventScript_TrainerStub"
                o2["flag"] = TRAINER_STUB_FLAG
                needs_stub_flag = True
                objs.append(o2)
                continue
            # --- story-flagged NPCs are not ported (plot / hide flags)
            if o["flag"] != "0":
                r["reason"] = "story-flagged NPC (hide flag %s)" % o["flag"]
                rec["objects"].append(r)
                continue
            # --- plain NPCs
            if o["script"] in ("0x0", "NULL"):
                objs.append(o2)
                continue
            if port is not None:
                tb = text_block(scripts_src, port["text"])
                if tb is not None:
                    want.append((o["script"], "msgbox", (port, tb)))
                    objs.append(o2)
                    npcs.append({"map": n, "index": idx, "x": o["x"], "y": o["y"], "gfx": o["graphics_id"], "fr_gfx": o2["graphics_id"],
                                 "script": o["script"], "status": "ported", "text_label": port["text"]})
                    continue
            # stub text, original script kept in the list for the NPC job
            if extract_block(scripts_src, o["script"]) is None:
                if o["script"] in frl:
                    objs.append(o2)                 # shared FR script, reused as is
                    npcs.append({"map": n, "index": idx, "x": o["x"], "y": o["y"], "gfx": o["graphics_id"], "fr_gfx": o2["graphics_id"],
                                 "script": o["script"], "status": "fr_common_script"})
                    continue
                o2["script"] = "%s_EventScript_NpcStub%d" % (n, idx)
            want.append((o2["script"], "stub", None))
            objs.append(o2)
            npcs.append({"map": n, "index": idx, "x": o["x"], "y": o["y"], "gfx": o["graphics_id"], "fr_gfx": o2["graphics_id"],
                         "script": o["script"], "status": "stub", "reason": why, "commands": cmds})
        m["object_events"] = objs

        # ---------------- bg events
        bgs = []
        for idx, b in enumerate(j.get("bg_events", [])):
            if b["type"] == "sign":
                port, why, cmds = classify_script(b["script"], scripts_src)
                tb = text_block(scripts_src, port["text"]) if port else None
                if port and tb:
                    bgs.append(b)
                    want.append((b["script"], "msgbox", (port, tb)))
                elif b["script"] in COMMON_SIGNS:
                    b2 = dict(b)                    # Emerald's shared Pokemart / Pokemon Center sign scripts
                    b2["script"] = COMMON_SIGNS[b["script"]]
                    bgs.append(b2)
                elif b["script"] in frl and extract_block(scripts_src, b["script"]) is None:
                    bgs.append(b)                   # shared FR script: reuse as is
                    rec["bg_events"].append({"index": idx, "raw": b, "status": "fr_common_script", "script": b["script"]})
                else:
                    b2 = dict(b)
                    b2["script"] = "%s_EventScript_SignStub%d" % (n, idx)
                    bgs.append(b2)
                    want.append((b2["script"], "sign_stub", None))
                    rec["bg_events"].append({"index": idx, "raw": b, "status": "stub", "stub_label": b2["script"],
                                             "reason": why or "text not plain", "commands": cmds})
            elif b["type"] == "hidden_item":
                hidden_items.append({"map": n, "x": b["x"], "y": b["y"], "elevation": b["elevation"], "item": b.get("item"),
                                     "flag": b.get("flag"), "quantity": b.get("quantity"), "underfoot": b.get("underfoot")})
                rec["bg_events"].append({"index": idx, "type": "hidden_item", "reason": "FR hidden-item flags are 8-bit offsets of 1000 (65 free); not ported"})
            else:
                rec["bg_events"].append({"index": idx, "type": b["type"], "raw": b, "reason": "secret base: cut"})
        m["bg_events"] = bgs
        for idx, c in enumerate(j.get("coord_events", [])):
            rec["coord_events"].append({"index": idx, "raw": c, "reason": "coord/plot script dropped",
                                        "commands": script_commands(extract_block(scripts_src, c.get("script", "")))})
        m["coord_events"] = []

        # ---------------- warps
        warps, remap, wl = [], {}, []
        for idx, wv in enumerate(j.get("warp_events", [])):
            dest = wv["dest_map"]
            wr = {"index": idx, "x": wv["x"], "y": wv["y"], "elevation": wv["elevation"], "emerald_dest_map": dest,
                  "emerald_dest_name": ids.get(dest), "emerald_dest_warp_id": wv["dest_warp_id"]}
            remap[idx] = len(warps)
            if dest in scope_ids:
                wr["kind"], wr["status"] = "hoenn_outdoor", "real"
                warps.append({"x": wv["x"], "y": wv["y"], "elevation": wv["elevation"], "dest_map": dest, "dest_warp_id": wv["dest_warp_id"]})
            else:
                k = kind_of(dest, dungeon_ids)
                wr["kind"], wr["status"], wr["placeholder_dest"] = k, "placeholder", PLACEHOLDER[k][0]
                warps.append({"x": wv["x"], "y": wv["y"], "elevation": wv["elevation"], "dest_map": PLACEHOLDER[k][0], "dest_warp_id": PLACEHOLDER[k][1]})
            wr["fr_index"] = remap[idx]
            wl.append(wr)
        warp_remap[n] = remap
        m["warp_events"] = warps
        maps_state[n] = m
        warps_out[n] = wl

        # ---------------- scripts.inc
        out = ["%s_MapScripts::\n" % n]
        if needs_stub_flag:
            out.append("\tmap_script MAP_SCRIPT_ON_TRANSITION, Hoenn_OnTransition_HideTrainerStubs\n")
        out.append("\t.byte 0\n\n")
        txt, seen = [], set()
        for lab, kind, arg in want:
            if lab in seen:
                continue
            seen.add(lab)
            if kind == "msgbox":
                port, tb = arg
                out.append("%s::\n\tmsgbox %s, %s\n\tend\n\n" % (lab, port["text"], port["type"]))
                if tb not in txt:
                    txt.append(tb)
            elif kind == "item":
                out.append("%s::\n\tfinditem %s%s\n\tend\n\n" % (lab, arg[0], "" if arg[1] == "1" else ", " + arg[1]))
            elif kind == "stub":
                out.append("%s::\n\tmsgbox Hoenn_Text_NpcStub, MSGBOX_NPC\n\tend\n\n" % lab)
            elif kind == "sign_stub":
                out.append("%s::\n\tmsgbox Hoenn_Text_SignStub, MSGBOX_SIGN\n\tend\n\n" % lab)
        (FR / "data/maps" / n).mkdir(parents=True, exist_ok=True)
        (FR / "data/maps" / n / "scripts.inc").write_text("".join(out) + "\n".join(txt))
        dropped[n] = rec

        # ---------------- wild
        e = wild_by_map.get(j["id"])
        if e:
            e2 = json.loads(json.dumps(e))
            e2["base_label"] = "gHoenn" + e["base_label"][1:]
            for fld in ("land_mons", "water_mons", "rock_smash_mons", "fishing_mons"):
                for mon in e2.get(fld, {}).get("mons", []):
                    if mon["species"] not in fr_species:
                        problems.append("%s wild species %s missing in FR" % (n, mon["species"]))
            wild_out.append(e2)

    # second pass: warp index remap for Hoenn<->Hoenn warps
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

    # ---------------- flags header
    lines = ["// GENERATED by tools_hns/hoenn_batch.py - Hoenn outdoor map flags (v3.0 Hoenn maps job).\n",
             "// Item balls: FLAG_EXT_GENERAL(%d..%d).  Trainer placeholders: one shared hide flag, set by each map's OnTransition.\n"
             % (EXT_ITEM_BASE, EXT_ITEM_END)]
    for fname, num, mp, item in flag_defs:
        lines.append("#define %-48s FLAG_EXT_GENERAL(%d) // %s %s\n" % (fname, num, mp, item))
    lines.append("#define %-48s FLAG_EXT_GENERAL(%d) // all hidden trainer placeholders\n" % (TRAINER_STUB_FLAG, TRAINER_STUB_FLAG_N))
    (FR / FLAGS_HDR).write_text("".join(lines))
    fl = FR / "include/constants/flags.h"
    t = fl.read_text()
    inc = '#include "constants/flags_hoenn_maps.h"\n'
    if inc not in t:
        idx = t.rindex("#endif")
        fl.write_text(t[:idx] + inc + "\n" + t[idx:])

    # ---------------- common scripts
    (FR / "data/maps/hoenn_common_scripts.inc").write_text(
        "Hoenn_OnTransition_HideTrainerStubs::\n\tsetflag %s\n\tend\n\n"
        "Hoenn_EventScript_TrainerStub::\n\tmsgbox Hoenn_Text_NpcStub, MSGBOX_NPC\n\tend\n\n"
        "Hoenn_Text_NpcStub:\n\t.string \"It's been peaceful around HOENN\\n\"\n\t.string \"lately. Nobody misses the trouble.$\"\n\n"
        "Hoenn_Text_SignStub:\n\t.string \"There's nothing of interest here.$\"\n\n"
        "Hoenn_EventScript_PokemartSign::\n\tmsgbox Hoenn_Text_PokemartSign, MSGBOX_SIGN\n\tend\n\n"
        "Hoenn_EventScript_PokemonCenterSign::\n\tmsgbox Hoenn_Text_PokemonCenterSign, MSGBOX_SIGN\n\tend\n\n"
        "Hoenn_Text_PokemartSign:\n\t.string \"POKéMON MART$\"\n\n"
        "Hoenn_Text_PokemonCenterSign:\n\t.string \"POKéMON CENTER$\"\n" % TRAINER_STUB_FLAG)

    # ---------------- registrations
    lp = FR / "data/layouts/layouts.json"
    L = json.loads(lp.read_text())
    L["layouts"] = [x for x in L["layouts"] if x.get("id") not in layouts_out] + list(layouts_out.values())
    lp.write_text(json.dumps(L, indent=2) + "\n")
    gp = FR / "data/maps/map_groups.json"
    G = json.loads(gp.read_text())
    if GROUP not in G["group_order"]:
        G["group_order"].append(GROUP)
    G[GROUP] = list(SCOPE)
    assert len(SCOPE) <= 127
    for n in SCOPE:
        if n not in G["connections_include_order"]:
            G["connections_include_order"].append(n)
    gp.write_text(json.dumps(G, indent=2) + "\n")
    (FR / "data/maps/hoenn_map_scripts.inc").write_text(
        '\t.include "data/maps/hoenn_common_scripts.inc"\n' + "".join('\t.include "data/maps/%s/scripts.inc"\n' % n for n in SCOPE))
    es = FR / "data/event_scripts.s"
    t = es.read_text()
    line = '\t.include "data/maps/hoenn_map_scripts.inc"\n'
    if line not in t:
        anchor = '\t.include "data/maps/PalletTown/scripts.inc"\n'
        assert anchor in t
        es.write_text(t.replace(anchor, line + anchor, 1))
    wp = FR / "src/data/wild_encounters.json"
    W = json.loads(wp.read_text())
    ents = W["wild_encounter_groups"][0]["encounters"]
    have = {e["map"] for e in wild_out}
    ents[:] = [e for e in ents if e["map"] not in have] + wild_out
    wp.write_text(json.dumps(W, indent=2) + "\n")

    # ---------------- reports
    write_json("stub_warps.json", warps_out)
    write_json("dropped_scripts.json", dropped)
    write_json("trainers.json", trainers)
    write_json("npcs.json", npcs)
    write_json("item_balls.json", item_list)
    write_json("hidden_items.json", hidden_items)
    write_json("sprite_unmapped.json", {k: sorted(set(v)) for k, v in sprite_unmapped.items()})
    (OUT / "problems.txt").write_text("\n".join(problems) + "\n")
    DOCS.mkdir(parents=True, exist_ok=True)
    (DOCS / "problems.txt").write_text("\n".join(problems) + "\n")
    summary = {"maps": len(SCOPE), "wild_tables": len(wild_out), "item_balls": len(item_list), "trainer_placeholders": len(trainers),
               "npcs": dict(Counter(x["status"] for x in npcs)), "hidden_items_not_ported": len(hidden_items),
               "warps": dict(Counter(w["status"] for ws in warps_out.values() for w in ws)),
               "warp_kinds": dict(Counter(w["kind"] for ws in warps_out.values() for w in ws)),
               "next_item_flag": next_flag, "problems": len(problems)}
    write_json("summary.json", summary)
    print(json.dumps(summary, indent=1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tilesets", action="store_true")
    ap.add_argument("--maps", action="store_true")
    a = ap.parse_args()
    info = load_scope()
    assign = stage_tilesets(info)
    if not a.tilesets or a.maps:
        stage_maps(info, assign)


if __name__ == "__main__":
    main()
