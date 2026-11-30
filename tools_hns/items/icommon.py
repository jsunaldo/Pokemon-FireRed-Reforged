#!/usr/bin/env python3
"""Shared helpers for the v3-johto-items port. Python 3.9."""
import json, re, os, sys, struct
from pathlib import Path
HERE = Path(__file__).resolve().parent
WT = HERE.parent.parent
ROOT = WT.parent
sys.path.insert(0, str(WT / "tools_hns/npc"))
from common import load_map, layout_of, tile, parse_labels, decode_text  # noqa
DROPPED = ROOT / "hns_johto" / "dropped_scripts.json"
CL = Path(os.path.expanduser("~/Pokemon Legacy Sources/Pokemon_Crystal_Legacy"))

FR_ITEMS = set(re.findall(r"#define (ITEM_\w+)\s+\d+", (WT / "include/constants/items.h").read_text()))

# Emerald TM order (FR here uses Emerald TM table)
TM_NAMES = ["FOCUS_PUNCH","DRAGON_CLAW","WATER_PULSE","CALM_MIND","ROAR","TOXIC","HAIL","BULK_UP","BULLET_SEED","HIDDEN_POWER",
 "SUNNY_DAY","TAUNT","ICE_BEAM","BLIZZARD","HYPER_BEAM","LIGHT_SCREEN","PROTECT","RAIN_DANCE","GIGA_DRAIN","SAFEGUARD",
 "FRUSTRATION","SOLAR_BEAM","IRON_TAIL","THUNDERBOLT","THUNDER","EARTHQUAKE","RETURN","DIG","PSYCHIC","SHADOW_BALL",
 "BRICK_BREAK","DOUBLE_TEAM","REFLECT","SHOCK_WAVE","FLAMETHROWER","SLUDGE_BOMB","SANDSTORM","FIRE_BLAST","ROCK_TOMB","AERIAL_ACE",
 "TORMENT","FACADE","SECRET_POWER","REST","ATTRACT","THIEF","STEEL_WING","SKILL_SWAP","SNATCH","OVERHEAT"]
TM_BY_MOVE = {n: "ITEM_TM%02d" % (i + 1) for i, n in enumerate(TM_NAMES)}
TM_BY_MOVE["SOLARBEAM"] = TM_BY_MOVE["SOLAR_BEAM"]

# Gen 4+/unavailable HnS items -> FR item (None = drop)
HNS_ITEM_MAP = {"ITEM_BIG_NUGGET": "ITEM_NUGGET", "ITEM_EXP_SHARE_SMALL": None, "ITEM_MODEST_MINT": None,
                "ITEM_HM_FLASH": None, "ITEM_HM_FLY": None, "ITEM_HM_STRENGTH": None, "ITEM_HM_WATERFALL": None}

def hns_item(name):
    """HnS (Emerald-style) item name -> FR item constant or None"""
    if name in HNS_ITEM_MAP: return HNS_ITEM_MAP[name]
    m = re.match(r"ITEM_TM_(\w+)$", name)
    if m: return TM_BY_MOVE.get(m.group(1))
    return name if name in FR_ITEMS else None

# Crystal TM name -> Emerald-move TM
CL_TM_MOVES = ["DYNAMICPUNCH","HEADBUTT","CURSE","ROLLOUT","ROAR","TOXIC","ZAP_CANNON","ROCK_SMASH","PSYCH_UP","HIDDEN_POWER",
 "SUNNY_DAY","SWEET_SCENT","SNORE","BLIZZARD","HYPER_BEAM","ICY_WIND","PROTECT","RAIN_DANCE","GIGA_DRAIN","ENDURE",
 "FRUSTRATION","SOLARBEAM","IRON_TAIL","DRAGONBREATH","THUNDER","EARTHQUAKE","RETURN","DIG","PSYCHIC_M","SHADOW_BALL",
 "MUD_SLAP","DOUBLE_TEAM","ICE_PUNCH","SWAGGER","SLEEP_TALK","SLUDGE_BOMB","SANDSTORM","FIRE_BLAST","SWIFT","DEFENSE_CURL",
 "THUNDERPUNCH","DREAM_EATER","DETECT","REST","ATTRACT","THIEF","STEEL_WING","FIRE_PUNCH","FURY_CUTTER","NIGHTMARE"]
