#!/usr/bin/env python3
"""hr1: restore Hoenn's Pokemon NPCs and people (Emerald Legacy -> v3). Run from the worktree root on a tree where data/maps,
include/constants/flags.h, vars.h and data/event_scripts.s have NOT yet been touched by this script (it appends; use git checkout to redo).
Writes: data/scripts/hr1_people.inc, appended objects in data/maps/*/map.json, MapScripts hooks in data/maps/*/scripts.inc,
FLAG_HR1_* in flags.h, VAR_HR1_GABBY_TY in vars.h, a text-change log (path in CHANGELOG below)."""
import re, os, sys, json, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib import *
CHANGELOG = "/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/hoennloss/hr1_text_changes.md"
SKIPLOG = []
CHANGES = []          # (where, old, new)
OBJS = {}             # v3 map -> list of new object dicts
SCRIPTS = []          # asm blocks
TEXTS = {}            # label -> lines
LOCALIDS = []         # (const, value)
MAPHOOKS = []         # (map, type, label)
FLAGS = []            # (name, comment)
DONE_LABELS = set()

# ---------------------------------------------------------------- flags
def _free_flags():
    used = set()
    for f in glob.glob(str(WT / "include/constants/*.h")):
        for l in open(f, encoding="utf-8"):
            code = l.split("//")[0]
            m = re.search(r"#define\s+\w+\s+FLAG_EXT_GENERAL\((\d+)\)", code)
            if m: used.add(int(m.group(1)))
    return [n for n in range(1133, 1280) if n not in used]
FREE = _free_flags()
FLAGNUM = {}
def flag(name, comment):
    if name in FLAGNUM: return name
    n = FREE.pop(0)
    FLAGNUM[name] = n; FLAGS.append((name, n, comment)); return name

# ---------------------------------------------------------------- EL objects
_elmaps = {}
def el_map(m):
    m = RENAMED.get(m, m)
    if m not in _elmaps: _elmaps[m] = json.load(open("%s/data/maps/%s/map.json" % (EL, m)))
    return _elmaps[m]
def el_obj(m, script=None, x=None, y=None, gfx=None, flag_=None):
    c = []
    for o in el_map(m)["object_events"]:
        if script is not None and o["script"] != script: continue
        if x is not None and (o["x"], o["y"]) != (x, y): continue
        if gfx is not None and o["graphics_id"] != "OBJ_EVENT_GFX_" + gfx: continue
        if flag_ is not None and o["flag"] != flag_: continue
        c.append(o)
    assert len(c) == 1, (m, script, x, y, gfx, flag_, len(c))
    return c[0]

def el_index(m, base):
    return el_map(m)["object_events"].index(base) + 1
_v3maps = {}
def v3(m):
    if m not in _v3maps: _v3maps[m] = json.load(open(str(WT) + "/data/maps/%s/map.json" % m, encoding="utf-8"))
    return _v3maps[m]
def add_obj(m, base, gfx, script=None, flag_=None, move=None, rngs=None):
    """append a restored object to v3 map m; returns its local id"""
    mj = v3(m)
    lid = len(mj["object_events"]) + len(OBJS.setdefault(m, [])) + 1
    o = dict(graphics_id=gfx, x=base["x"], y=base["y"], elevation=base["elevation"], movement_type=move or base["movement_type"],
             movement_range_x=base["movement_range_x"] if rngs is None else rngs[0], movement_range_y=base["movement_range_y"] if rngs is None else rngs[1],
             trainer_type="TRAINER_TYPE_NONE", trainer_sight_or_berry_tree_id="0", script=script if script is not None else base["script"],
             flag=flag_ if flag_ is not None else "0", type="object")
    if o["script"] in ("0x0", ""): o["script"] = "0x0"
    OBJS[m].append(o)
    assert lid <= 64, (m, lid)
    return lid

# ---------------------------------------------------------------- text
def T(m, label, repl=(), out=None, note=None):
    """emit the EL text `label` (verbatim; re-wrapped only when a line exceeds 200px). repl = [(old,new)] on the joined text"""
    out = out or label
    if out in TEXTS: return out
    raw = [x.replace("{KUN}", "") for x in string_lines(m, label)]   # {KUN} prints nothing in English; dropped so the width checker can read the lines
    joined = "".join(raw)
    if repl:
        new = joined
        for a, b in repl:
            assert a in new, (label, a)
            new = new.replace(a, b)
        CHANGES.append((out, joined, new, note or ""))
        raw = split_strings(new)
    lines, ch = fit_text(raw)
    if ch and not repl: CHANGES.append((out, "(wrapped to fit 200px; same words)", "", "reflow"))
    TEXTS[out] = lines
    return out

def emit_text(label, lines):
    return label + ":\n" + "\n".join('\t.string "%s"' % l for l in lines) + "\n"

# ---------------------------------------------------------------- closure copier (verbatim EL scripts, same labels)
SKIPTOK = ("SPECIES", "ITEM", "FLAG", "VAR", "TRAINER", "MUS", "SE_", "MSGBOX", "DIR_", "MOVEMENT", "B_", "CRY", "FADE", "FLDEFF", "METATILE", "LOCALID", "OBJ_EVENT", "TRUE", "FALSE", "YES", "NO", "MAPSEC", "MAP_")
def closure(m, label):
    mb = map_blocks(m); out = []; seen = set(); st = [label]
    while st:
        l = st.pop(0)
        if l in seen: continue
        seen.add(l)
        if l not in mb: continue
        out.append(l)
        for ln in mb[l]:
            for tok in re.findall(r"\b([A-Z][A-Za-z0-9]*_[A-Za-z0-9_]+)\b", ln):
                if tok in mb and tok not in seen and not tok.startswith(SKIPTOK): st.append(tok)
    return out
def next_lid(v):
    return len(v3(v)["object_events"]) + len(OBJS.get(v, [])) + 1
def el_localids(m):
    out = {}
    for l in open("%s/data/maps/%s/scripts.inc" % (EL, RENAMED.get(m, m)), encoding="utf-8"):
        mm = re.match(r"\.(?:set|equ)\s+(LOCALID_\w+),\s*(\d+)", l)
        if mm: out[mm.group(1)] = int(mm.group(2))
    return out
def copy_script(m, label, repl=None, drop=(), lid=None, v=None, el_idx=None):
    """copy EL script `label` and every map-local label it reaches. repl: {text_label: [(old,new)]}.
    LOCALID_x symbols that name this very object are rebound to its v3 local id as HR1_<map>_LOCALID_x."""
    repl = repl or {}
    for l in closure(m, label):
        if l in DONE_LABELS or l in drop: continue
        DONE_LABELS.add(l)
        body = block(m, l)
        if any(re.match(r"\s*\.string\b", x) for x in body):
            T(m, l, repl.get(l, ()))
            continue
        asm = [x for x in body if x.strip()]
        txt = "\n".join(asm)
        for tok in sorted(set(re.findall(r"\bLOCALID_[A-Z0-9_]+", txt))):
            if tok in ("LOCALID_PLAYER",): continue
            n = el_localids(m).get(tok)
            if n is None or lid is None or n != el_idx:
                raise SystemExit("script %s uses %s that is not this object (%s, el idx %s)" % (l, tok, n, el_idx))
            new = "HR1_%s_%s" % (v, tok)
            txt = re.sub(r"\b%s\b" % tok, new, txt)
            if new not in DONE_LABELS:
                DONE_LABELS.add(new); SCRIPTS.append(".set %s, %d\n" % (new, lid))
        SCRIPTS.append(l + "::\n" + txt + "\n")

def raw(s):
    SCRIPTS.append(s.strip("\n") + "\n")

# ---------------------------------------------------------------- gfx
MONGFX = {"ZIGZAGOON_1": "ZIGZAGOON", "ZIGZAGOON_2": "ZIGZAGOON", "SKITTY": "SKITTY", "AZUMARILL": "AZUMARILL", "AZURILL": "AZURILL", "WINGULL": "WINGULL",
          "KECLEON": "KECLEON", "POOCHYENA": "POOCHYENA", "SKITTY_DOLL": "SKITTY_DOLL", "SWABLU_DOLL": "SWABLU_DOLL", "PICHU_DOLL": "PICHU_DOLL",
          "TREECKO_DOLL": "TREECKO_DOLL", "TORCHIC_DOLL": "TORCHIC_DOLL", "MUDKIP_DOLL": "MUDKIP_DOLL", "PIKACHU_DOLL": "PIKACHU_DOLL",
          "VIGOROTH_CARRYING_BOX": "VIGOROTH_BOX", "VIGOROTH_FACING_AWAY": "VIGOROTH_AWAY"}
def mon_gfx(egfx): return "OBJ_EVENT_GFX_HRP_" + MONGFX[egfx.replace("OBJ_EVENT_GFX_", "")]

FINDINGS = json.load(open("/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/hoennloss/findings.json"))
TARGETS = [r for r in FINDINGS if r["class"] in ("POKEMON_NPC", "PERSON_LOST")]
def fr_gfx(t):
    s = t["sprite"]
    if s.startswith("firered_equiv:"): return s.split(":")[1]
    return mon_gfx(t["emerald_gfx"])