CL_ALIAS = {"MAX_ELIXER": "ITEM_MAX_ELIXIR", "ELIXER": "ITEM_ELIXIR", "TWISTEDSPOON": "ITEM_TWISTED_SPOON", "PARLYZ_HEAL": "ITEM_PARALYZE_HEAL",
            "NEVERMELTICE": "ITEM_NEVER_MELT_ICE", "SILVERPOWDER": "ITEM_SILVER_POWDER", "BLACKGLASSES": "ITEM_BLACK_GLASSES",
            "GOLD_BERRY": "ITEM_SITRUS_BERRY", "MYSTERYBERRY": "ITEM_LEPPA_BERRY", "MIRACLEBERRY": "ITEM_LUM_BERRY",   # Gen 2 berries -> closest Gen 3 berry
            "PRZCUREBERRY": "ITEM_CHERI_BERRY", "PSNCUREBERRY": "ITEM_PECHA_BERRY", "BURNT_BERRY": "ITEM_RAWST_BERRY", "ICE_BERRY": "ITEM_ASPEAR_BERRY",
            "BITTER_BERRY": "ITEM_PERSIM_BERRY", "MINT_BERRY": "ITEM_CHESTO_BERRY", "BERRY": "ITEM_ORAN_BERRY"}
def cl_item(name):
    """Crystal item name (no ITEM_ prefix) -> FR item or None"""
    if name.startswith("HM_"): return None
    if name.startswith("TM_"):
        mv = name[3:].replace("PSYCHIC_M", "PSYCHIC")
        return TM_BY_MOVE.get(mv)
    if name in CL_ALIAS: return CL_ALIAS[name]
    n = "ITEM_" + name
    return n if n in FR_ITEMS else None

_cl_dims = None
def cl_dims(mapname):
    """-> (w_steps, h_steps) of Crystal map"""
    global _cl_dims
    if _cl_dims is None:
        att = (CL / "data/maps/attributes.asm").read_text()
        cons = (CL / "constants/map_constants.asm").read_text()
        dim = {m.group(1): (int(m.group(2)), int(m.group(3))) for m in re.finditer(r"map_const (\w+),\s*(\d+),\s*(\d+)", cons)}
        _cl_dims = {}
        for m in re.finditer(r"map_attributes (\w+), (\w+),", att):
            if m.group(2) in dim:
                w, h = dim[m.group(2)]; _cl_dims[m.group(1)] = (w * 2, h * 2)
    return _cl_dims.get(mapname)

def cl_parse(mapname):
    p = CL / "maps" / (mapname + ".asm")
    t = p.read_text()
    out = {"balls": [], "hidden": [], "dims": cl_dims(mapname)}
    # labels -> item
    ballitem, hidden = {}, {}
    for m in re.finditer(r"^(\w+):\s*\n\s*itemball (\w+)(?:, (\d+))?", t, re.M):
        ballitem[m.group(1)] = (m.group(2), int(m.group(3) or 1))
    for m in re.finditer(r"^(\w+):\s*\n\s*hiddenitem (\w+), (\w+)", t, re.M):
        hidden[m.group(1)] = (m.group(2), m.group(3))
    for m in re.finditer(r"object_event\s+(\d+),\s*(\d+),.*?OBJECTTYPE_ITEMBALL, \d+, (\w+),", t):
        if m.group(3) in ballitem:
            it, q = ballitem[m.group(3)]
            out["balls"].append({"x": int(m.group(1)), "y": int(m.group(2)), "item": it, "qty": q})
    for m in re.finditer(r"bg_event\s+(\d+),\s*(\d+), BGEVENT_ITEM, (\w+)", t):
        if m.group(3) in hidden:
            out["hidden"].append({"x": int(m.group(1)), "y": int(m.group(2)), "item": hidden[m.group(3)][0]})
    return out

def drops():
    return json.loads(DROPPED.read_text())

HNS_LABEL_ALIAS = {"Shockwave": "ITEM_TM_SHOCK_WAVE", "SpellTag": "ITEM_SPELL_TAG"}
def item_from_label(label):
    """HnS ball scripts with no decoded body: guess the item from the label tail (e.g. ..._Item_MaxPotion)"""
    tail = label.split("_")[-1]
    if tail in HNS_LABEL_ALIAS: return HNS_LABEL_ALIAS[tail]
    snake = re.sub(r"(?<!^)(?=[A-Z])", "_", tail).upper()
    cand = "ITEM_" + snake
    return cand if cand in FR_ITEMS else None