def target(m, x, y):
    c = [t for t in TARGETS if t["map"] == m and (t["x"], t["y"]) == (x, y)]
    return c

VAR_GT = "VAR_HR1_GABBY_TY"

# ================================================================= spec
SKIP_MAPS = {
    "LilycoveCity_ContestLobby": "CONTESTS (Blend Master / Pokeblock onlookers and the contest lobby crowd): owner left contests and the Berry Blender out",
    "LilycoveCity_PokemonTrainerFanClub": "TRAINER FAN CLUB (members, interviewer): the fan-club system is left out",
}
SKIP_LABELS = {
    "MossdeepCity_StevensHouse_EventScript_Letter": "Steven's letter: unused RS leftover in Emerald too (invisible object, never reachable); v3's Steven scene lives in hoenn_cast.inc",
    "SlateportCity_EventScript_Ty": "Slateport Gabby & Ty interviewing CAPT. STERN: Stern's sub-launch event is not in v3 (no Stern object in Slateport); their battles ARE restored on Routes 111/118/120",
    "SlateportCity_EventScript_Gabby": "same (Stern interview cameo)",
    "SlateportCity_Harbor_EventScript_FatMan": "line is about CAPT. STERN's ocean-floor exploration, which is not in v3",
    "SlateportCity_OceanicMuseum_1F_EventScript_Reporter": "TV INTERVIEW (Recent Happenings / TV system) is left out",
    "LilycoveCity_LilycoveMuseum_2F_EventScript_RichBoy": "only line is about paintings of the PLAYER's POKEMON, i.e. contest winners (contests left out)",
    "VerdanturfTown_WandasHouse_EventScript_Wally": "speech follows the Mauville Wally battle, which v3 does not have (Wally's v3 scenes are in hoenn_cast.inc)",
    "RusturfTunnel_EventScript_Peeko": "Peeko in the tunnel is the AQUA-kidnapping story beat; Peeko is restored at Mr. Briney's house",
    "SafariZone_South_EventScript_ConstructionWorker1": "construction workers only exist while the expansion is closed; v3's Safari expansion is open (attendant restored)",
    "SafariZone_South_EventScript_ConstructionWorker2": "same",
    "Route119_WeatherInstitute_2F_EventScript_InstituteWorker3": "RAIKOU lightning-search quest (Emerald Legacy postgame beast hunt, uses flags/Dive/Battle Frontier v3 does not have)",
    "Route119_WeatherInstitute_2F_EventScript_InstituteWorker4": "ENTEI seismic-search quest (same)",
}
SKIP_FLAGS = {
    "FLAG_HIDE_ROUTE_101_ZIGZAGOON": "Zigzagoon of the Birch-rescue cutscene (object only used by the opening cutscene)",
    "FLAG_HIDE_PETALBURG_WOODS_DEVON_EMPLOYEE": "Devon employee of the Petalburg Woods Aqua-grunt cutscene (no script of its own)",
    "FLAG_HIDE_RUSTBORO_CITY_SCIENTIST": "Devon scientist of the Rustboro goods-theft cutscene (no script of its own)",
    "FLAG_HIDE_LILYCOVE_HARBOR_FERRY_SAILOR": "ferry sailor appears only inside the scripted S.S. TIDAL / Seagallop boardings, which v3 handles in region_link.inc",
    "FLAG_HIDE_LILYCOVE_HARBOR_EVENT_TICKET_TAKER": "event-ticket island ferry attendant (event tickets are left out)",
    "FLAG_HIDE_ROUTE_120_KECLEON_BRIDGE_SHADOW": "reflection-palette copy of the bridge Kecleon: FR has no reflective object palette for it; the bridge Kecleon itself is restored",
}

def find_base(t):
    m = t["map"]; egfx = t["emerald_gfx"].replace("OBJ_EVENT_GFX_", "")
    lab = t["label"]
    script = lab if "_EventScript_" in lab or lab.startswith(("Common_", "CableClub_")) else None
    fl = t["flag"] if t["flag"] not in ("0", 0, "") else None
    for kw in (dict(script=script, flag_=fl), dict(script=script), dict(flag_=fl), {}):
        try:
            return el_obj(m, x=t["x"], y=t["y"], gfx=egfx, **kw)
        except AssertionError:
            continue
    raise SystemExit("no EL object for %s" % t)

# ---- shared pieces ------------------------------------------------------------------------------------
def pc_2f(t, base):
    v = t["v3map"]
    if base["script"] == "Common_EventScript_WirelessClubAttendant":
        add_obj(v, base, "OBJ_EVENT_GFX_CABLE_CLUB_RECEPTIONIST", script="Common_EventScript_WirelessClubAttendant", flag_="0")
    else:
        add_obj(v, base, "OBJ_EVENT_GFX_MG_DELIVERYMAN", script="CableClub_EventScript_MysteryGiftMan", flag_="FLAG_HIDE_MG_DELIVERYMEN")
        MAPHOOKS.append((v, "MAP_SCRIPT_ON_TRANSITION", "CableClub_OnTransition"))   # shows/hides the MG man, same as Kanto's 2F

def mon(t, base, script=None):
    v = t["v3map"]; m = t["map"]
    s = script or base["script"]
    if s not in ("0x0", ""): copy_script(m, s, lid=next_lid(v), v=v, el_idx=el_index(m, base))
    add_obj(v, base, mon_gfx(base["graphics_id"]), script=s)

def simple_npc(t, base, repl=None):
    v = t["v3map"]; m = t["map"]
    copy_script(m, base["script"], repl, lid=next_lid(v), v=v, el_idx=el_index(m, base))
    add_obj(v, base, fr_gfx(t), flag_="0")

# ---- Kecleons -----------------------------------------------------------------------------------------
KECLEON_DONE = [False]
def kecleon_common():
    if KECLEON_DONE[0]: return
    KECLEON_DONE[0] = True
    T("Route120", "Kecleon_Text_SomethingUnseeable"); T("Route120", "Kecleon_Text_WantToUseDevonScope"); T("Route120", "Kecleon_Text_UseDevonScopeMonAttacked")
    raw("""
@ Invisible KECLEON blockers (Routes 119/120): "Something unseeable is in the way." until the player has the DEVON SCOPE, then a wild KECLEON fight.
@ Same flow as Emerald's data/scripts/kecleon.inc; FR's catch handling is FLAG_SYS_SPECIAL_WILD_BATTLE + the map's OnResume (like Route 12's Snorlax).
HR1_EventScript_Kecleon::
	lock
	faceplayer
	checkitem ITEM_DEVON_SCOPE
	goto_if_eq VAR_RESULT, TRUE, HR1_EventScript_AskUseDevonScope
	msgbox Kecleon_Text_SomethingUnseeable, MSGBOX_DEFAULT
	release
	end

HR1_EventScript_AskUseDevonScope::
	msgbox Kecleon_Text_WantToUseDevonScope, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, HR1_EventScript_BattleKecleon
	release
	end

HR1_EventScript_BattleKecleon::
	msgbox Kecleon_Text_UseDevonScopeMonAttacked, MSGBOX_DEFAULT
	closemessage
	applymovement VAR_LAST_TALKED, Common_Movement_FacePlayer
	waitmovement 0
	applymovement VAR_LAST_TALKED, HR1_Movement_KecleonAppears
	waitmovement 0
	waitse
	playmoncry SPECIES_KECLEON, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_KECLEON, 30
	setflag FLAG_SYS_SPECIAL_WILD_BATTLE
	dowildbattle
	clearflag FLAG_SYS_SPECIAL_WILD_BATTLE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, HR1_EventScript_RemoveKecleon
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, HR1_EventScript_RemoveKecleon
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, HR1_EventScript_RemoveKecleon
	release
	end

HR1_EventScript_RemoveKecleon::
	removeobject VAR_LAST_TALKED
	release
	end

HR1_Movement_KecleonAppears:
	set_visible
	delay_4
	set_invisible
	delay_4
	set_visible
	delay_4
	set_invisible
	delay_4
	set_visible
	delay_8
	set_invisible
	delay_8
	set_visible
	delay_8
	set_invisible
	delay_8
	set_visible
	delay_16
	set_invisible
	delay_16
	set_visible
	step_end

@ After a caught KECLEON the field script is gone; this OnResume removes the object that was talked to (Routes 119/120).
HR1_KecleonOnResume::
	call_if_set FLAG_SYS_SPECIAL_WILD_BATTLE, HR1_EventScript_TryRemoveKecleon
	end

HR1_EventScript_TryRemoveKecleon::
	removeobject VAR_LAST_TALKED
	return
""")

def kecleon_blocker(t, base):
    kecleon_common()
    v = t["v3map"]; m = t["map"]
    n = re.search(r"(Kecleon\d)", base["script"]).group(1)
    fl = flag("FLAG_HR1_HIDE_%s_%s" % ("R120" if v == "Route120" else "R119", n.upper()), "%s invisible KECLEON blocker %s (set when it is removed)" % (v, n))
    label = "%s_EventScript_%s" % (v, n)
    raw("%s::\n\tgoto HR1_EventScript_Kecleon\n\tend\n" % label)
    add_obj(v, base, "OBJ_EVENT_GFX_HRP_KECLEON", script=label, flag_=fl)
    MAPHOOKS.append((v, "MAP_SCRIPT_ON_RESUME", "HR1_KecleonOnResume"))

def kecleon_fortree(t, base):
    kecleon_common()
    v = t["v3map"]; m = t["map"]
    fl = flag("FLAG_HR1_HIDE_FORTREE_KECLEON", "Fortree City invisible KECLEON (set when the DEVON SCOPE sends it fleeing)")
    for l in ("FortreeCity_Text_SomethingUnseeable", "FortreeCity_Text_UnseeableUseDevonScope", "FortreeCity_Text_UsedDevonScopePokemonFled"):
        T(m, l)
    raw("""
FortreeCity_EventScript_Kecleon::
	lock
	faceplayer
	checkitem ITEM_DEVON_SCOPE
	goto_if_eq VAR_RESULT, TRUE, FortreeCity_EventScript_AskUseDevonScope
	msgbox FortreeCity_Text_SomethingUnseeable, MSGBOX_DEFAULT
	release
	end

FortreeCity_EventScript_AskUseDevonScope::
	msgbox FortreeCity_Text_UnseeableUseDevonScope, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, FortreeCity_EventScript_UseDevonScope
	release
	end

FortreeCity_EventScript_UseDevonScope::
	msgbox FortreeCity_Text_UsedDevonScopePokemonFled, MSGBOX_DEFAULT
	closemessage
	applymovement VAR_LAST_TALKED, HR1_Movement_KecleonAppears
	waitmovement 0
	waitse
	playmoncry SPECIES_KECLEON, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	applymovement VAR_LAST_TALKED, FortreeCity_Movement_KecleonFlee
	waitmovement 0
	removeobject VAR_LAST_TALKED
	release
	end

FortreeCity_Movement_KecleonFlee:
	walk_right
	step_end
""")
    add_obj(v, base, "OBJ_EVENT_GFX_HRP_KECLEON", script="FortreeCity_EventScript_Kecleon", flag_=fl)

def bridge_kecleon(t, base):
    kecleon_common()
    v = t["v3map"]
    fl = flag("FLAG_HR1_HIDE_R120_KECLEON_BRIDGE", "Route 120 bridge invisible KECLEON (set when Steven's DEVON SCOPE demonstration removes it)")
    LOC["bridge"] = add_obj(v, base, "OBJ_EVENT_GFX_HRP_KECLEON", script="Route120_EventScript_BridgeKecleon", flag_=fl)
    raw("Route120_EventScript_BridgeKecleon::\n\tmsgbox Kecleon_Text_SomethingUnseeable, MSGBOX_NPC\n\tend\n")
LOC = {}

def steven(t, base):
    kecleon_common()
    v = t["v3map"]; m = "Route120"
    fl = flag("FLAG_HR1_HIDE_R120_STEVEN", "Route 120 STEVEN (set when he has handed over the DEVON SCOPE and left; also tells OnLoad to clear the bridge)")
    steven_id = add_obj(v, base, "OBJ_EVENT_GFX_CROWN_STEVEN", script="Route120_EventScript_Steven", flag_=fl)
    LOC["steven"] = steven_id
    edits = {
      "Route120_Text_StevenGreeting": [("It's been a while.", "It's been a while.")],
    }
    R = lambda lab, *r: T(m, lab, list(r)) if r else T(m, lab)
    R("Route120_Text_StevenGreeting"); R("Route120_Text_StevenIllWaitHere"); R("Route120_Text_StevenReadyForBattle")
    R("Route120_Text_StevenShowMeYourPower"); R("Route120_Text_StevenUsedDevonScope")
    R("Route120_Text_StevenGiveDevonScope", ("since I first met you in DEWFORD.", "since I first met you."))
    R("Route120_Text_StevenGoodbye")
    raw("""
@ Route 120 bridge: STEVEN shows the DEVON SCOPE on the bridge KECLEON, then hands the scope over (Emerald's Route120_EventScript_Steven).
@ FR has no NPC-flight effect for him, so he leaves with a fade. The bridge tiles are Emerald's own setmetatile swap (v3 metatile ids).
.set HR1_LOCALID_R120_BRIDGE_KECLEON, %d
.set HR1_LOCALID_R120_STEVEN, %d

Route120_EventScript_Steven::
	lock
	faceplayer
	goto_if_set FLAG_HR1_NOT_READY_FOR_BATTLE_R120, Route120_EventScript_StevenAskReadyForBattle
	msgbox Route120_Text_StevenGreeting, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Route120_EventScript_StevenNotReady
	goto Route120_EventScript_StevenBattleKecleon
	end

Route120_EventScript_StevenNotReady::
	msgbox Route120_Text_StevenIllWaitHere, MSGBOX_DEFAULT
	setflag FLAG_HR1_NOT_READY_FOR_BATTLE_R120
	release
	end

Route120_EventScript_StevenAskReadyForBattle::
	msgbox Route120_Text_StevenReadyForBattle, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Route120_EventScript_StevenNotReady
	goto Route120_EventScript_StevenBattleKecleon
	end

Route120_EventScript_StevenBattleKecleon::
	msgbox Route120_Text_StevenShowMeYourPower, MSGBOX_DEFAULT
	closemessage
	call_if_eq VAR_FACING, DIR_NORTH, Route120_EventScript_PlayerApproachKecleonNorth
	call_if_eq VAR_FACING, DIR_WEST, Route120_EventScript_PlayerApproachKecleonWest
	applymovement HR1_LOCALID_R120_STEVEN, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	delay 20
	msgbox Route120_Text_StevenUsedDevonScope, MSGBOX_DEFAULT
	closemessage
	applymovement HR1_LOCALID_R120_BRIDGE_KECLEON, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	applymovement HR1_LOCALID_R120_BRIDGE_KECLEON, HR1_Movement_KecleonAppears
	waitmovement 0
	waitse
	playmoncry SPECIES_KECLEON, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_KECLEON, 30
	setflag FLAG_SYS_SPECIAL_WILD_BATTLE
	dowildbattle
	clearflag FLAG_SYS_SPECIAL_WILD_BATTLE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, Route120_EventScript_RemoveBridgeKecleonPostBattle
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, Route120_EventScript_RemoveBridgeKecleonPostBattle
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, Route120_EventScript_RemoveBridgeKecleonPostBattle
	goto Route120_EventScript_StevenGiveDevonScope
	end

Route120_EventScript_RemoveBridgeKecleonPostBattle::
	fadescreen FADE_TO_BLACK
	removeobject HR1_LOCALID_R120_BRIDGE_KECLEON
	fadescreen FADE_FROM_BLACK
	goto Route120_EventScript_StevenGiveDevonScope
	end

Route120_EventScript_StevenGiveDevonScope::
	applymovement HR1_LOCALID_R120_STEVEN, Common_Movement_WalkInPlaceFasterDown
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	msgbox Route120_Text_StevenGiveDevonScope, MSGBOX_DEFAULT
	giveitem ITEM_DEVON_SCOPE
	msgbox Route120_Text_StevenGoodbye, MSGBOX_DEFAULT
	closemessage
	applymovement HR1_LOCALID_R120_STEVEN, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	delay 50
	fadescreen FADE_TO_BLACK
	removeobject HR1_LOCALID_R120_STEVEN
	call Route120_EventScript_SetBridgeClearMetatiles
	special DrawWholeMapView
	fadescreen FADE_FROM_BLACK
	release
	end

Route120_EventScript_SetBridgeClearMetatiles::
	setmetatile 13, 15, 0x2FD, FALSE
	setmetatile 12, 16, 0x305, FALSE
	setmetatile 12, 17, 0x0A1, FALSE
	setmetatile 13, 17, 0x0A1, FALSE
	return

Route120_EventScript_PlayerApproachKecleonNorth::
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	return

Route120_EventScript_PlayerApproachKecleonWest::
	applymovement LOCALID_PLAYER, Route120_Movement_ApproachKecleonWest
	waitmovement 0
	return

Route120_Movement_ApproachKecleonWest:
	walk_down
	walk_left
	step_end

@ OnLoad: once Steven has left, the bridge is drawn clear (Emerald: call_if_set FLAG_RECEIVED_DEVON_SCOPE, SetBridgeClearMetatiles)
HR1_Route120_OnLoad::
	call_if_set FLAG_HR1_HIDE_R120_STEVEN, Route120_EventScript_SetBridgeClearMetatiles
	return
""" % (LOC["bridge"], steven_id))
    flag("FLAG_HR1_NOT_READY_FOR_BATTLE_R120", "Steven asked 'ready for battle?' and the player said no (Emerald FLAG_NOT_READY_FOR_BATTLE_ROUTE_120)")

# ---- Gabby & Ty ---------------------------------------------------------------------------------------
GT_LOC = {  # (map, battle suffix) -> hide flag name
    ("Route111", 1): "R111_1", ("Route111", 4): "R111_3", ("Route111", 6): "R111_2",
    ("Route118", 2): "R118_1", ("Route118", 5): "R118_2", ("Route118", 6): "R118_3",
    ("Route120", 3): "R120_1", ("Route120", 6): "R120_2",
}
GT_DONE = [False]
def gt_common():
    if GT_DONE[0]: return
    GT_DONE[0] = True
    for l in ("GabbyAndTy_Text_GabbyPreFirstBattle", "GabbyAndTy_Text_GabbyDefeatFirstTime", "GabbyAndTy_Text_GabbyNotEnoughMons", "GabbyAndTy_Text_KeepingAnEyeOutForYou",
              "GabbyAndTy_Text_TyPreFirstBattle", "GabbyAndTy_Text_TyDefeatFirstTime", "GabbyAndTy_Text_TyNotEnoughMons", "GabbyAndTy_Text_TyPostBattle",
              "GabbyAndTy_Text_GabbyIntro", "GabbyAndTy_Text_GabbyDefeat", "GabbyAndTy_Text_TyIntro", "GabbyAndTy_Text_TyDefeat"):
        T("Route111", l)
    flags = ["R111_1", "R111_2", "R111_3", "R118_1", "R118_2", "R118_3", "R120_1", "R120_2"]
    for f in flags:
        flag("FLAG_HR1_HIDE_GT_" + f, "Gabby & Ty hidden at %s (the schedule shows exactly one spot)" % f)
    # schedule (Emerald GabbyAndTyGetBattleNum): 0..5 fixed spots, then 6,7,8 repeating (battle 6 team)
    spot = ["R111_1", "R118_1", "R120_1", "R111_3", "R118_2", "R120_2", "R111_2", "R118_3", "R120_2"]
    lines = []
    for i, s in enumerate(spot): lines.append("\tcase %d, HR1_GabbyTy_ShowAt%s_%d" % (i, s, i))
    body = """
@ Gabby & Ty: the Emerald schedule (data/scripts/gabby_and_ty.inc). VAR_HR1_GABBY_TY counts battles won (Emerald battleNum); the first 6 spots are fixed,
@ then 6/7/8 repeat. FR starts with every hide flag clear, so unlike Emerald the update first hides all 8 spots and then shows the current one.
@ The interview afterwards (TV show + Easy Chat) is not ported: after a win they just say Emerald's 'keeping an eye out' line.
HR1_GabbyTy_UpdateLocation::
	cleartrainerflag TRAINER_HR1_GABBY_TY_6
"""
    for f in flags: body += "\tsetflag FLAG_HR1_HIDE_GT_%s\n" % f
    body += "\tcopyvar VAR_RESULT, VAR_HR1_GABBY_TY\n\tgoto_if_lt VAR_RESULT, 6, HR1_GabbyTy_PickSpot\n\tcall HR1_GabbyTy_Mod3\n\taddvar VAR_RESULT, 6\n\nHR1_GabbyTy_PickSpot::\n\tswitch VAR_RESULT\n"
    body += "\n".join(lines) + "\n\treturn\n\n"
    body += """HR1_GabbyTy_Mod3::
	goto_if_lt VAR_RESULT, 3, HR1_GabbyTy_Mod3Done
	subvar VAR_RESULT, 3
	goto HR1_GabbyTy_Mod3
HR1_GabbyTy_Mod3Done::
	return
"""
    for i, s in enumerate(spot):
        body += "\nHR1_GabbyTy_ShowAt%s_%d::\n\tclearflag FLAG_HR1_HIDE_GT_%s\n\treturn\n" % (s, i, s)
    body += """
@ After each win: count it, so the next map change moves them to their next spot.
HR1_GabbyTy_AfterBattle::
	goto_if_ge VAR_HR1_GABBY_TY, 250, HR1_GabbyTy_AfterBattleEnd
	addvar VAR_HR1_GABBY_TY, 1
HR1_GabbyTy_AfterBattleEnd::
	return
"""
    raw(body)

def gt_object(t, base):
    gt_common()
    v = t["v3map"]
    lab = base["script"]
    m = re.match(r"GabbyAndTy_EventScript_(Gabby|Ty)Battle(\d)", lab)
    who, n = m.group(1), int(m.group(2))
    spot = GT_LOC[(v, n)]
    fl = "FLAG_HR1_HIDE_GT_" + spot
    mylabel = "%s_EventScript_%sBattle%d_%s" % (v, who, n, spot)
    trainer = "TRAINER_HR1_GABBY_TY_%d" % n
    first = n == 1
    pre = "GabbyAndTy_Text_%sPreFirstBattle" % who if first else "GabbyAndTy_Text_%sIntro" % who
    dfeat = "GabbyAndTy_Text_%sDefeatFirstTime" % who if first else "GabbyAndTy_Text_%sDefeat" % who
    notenough = "GabbyAndTy_Text_%sNotEnoughMons" % who
    post = "GabbyAndTy_Text_KeepingAnEyeOutForYou" if who == "Gabby" else "GabbyAndTy_Text_TyPostBattle"
    raw("%s::\n\ttrainerbattle_double %s, %s, %s, %s, HR1_GabbyTy_AfterBattleScript\n\tmsgbox %s, MSGBOX_DEFAULT\n\trelease\n\tend\n" % (mylabel, trainer, pre, dfeat, notenough, post))
    if "HR1_GabbyTy_AfterBattleScript" not in DONE_LABELS:
        DONE_LABELS.add("HR1_GabbyTy_AfterBattleScript")
        raw("HR1_GabbyTy_AfterBattleScript::\n\tcall HR1_GabbyTy_AfterBattle\n\tmsgbox GabbyAndTy_Text_KeepingAnEyeOutForYou, MSGBOX_DEFAULT\n\trelease\n\tend\n")
    gfx = "OBJ_EVENT_GFX_WORKER_F" if who == "Gabby" else "OBJ_EVENT_GFX_WORKER_M"
    add_obj(v, base, gfx, script=mylabel, flag_=fl)
    MAPHOOKS.append((v, "MAP_SCRIPT_ON_TRANSITION", "HR1_%s_OnTransition" % v))

# ---- Winstrates -----------------------------------------------------------------------------------------
WIN = {}
def winstrate(t, base):
    v = t["v3map"]; m = "Route111"
    lab = base["script"]
    who = {"Route111_EventScript_Victor": "VICTOR"}.get(lab)
    if lab == "0x0":
        who = {"POKEFAN_F": "VICTORIA", "LASS": "VIVI", "EXPERT_F": "VICKY"}[t["emerald_gfx"].replace("OBJ_EVENT_GFX_", "")]
    fl = flag("FLAG_HR1_HIDE_WINSTRATE_" + who, "Route 111 Winstrate %s hidden (Emerald FLAG_HIDE_ROUTE_111_%s_WINSTRATE)" % (who, who))
    lid = add_obj(v, base, fr_gfx(t), script=("Route111_EventScript_Victor" if who == "VICTOR" else "0x0"), flag_=fl)
    WIN[who] = lid
    if who != "VICKY": return
    for l in ("Route111_Text_BattleOurFamily", "Route111_Text_IsThatSo", "Route111_Text_VictorIntro", "Route111_Text_VictorDefeat", "Route111_Text_VictorPostBattle",
              "Route111_Text_VictoriaIntro", "Route111_Text_VictoriaDefeat", "Route111_Text_VictoriaPostBattle", "Route111_Text_ViviIntro", "Route111_Text_ViviDefeat",
              "Route111_Text_ViviPostBattle", "Route111_Text_VickyIntro", "Route111_Text_VickyDefeat", "Route111_Text_VickyPostBattle"):
        T(m, l)
    s = """
@ Route 111 Winstrate family: four battles in a row, each coming out of the house (door at 13,113). Emerald's Route111_EventScript_Victor.
.set HR1_LOCALID_VICTOR, %d
.set HR1_LOCALID_VICTORIA, %d
.set HR1_LOCALID_VIVI, %d
.set HR1_LOCALID_VICKY, %d

Route111_EventScript_Victor::
	lock
	faceplayer
	msgbox Route111_Text_BattleOurFamily, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, Route111_EventScript_BattleWinstrates
	msgbox Route111_Text_IsThatSo, MSGBOX_DEFAULT
	release
	end

Route111_EventScript_BattleWinstrates::
	msgbox Route111_Text_VictorIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_HR1_VICTOR, Route111_Text_VictorDefeat
	applymovement HR1_LOCALID_VICTOR, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	call Route111_EventScript_OpenWinstrateDoor
	msgbox Route111_Text_VictorPostBattle, MSGBOX_DEFAULT
	closemessage
	applymovement HR1_LOCALID_VICTOR, Route111_Movement_WinstrateEnterHouse
	waitmovement 0
	removeobject HR1_LOCALID_VICTOR
	call Route111_EventScript_CloseWinstrateDoor
	applymovement LOCALID_PLAYER, Route111_Movement_WaitForNextWinstrate
	waitmovement 0
	call Route111_EventScript_OpenWinstrateDoor
	clearflag FLAG_HR1_HIDE_WINSTRATE_VICTORIA
	addobject HR1_LOCALID_VICTORIA
	applymovement HR1_LOCALID_VICTORIA, Route111_Movement_WinstrateExitHouse
	waitmovement 0
	call Route111_EventScript_CloseWinstrateDoor
	msgbox Route111_Text_VictoriaIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_HR1_VICTORIA, Route111_Text_VictoriaDefeat
	applymovement HR1_LOCALID_VICTORIA, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	call Route111_EventScript_OpenWinstrateDoor
	msgbox Route111_Text_VictoriaPostBattle, MSGBOX_DEFAULT
	closemessage
	applymovement HR1_LOCALID_VICTORIA, Route111_Movement_WinstrateEnterHouse
	waitmovement 0
	removeobject HR1_LOCALID_VICTORIA
	call Route111_EventScript_CloseWinstrateDoor
	applymovement LOCALID_PLAYER, Route111_Movement_WaitForNextWinstrate
	waitmovement 0
	call Route111_EventScript_OpenWinstrateDoor
	clearflag FLAG_HR1_HIDE_WINSTRATE_VIVI
	addobject HR1_LOCALID_VIVI
	applymovement HR1_LOCALID_VIVI, Route111_Movement_WinstrateExitHouse
	waitmovement 0
	call Route111_EventScript_CloseWinstrateDoor
	msgbox Route111_Text_ViviIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_HR1_VIVI, Route111_Text_ViviDefeat
	applymovement HR1_LOCALID_VIVI, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	call Route111_EventScript_OpenWinstrateDoor
	msgbox Route111_Text_ViviPostBattle, MSGBOX_DEFAULT
	closemessage
	applymovement HR1_LOCALID_VIVI, Route111_Movement_WinstrateEnterHouse
	waitmovement 0
	removeobject HR1_LOCALID_VIVI
	call Route111_EventScript_CloseWinstrateDoor
	applymovement LOCALID_PLAYER, Route111_Movement_WaitForNextWinstrate
	waitmovement 0
	call Route111_EventScript_OpenWinstrateDoor
	clearflag FLAG_HR1_HIDE_WINSTRATE_VICKY
	addobject HR1_LOCALID_VICKY
	applymovement HR1_LOCALID_VICKY, Route111_Movement_WinstrateExitHouse
	waitmovement 0
	call Route111_EventScript_CloseWinstrateDoor
	msgbox Route111_Text_VickyIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_HR1_VICKY, Route111_Text_VickyDefeat
	msgbox Route111_Text_VickyPostBattle, MSGBOX_DEFAULT
	closemessage
	applymovement HR1_LOCALID_VICKY, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	call Route111_EventScript_OpenWinstrateDoor
	applymovement HR1_LOCALID_VICKY, Route111_Movement_WinstrateEnterHouse
	waitmovement 0
	removeobject HR1_LOCALID_VICKY
	call Route111_EventScript_CloseWinstrateDoor
	release
	end

Route111_EventScript_OpenWinstrateDoor::
	opendoor 13, 113
	waitdooranim
	return

Route111_EventScript_CloseWinstrateDoor::
	closedoor 13, 113
	waitdooranim
	return

Route111_Movement_WinstrateEnterHouse:
	walk_in_place_faster_up
	walk_up
	step_end

Route111_Movement_WinstrateExitHouse:
	walk_down
	step_end

Route111_Movement_WaitForNextWinstrate:
	delay_16
	delay_16
	delay_16
	step_end

@ OnTransition: until the whole family has been beaten, Victor waits outside and the other three are inside (Emerald Route111_OnTransition).
HR1_Route111_WinstrateReset::
	goto_if_defeated TRAINER_HR1_VICKY, Route111_EventScript_WinstratesDone
	clearflag FLAG_HR1_HIDE_WINSTRATE_VICTOR
	setflag FLAG_HR1_HIDE_WINSTRATE_VICTORIA
	setflag FLAG_HR1_HIDE_WINSTRATE_VIVI
	setflag FLAG_HR1_HIDE_WINSTRATE_VICKY
	cleartrainerflag TRAINER_HR1_VICTOR
	cleartrainerflag TRAINER_HR1_VICTORIA
	cleartrainerflag TRAINER_HR1_VIVI
	return

Route111_EventScript_WinstratesDone::
	return
""" % (WIN["VICTOR"], WIN["VICTORIA"], WIN["VIVI"], WIN["VICKY"])
    raw(s)

# ---- other custom people ---------------------------------------------------------------------------------
def lanette(t, base):
    v = t["v3map"]; m = t["map"]
    fl = flag("FLAG_HR1_HIDE_LANETTE_PC", "LANETTE in the Fallarbor Pokemon Center (set when she walks out to her house)")
    add_obj(v, base, "OBJ_EVENT_GFX_WOMAN_2", script=base["script"], flag_=fl)
    lid = len(v3(v)["object_events"]) + len(OBJS[v])
    T(m, "FallarborTown_PokemonCenter_1F_Text_LanetteGreeting")
    mv = lambda l: "\n".join("\t" + x.strip() for x in block(m, l) if x.strip())
    raw("""
.set HR1_LOCALID_LANETTE, %d

FallarborTown_PokemonCenter_1F_EventScript_Lanette::
	lock
	faceplayer
	msgbox FallarborTown_PokemonCenter_1F_Text_LanetteGreeting, MSGBOX_DEFAULT
	closemessage
	switch VAR_FACING
	case DIR_NORTH, FallarborTown_PokemonCenter_1F_EventScript_LanetteExitNorth
	case DIR_WEST, FallarborTown_PokemonCenter_1F_EventScript_LanetteExitWest
	end

FallarborTown_PokemonCenter_1F_EventScript_LanetteExitNorth::
	applymovement HR1_LOCALID_LANETTE, FallarborTown_PokemonCenter_1F_Movement_LanetteExitNorth
	waitmovement 0
	goto FallarborTown_PokemonCenter_1F_EventScript_LanetteExited
	end

FallarborTown_PokemonCenter_1F_EventScript_LanetteExitWest::
	applymovement HR1_LOCALID_LANETTE, FallarborTown_PokemonCenter_1F_Movement_LanetteExitWest
	waitmovement 0
	goto FallarborTown_PokemonCenter_1F_EventScript_LanetteExited
	end

FallarborTown_PokemonCenter_1F_Movement_LanetteExitNorth:
%s

FallarborTown_PokemonCenter_1F_Movement_LanetteExitWest:
%s

@ Emerald also cleared FLAG_HIDE_LANETTES_HOUSE_LANETTE here; her house is not part of this restore.
FallarborTown_PokemonCenter_1F_EventScript_LanetteExited::
	playse SE_SLIDING_DOOR
	removeobject HR1_LOCALID_LANETTE
	release
	end
""" % (lid, mv("FallarborTown_PokemonCenter_1F_Movement_LanetteExitNorth"), mv("FallarborTown_PokemonCenter_1F_Movement_LanetteExitWest")))

def curator(t, base):
    v = t["v3map"]; m = t["map"]
    fl = flag("FLAG_HR1_HIDE_CURATOR", "Lilycove Museum curator (set once he has led the player up to the paintings, like Emerald's FLAG_HIDE_LILYCOVE_MUSEUM_CURATOR)")
    add_obj(v, base, "OBJ_EVENT_GFX_GENTLEMAN", script=base["script"], flag_=fl)
    lid = len(v3(v)["object_events"]) + len(OBJS[v])
    for l in ("LilycoveCity_LilycoveMuseum_1F_Text_ImCuratorHaveYouViewedOurPaintings", "LilycoveCity_LilycoveMuseum_1F_Text_HaveYouAnInterestInPaintings",
              "LilycoveCity_LilycoveMuseum_1F_Text_NotDisturbYouTakeYourTime", "LilycoveCity_LilycoveMuseum_1F_Text_HonoredYoudVisitInSpiteOfThat",
              "LilycoveCity_LilycoveMuseum_1F_Text_ExcellentCanYouComeWithMe"):
        T(m, l)
    mv = lambda l: "\n".join("\t" + x.strip() for x in block(m, l) if x.strip())
    raw("""
.set HR1_LOCALID_CURATOR, %d

@ Emerald's multichoice "viewed the paintings?" (Yes / Not yet) is a plain YES/NO box here.
LilycoveCity_LilycoveMuseum_1F_EventScript_Curator::
	lockall
	applymovement HR1_LOCALID_CURATOR, Common_Movement_FacePlayer
	msgbox LilycoveCity_LilycoveMuseum_1F_Text_ImCuratorHaveYouViewedOurPaintings, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, LilycoveCity_LilycoveMuseum_1F_EventScript_SawPaintings
	goto_if_eq VAR_RESULT, NO, LilycoveCity_LilycoveMuseum_1F_EventScript_NotYet
	end

LilycoveCity_LilycoveMuseum_1F_EventScript_SawPaintings::
	msgbox LilycoveCity_LilycoveMuseum_1F_Text_HaveYouAnInterestInPaintings, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, LilycoveCity_LilycoveMuseum_1F_EventScript_NotInterested
	goto_if_eq VAR_RESULT, YES, LilycoveCity_LilycoveMuseum_1F_EventScript_InterestedInPaintings
	end

LilycoveCity_LilycoveMuseum_1F_EventScript_NotYet::
	msgbox LilycoveCity_LilycoveMuseum_1F_Text_NotDisturbYouTakeYourTime, MSGBOX_DEFAULT
	releaseall
	end

LilycoveCity_LilycoveMuseum_1F_EventScript_NotInterested::
	msgbox LilycoveCity_LilycoveMuseum_1F_Text_HonoredYoudVisitInSpiteOfThat, MSGBOX_DEFAULT
	releaseall
	end

LilycoveCity_LilycoveMuseum_1F_EventScript_InterestedInPaintings::
	msgbox LilycoveCity_LilycoveMuseum_1F_Text_ExcellentCanYouComeWithMe, MSGBOX_DEFAULT
	closemessage
	applymovement HR1_LOCALID_CURATOR, LilycoveCity_LilycoveMuseum_1F_Movement_CuratorEnterStairs
	waitmovement 0
	removeobject HR1_LOCALID_CURATOR
	switch VAR_FACING
	case DIR_NORTH, LilycoveCity_LilycoveMuseum_1F_EventScript_FollowCuratorNorth
	case DIR_WEST, LilycoveCity_LilycoveMuseum_1F_EventScript_FollowCuratorWest
	case DIR_EAST, LilycoveCity_LilycoveMuseum_1F_EventScript_FollowCuratorEast
	end

LilycoveCity_LilycoveMuseum_1F_Movement_CuratorEnterStairs:
	walk_up
	step_end

LilycoveCity_LilycoveMuseum_1F_EventScript_FollowCuratorNorth::
	lockall
	applymovement LOCALID_PLAYER, LilycoveCity_LilycoveMuseum_1F_Movement_FollowCuratorNorth
	waitmovement 0
	warp MAP_LILYCOVE_CITY_LILYCOVE_MUSEUM_2F, 11, 8
	waitstate
	end

LilycoveCity_LilycoveMuseum_1F_EventScript_FollowCuratorWest::
	lockall
	applymovement LOCALID_PLAYER, LilycoveCity_LilycoveMuseum_1F_Movement_FollowCuratorWest
	waitmovement 0
	warp MAP_LILYCOVE_CITY_LILYCOVE_MUSEUM_2F, 11, 8
	waitstate
	end

LilycoveCity_LilycoveMuseum_1F_EventScript_FollowCuratorEast::
	lockall
	applymovement LOCALID_PLAYER, LilycoveCity_LilycoveMuseum_1F_Movement_FollowCuratorEast
	waitmovement 0
	warp MAP_LILYCOVE_CITY_LILYCOVE_MUSEUM_2F, 11, 8
	waitstate
	end

LilycoveCity_LilycoveMuseum_1F_Movement_FollowCuratorNorth:
	walk_up
	walk_up
	step_end

LilycoveCity_LilycoveMuseum_1F_Movement_FollowCuratorWest:
	walk_left
	walk_up
	step_end

LilycoveCity_LilycoveMuseum_1F_Movement_FollowCuratorEast:
	walk_right
	walk_up
	step_end
""" % lid)

def glasses_man(t, base):
    v = t["v3map"]; m = t["map"]
    fl = flag("FLAG_HR1_HIDE_R116_GLASSES_MAN", "Route 116 glasses man (set when he gives up the search and walks off)")
    add_obj(v, base, fr_gfx(t), script=base["script"], flag_=fl)
    lid = len(v3(v)["object_events"]) + len(OBJS[v])
    for l in ("Route116_Text_CanYouHelpMeFindGlasses", "Route116_Text_MayISeeThoseGlasses", "Route116_Text_NotWhatImLookingForMaybeTheyArentHere"):
        T(m, l)
    mv = lambda l: "\n".join("\t" + x.strip() for x in block(m, l) if x.strip())
    raw("""
.set HR1_LOCALID_R116_GLASSES, %d

@ Emerald's FoundBlackGlasses special (BLACKGLASSES found anywhere, incl. the PC) becomes a plain bag check.
Route116_EventScript_GlassesMan::
	lock
	faceplayer
	checkitem ITEM_BLACK_GLASSES
	goto_if_eq VAR_RESULT, TRUE, Route116_EventScript_PlayerHasGlasses
	msgbox Route116_Text_CanYouHelpMeFindGlasses, MSGBOX_DEFAULT
	release
	end

Route116_EventScript_PlayerHasGlasses::
	msgbox Route116_Text_CanYouHelpMeFindGlasses, MSGBOX_DEFAULT
	msgbox Route116_Text_MayISeeThoseGlasses, MSGBOX_DEFAULT
	msgbox Route116_Text_NotWhatImLookingForMaybeTheyArentHere, MSGBOX_DEFAULT
	closemessage
	delay 20
	call_if_eq VAR_FACING, DIR_NORTH, Route116_EventScript_GlassesManExitNormal
	call_if_eq VAR_FACING, DIR_SOUTH, Route116_EventScript_GlassesManExitNormal
	call_if_eq VAR_FACING, DIR_WEST, Route116_EventScript_GlassesManExitNormal
	call_if_eq VAR_FACING, DIR_EAST, Route116_EventScript_GlassesManExitEast
	removeobject HR1_LOCALID_R116_GLASSES
	release
	end

Route116_EventScript_GlassesManExitNormal::
	applymovement HR1_LOCALID_R116_GLASSES, Route116_Movement_GlassesManExit
	waitmovement 0
	return

Route116_EventScript_GlassesManExitEast::
	applymovement HR1_LOCALID_R116_GLASSES, Route116_Movement_GlassesManExitEast
	waitmovement 0
	return

Route116_Movement_GlassesManExit:
%s

Route116_Movement_GlassesManExitEast:
%s
""" % (lid, mv("Route116_Movement_GlassesManExit"), mv("Route116_Movement_GlassesManExitEast")))

def vigoroth(t, base):
    v = t["v3map"]
    if "PlayersHouse_1F_EventScript_Vigoroth1" not in DONE_LABELS:
        for l in ("PlayersHouse_1F_EventScript_Vigoroth1", "PlayersHouse_1F_EventScript_Vigoroth2"):
            DONE_LABELS.add(l)
        T("LittlerootTown_BrendansHouse_1F", "PlayersHouse_1F_Text_Vigoroth1"); T("LittlerootTown_BrendansHouse_1F", "PlayersHouse_1F_Text_Vigoroth2")
        raw("""
PlayersHouse_1F_EventScript_Vigoroth1::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_VIGOROTH, CRY_MODE_NORMAL
	msgbox PlayersHouse_1F_Text_Vigoroth1, MSGBOX_DEFAULT
	waitmoncry
	release
	end

PlayersHouse_1F_EventScript_Vigoroth2::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_VIGOROTH, CRY_MODE_NORMAL
	msgbox PlayersHouse_1F_Text_Vigoroth2, MSGBOX_DEFAULT
	waitmoncry
	release
	end
""")
    add_obj(v, base, mon_gfx(base["graphics_id"]), script=base["script"], flag_="0")

def doll_noscript(t, base):
    add_obj(t["v3map"], base, mon_gfx(base["graphics_id"]), script="0x0", flag_="0")

def rival_mom(t, base):
    v = t["v3map"]; m = t["map"]
    if "RivalsHouse_1F_EventScript_RivalMom" not in DONE_LABELS:
        DONE_LABELS.add("RivalsHouse_1F_EventScript_RivalMom")
        T(m, "RivalsHouse_1F_Text_ShouldGoHomeEverySoOften")
        raw("RivalsHouse_1F_EventScript_RivalMom::\n\tlock\n\tfaceplayer\n\tmsgbox RivalsHouse_1F_Text_ShouldGoHomeEverySoOften, MSGBOX_DEFAULT\n\trelease\n\tend\n")
    add_obj(v, base, fr_gfx(t), script="RivalsHouse_1F_EventScript_RivalMom", flag_="0")

def rival_sibling(t, base):
    v = t["v3map"]; m = "LittlerootTown_MaysHouse_1F"
    if "RivalsHouse_1F_EventScript_RivalSibling" not in DONE_LABELS:
        DONE_LABELS.add("RivalsHouse_1F_EventScript_RivalSibling")
        T(m, "RivalsHouse_1F_Text_DoYouHavePokemon", [("Hi, neighbor!", "Hi there!")], note="the player is not a Littleroot neighbor")
        raw("RivalsHouse_1F_EventScript_RivalSibling::\n\tlock\n\tfaceplayer\n\tmsgbox RivalsHouse_1F_Text_DoYouHavePokemon, MSGBOX_DEFAULT\n\trelease\n\tend\n")
    add_obj(v, base, fr_gfx(t), script="RivalsHouse_1F_EventScript_RivalSibling", flag_="0")

def rocksmash_man(t, base):
    v = t["v3map"]; m = t["map"]
    T(m, "Route111_Text_MauvilleUncleToldMeToTakeRockSmash", [("ROCK SMASH with me", "the PICKAXE with me")], note="HMs are key items in v3: ROCK SMASH is the PICKAXE")
    lid = add_obj(v, base, fr_gfx(t), script=base["script"], flag_="0")
    raw("""
.set HR1_LOCALID_ROCK_SMASH_MAN, %d

Route111_EventScript_RockSmashTipFatMan::
	lockall
	applymovement HR1_LOCALID_ROCK_SMASH_MAN, Common_Movement_FacePlayer
	waitmovement 0
	msgbox Route111_Text_MauvilleUncleToldMeToTakeRockSmash, MSGBOX_DEFAULT
	closemessage
	applymovement HR1_LOCALID_ROCK_SMASH_MAN, Common_Movement_FaceOriginalDirection
	waitmovement 0
	releaseall
	end
""" % lid)

def sootopolis(t, base):
    v = t["v3map"]; m = t["map"]
    lab = base["script"]
    texts = {
        "SootopolisCity_EventScript_Woman2": ("SootopolisCity_Text_YouBroughtFlyingMon", [("It was you who brought that flying\\nPOKéMON here?", "It was a TRAINER who brought that\\nflying POKéMON here?"), ("Well, aren't you amazing!", "Well, aren't they amazing!")]),
        "SootopolisCity_EventScript_Man": ("SootopolisCity_Text_CityRegainedCalm", []),
        "SootopolisCity_EventScript_Maniac": ("SootopolisCity_Text_SawLegendWithOwnEyes", []),
        "SootopolisCity_EventScript_Girl": ("SootopolisCity_Text_SootopolisDidntGetWrecked", []),
        "SootopolisCity_EventScript_BlackBelt": ("SootopolisCity_Text_GreenOneSettlesThings", []),
        "SootopolisCity_EventScript_Boy2": ("SootopolisCity_Text_FlyingMonStoppedRampage", []),
    }
    tl, rp = texts[lab]
    T(m, tl, rp, note="end-state (post-Rayquaza) line; the player is not the hero who summoned Rayquaza" if rp else None)
    raw("%s::\n\tlock\n\tfaceplayer\n\tmsgbox %s, MSGBOX_DEFAULT\n\trelease\n\tend\n" % (lab, tl))
    add_obj(v, base, fr_gfx(t), script=lab, flag_="0")

def curator_text_only(*a): pass

def game_designer(t, base):
    v = t["v3map"]; m = t["map"]
    T(m, "LilycoveCity_CoveLilyMotel_2F_Text_ShowMeCompletedDex")
    raw("LilycoveCity_CoveLilyMotel_2F_EventScript_GameDesigner::\n\tmsgbox LilycoveCity_CoveLilyMotel_2F_Text_ShowMeCompletedDex, MSGBOX_NPC\n\tend\n")
    add_obj(v, base, fr_gfx(t), script=base["script"], flag_="0")
    CHANGES.append(("LilycoveCity_CoveLilyMotel_2F_EventScript_GameDesigner", "(script) HasAllHoennMons -> fanfare + Hoenn Dex diploma", "(script) diploma path dropped; always the 'show me the completed POKéDEX' line", "FR's diploma screen is Kanto/National-only"))

def weather_worker(t, base):
    v = t["v3map"]; m = t["map"]
    fl = flag("FLAG_HR1_HIDE_INSTITUTE_WORKERS", "Weather Institute workers hidden until the Institute is cleared (TRAINER_HR_SHELLY_WEATHER_INSTITUTE beaten); set/cleared by HR1_WeatherInstitute_OnTransition")
    lab = base["script"]
    if lab == "0x0":
        add_obj(v, base, fr_gfx(t), script="0x0", flag_=fl)
    else:
        if lab.endswith("InstituteWorker1"):
            tl = "Route119_WeatherInstitute_1F_Text_ProfStudyingRain"
        else:
            tl = "Route119_WeatherInstitute_1F_Text_WhatWereAquasUpTo"
        T(m, tl)
        raw("%s::\n\tmsgbox %s, MSGBOX_NPC\n\tend\n" % (lab, tl))
        add_obj(v, base, fr_gfx(t), script=lab, flag_=fl)
    MAPHOOKS.append((v, "MAP_SCRIPT_ON_TRANSITION", "HR1_WeatherInstitute_OnTransition"))

def route116_bf(t, base):
    v = t["v3map"]; m = t["map"]
    T(m, "Route116_Text_WantToDigTunnel")
    raw("Route116_EventScript_WandasBoyfriend::\n\tmsgbox Route116_Text_WantToDigTunnel, MSGBOX_NPC\n\tend\n")
    # Emerald stands him on (38,9), the only tile in front of the Tunnelers' Rest House door (38,8); he only exists there while the door is shut
    # in the story. In v3 the house is open, so he stands one tile east (39,9) and the door stays reachable.
    add_obj(v, dict(base, x=39), fr_gfx(t), script=base["script"], flag_="0")

def devon_employee(t, base):
    v = t["v3map"]; m = t["map"]
    T(m, "RustboroCity_DevonCorp_3F_Text_RepeatAndTimerHugelyPopular")
    raw("RustboroCity_DevonCorp_3F_EventScript_Employee::\n\tmsgbox RustboroCity_DevonCorp_3F_Text_RepeatAndTimerHugelyPopular, MSGBOX_NPC\n\tend\n")
    add_obj(v, base, fr_gfx(t), script=base["script"], flag_="0")

def wally_uncle(t, base):
    v = t["v3map"]; m = t["map"]
    T(m, "VerdanturfTown_WandasHouse_Text_WallyGoneThatFar")
    raw("VerdanturfTown_WandasHouse_EventScript_WallysUncle::\n\tmsgbox VerdanturfTown_WandasHouse_Text_WallyGoneThatFar, MSGBOX_NPC\n\tend\n")
    add_obj(v, base, fr_gfx(t), script=base["script"], flag_="0")

def wanda_verdanturf(t, base):
    v = t["v3map"]; m = t["map"]
    T(m, "VerdanturfTown_WandasHouse_Text_DontWorryAboutWally")
    raw("VerdanturfTown_WandasHouse_EventScript_Wanda::\n\tmsgbox VerdanturfTown_WandasHouse_Text_DontWorryAboutWally, MSGBOX_NPC\n\tend\n")
    add_obj(v, base, fr_gfx(t), script=base["script"], flag_="0")

def safari_attendant(t, base):
    v = t["v3map"]; m = t["map"]
    T(m, "SafariZone_Southeast_Text_ExpansionIsFinished")
    raw("SafariZone_Southeast_EventScript_ExpansionZoneAttendant::\n\tmsgbox SafariZone_Southeast_Text_ExpansionIsFinished, MSGBOX_NPC\n\tend\n")
    add_obj(v, base, fr_gfx(t), script=base["script"], flag_="0")

def wingull_moss(t, base):
    v = t["v3map"]; m = t["map"]
    T(m, "MossdeepCity_House2_Text_Wingull")
    raw("""
@ Emerald's Wingull-mail errand (it flies off to Fortree) is not ported (no errands); it is just a talkative WINGULL.
MossdeepCity_House2_EventScript_Wingull::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_WINGULL, CRY_MODE_NORMAL
	msgbox MossdeepCity_House2_Text_Wingull, MSGBOX_DEFAULT
	waitmoncry
	release
	end
""")
    add_obj(v, base, mon_gfx(base["graphics_id"]), script=base["script"], flag_="0")
    CHANGES.append(("MossdeepCity_House2_EventScript_Wingull", "(script) Wingull delivers mail: flies away, Fortree House 4 Wingull appears", "(script) stays put, cry + same text", "errand not ported"))

# ================================================================= driver
def skip(t, why):
    SKIPLOG.append((t["map"], t["label"], t["emerald_gfx"].replace("OBJ_EVENT_GFX_", ""), t["x"], t["y"], why))

SPECIAL = {
    "Route120_EventScript_BridgeKecleon": bridge_kecleon, "Route120_EventScript_Steven": steven, "FortreeCity_EventScript_Kecleon": kecleon_fortree,
    "FallarborTown_PokemonCenter_1F_EventScript_Lanette": lanette, "LilycoveCity_LilycoveMuseum_1F_EventScript_Curator": curator,
    "Route116_EventScript_GlassesMan": glasses_man, "PlayersHouse_1F_EventScript_Vigoroth1": vigoroth, "PlayersHouse_1F_EventScript_Vigoroth2": vigoroth,
    "RivalsHouse_1F_EventScript_RivalMom": rival_mom, "RivalsHouse_1F_EventScript_RivalSibling": rival_sibling,
    "Route111_EventScript_RockSmashTipFatMan": rocksmash_man, "Route111_EventScript_Victor": winstrate,
    "LilycoveCity_CoveLilyMotel_2F_EventScript_GameDesigner": game_designer, "Route116_EventScript_WandasBoyfriend": route116_bf,
    "RustboroCity_DevonCorp_3F_EventScript_Employee": devon_employee, "VerdanturfTown_WandasHouse_EventScript_WallysUncle": wally_uncle,
    "VerdanturfTown_WandasHouse_EventScript_Wanda": wanda_verdanturf, "SafariZone_Southeast_EventScript_ExpansionZoneAttendant": safari_attendant,
    "MossdeepCity_House2_EventScript_Wingull": wingull_moss,
    "Route119_WeatherInstitute_1F_EventScript_InstituteWorker1": weather_worker, "Route119_WeatherInstitute_1F_EventScript_InstituteWorker2": weather_worker,
}

def run():
    for t in TARGETS:
        base = find_base(t)
        m = t["map"]; lab = base["script"]; egfx = t["emerald_gfx"].replace("OBJ_EVENT_GFX_", "")
        if m in SKIP_MAPS: skip(t, SKIP_MAPS[m]); continue
        if lab in SKIP_LABELS: skip(t, SKIP_LABELS[lab]); continue
        if lab in ("0x0", "") and base["flag"] in SKIP_FLAGS: skip(t, SKIP_FLAGS[base["flag"]]); continue
        if lab in ("Common_EventScript_WirelessClubAttendant", "CableClub_EventScript_MysteryGiftMan"): pc_2f(t, base); continue
        if lab in SPECIAL: SPECIAL[lab](t, base); continue
        if lab.startswith("GabbyAndTy_EventScript_"): gt_object(t, base); continue
        if re.fullmatch(r"Route1(19|20)_EventScript_Kecleon\d", lab): kecleon_blocker(t, base); continue
        if m == "Route111" and lab == "0x0": winstrate(t, base); continue
        if m == "Route119_WeatherInstitute_2F" and lab == "0x0": weather_worker(t, base); continue
        if m == "SootopolisCity": sootopolis(t, base); continue
        if egfx in MONGFX:
            if lab in ("0x0", "") and egfx.endswith("_DOLL"): doll_noscript(t, base)
            else: mon(t, base)
            continue
        simple_npc(t, base)

def finalize():
    # ---- objects -> map.json
    for v, objs in OBJS.items():
        mj = v3(v)
        mj["object_events"].extend(objs)
        open(str(WT) + "/data/maps/%s/map.json" % v, "w", encoding="utf-8").write(json.dumps(mj, indent=2, ensure_ascii=False) + "\n")
    # ---- script file
    hooks = {}
    for v, ty, lab in MAPHOOKS: hooks.setdefault((v, ty), set()).add(lab)
    extra = ""
    if any(v == "Route111" for v in OBJS) and ("Route111", "MAP_SCRIPT_ON_TRANSITION") in hooks:
        body = "HR1_Route111_OnTransition::\n\tcall HR1_GabbyTy_UpdateLocation\n"
        if "VICKY" in WIN: body += "\tcall HR1_Route111_WinstrateReset\n"
        extra += body + "\tend\n\n"
    for r in ("Route118", "Route120"):
        if ("%s" % r, "MAP_SCRIPT_ON_TRANSITION") in hooks:
            extra += "HR1_%s_OnTransition::\n\tcall HR1_GabbyTy_UpdateLocation\n\tend\n\n" % r
    if ("Route119_WeatherInstitute_1F", "MAP_SCRIPT_ON_TRANSITION") in hooks or ("Route119_WeatherInstitute_2F", "MAP_SCRIPT_ON_TRANSITION") in hooks:
        extra += """HR1_WeatherInstitute_OnTransition::
	goto_if_defeated TRAINER_HR_SHELLY_WEATHER_INSTITUTE, HR1_WeatherInstitute_ShowWorkers
	setflag FLAG_HR1_HIDE_INSTITUTE_WORKERS
	end

HR1_WeatherInstitute_ShowWorkers::
	clearflag FLAG_HR1_HIDE_INSTITUTE_WORKERS
	end

"""
    head = "@ v3 Hoenn restore (hr1): Pokemon NPCs and people. Generated by tools_hns/hr1/gen_people.py from Emerald Legacy; labels and texts are EL's.\n\n"
    out = head + "\n".join(SCRIPTS) + "\n" + extra + "\n" + "\n".join(emit_text(l, TEXTS[l]) for l in sorted(TEXTS))
    open(str(WT / "data/scripts/hr1_people.inc"), "w", encoding="utf-8").write(out)
    # ---- event_scripts.s include
    p = WT / "data/event_scripts.s"; s = p.read_text(encoding="utf-8")
    if "hr1_people.inc" not in s:
        s = s.replace('\t.include "data/scripts/hoenn_cast.inc"\n', '\t.include "data/scripts/hoenn_cast.inc"\n\t.include "data/scripts/hr1_people.inc"\n', 1)
        p.write_text(s, encoding="utf-8")
    # ---- map script hooks
    for (v, ty), labs in sorted(hooks.items()):
        if len(labs) > 1: raise SystemExit("two hooks for %s %s: %s" % (v, ty, labs))
        lab = list(labs)[0]
        if v == "Route120" and ty == "MAP_SCRIPT_ON_TRANSITION": pass
        p = WT / ("data/maps/%s/scripts.inc" % v); s = p.read_text(encoding="utf-8")
        mm = re.search(r"^%s_MapScripts::\n((?:\tmap_script[^\n]*\n)*)\t\.byte 0\n" % re.escape(v), s, re.M)
        assert mm, v
        if ty + "," in mm.group(1): raise SystemExit("map %s already has %s" % (v, ty))
        s = s[:mm.end(1)] + "\tmap_script %s, %s\n" % (ty, lab) + s[mm.end(1):]
        p.write_text(s, encoding="utf-8")
    # Route120: the bridge redraw rides on the existing OnLoad
    p = WT / "data/maps/Route120/scripts.inc"; s = p.read_text(encoding="utf-8")
    old = "Route120_OnLoad_HLeg::\n\tcall_if_unset FLAG_HLEG_DOORS_OPENED, Route120_EventScript_HLegCloseRegiEntrance\n\tend\n"
    assert old in s
    s = s.replace(old, "Route120_OnLoad_HLeg::\n\tcall_if_unset FLAG_HLEG_DOORS_OPENED, Route120_EventScript_HLegCloseRegiEntrance\n\tcall HR1_Route120_OnLoad\n\tend\n")
    p.write_text(s, encoding="utf-8")
    # ---- flags.h / vars.h
    p = WT / "include/constants/flags.h"; s = p.read_text(encoding="utf-8")
    anchor = [l for l in s.split("\n") if "FLAG_HCAST_STEVEN_MET" in l][0]
    blk = "\n// v3.0 Hoenn restore, Pokemon NPCs and people (branch hr1): FLAG_EXT_GENERAL(1133)..(1279) are ours; only numbers not used elsewhere in that range\n" + \
          "\n".join("#define %-47s FLAG_EXT_GENERAL(%d) // %s" % (n, num, c) for n, num, c in FLAGS)
    s = s.replace(anchor, anchor + blk, 1); p.write_text(s, encoding="utf-8")
    p = WT / "include/constants/vars.h"; s = p.read_text(encoding="utf-8")
    anchor = [l for l in s.split("\n") if "VAR_UI_JOHTO_DUNGEON" in l][0]
    s = s.replace(anchor, anchor + "\n#define VAR_HR1_GABBY_TY           VAR_EXT(233) // v3 Hoenn restore (hr1): Gabby & Ty battles won (Emerald gabbyAndTyData.battleNum)", 1)
    p.write_text(s, encoding="utf-8")
    # ---- change log
    with open(CHANGELOG, "w", encoding="utf-8") as f:
        f.write("# hr1 dialogue changes vs Emerald Legacy (old -> new)\n\n")
        f.write("Global rules: `{KUN}` was dropped from every line (it prints nothing in English). Lines were only re-wrapped (same words) when a line was over 200px.\n\n")
        for lab, old, new, note in CHANGES:
            if note == "reflow": continue
            f.write("## %s%s\n- Emerald: `%s`\n- Now: `%s`\n\n" % (lab, (" (%s)" % note) if note else "", old, new))
        f.write("## Re-wrapped only (identical wording)\n" + "\n".join("- " + c[0] for c in CHANGES if c[3] == "reflow") + "\n\n")
        f.write("## Skipped objects\n" + "\n".join("- %s %s (%s %d,%d): %s" % s for s in SKIPLOG) + "\n")

run()
finalize()
print("objects:", {k: len(v) for k, v in OBJS.items()}, "total", sum(len(v) for v in OBJS.values()))
print("scripts blocks:", len(SCRIPTS), "texts:", len(TEXTS), "flags:", len(FLAGS), "skipped:", len(SKIPLOG), "changes:", len(CHANGES))
