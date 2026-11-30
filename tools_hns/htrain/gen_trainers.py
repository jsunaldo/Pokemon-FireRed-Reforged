#!/usr/bin/env python3
"""v3 Hoenn trainers: route/dungeon/gym trainers, the 8 gym leaders, the Hoenn League.
Emerald Legacy (EL) teams + texts. Run from the worktree root on a tree where the placeholders are still hidden stubs:
  python3 -B tools_hns/htrain/gen_trainers.py
Writes (generated, committed):
  include/constants/opponents_hoenn.h, src/data/trainer_parties_hoenn.h, src/data/trainers_hoenn.h,
  map.json + scripts.inc of every map that had a trainer placeholder, tools_hns/htrain/trainers_report.md
Idempotent only against the pre-job tree (it replaces placeholders)."""
import os, re, sys, json, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import el
ROOT = el.ROOT
JCP = ROOT + "/tools_hns/jcore/jcore_trainers.py"
src = open(JCP).read().rsplit("\nmain()", 1)[0]
JC = {"__file__": JCP, "__name__": "jc"}
exec(compile(src, JCP, "exec"), JC)
norm, SPECIES, MOVES, ITEMS, MOVE_FIX = JC["norm"], JC["SPECIES"], JC["MOVES"], JC["ITEMS"], JC["MOVE_FIX"]
report = []

FIRST_ID = 1600
STUBS = []
for f in ("trainers", "trainers_interiors"):
    STUBS += json.load(open(ROOT + "/docs/hoenn_maps/%s.json" % f))

# ---------------------------------------------------------------- class / pic mapping (EL -> FR; Hoenn art preferred)
FRC = open(ROOT + "/include/constants/trainers.h").read()
FR_PICS = set(re.findall(r"#define TRAINER_PIC_(\w+)", FRC))
FR_CLASSES = set(re.findall(r"#define TRAINER_CLASS_(\w+)", FRC))
PIC_FIX = {"CHAMPION_WALLACE": "LEADER_WALLACE", "STEVEN": "CHAMPION_STEVEN", "MAGMA_ADMIN": "MAGMA_ADMIN_M", "POKEFAN_M": "POKEFAN_M", "EXPERT_M": "EXPERT_M", "CHAMPION_STEVEN": "CHAMPION_STEVEN"}
CLASS_FIX = {"COOLTRAINER_2": "RS_COOLTRAINER", "TUBER_M": "RS_TUBER_M", "TUBER_F": "RS_TUBER_F", "PKMN_BREEDER": "RS_PKMN_BREEDER",
             "PKMN_RANGER": "RS_PKMN_RANGER", "RIVAL": "CHAMPION", "ELITE_FOUR": "ELITE_FOUR"}

def fr_class(c):
    if c in CLASS_FIX:
        return CLASS_FIX[c]
    if "RS_" + c in FR_CLASSES:
        return "RS_" + c
    if c in FR_CLASSES:
        return c
    raise SystemExit("no FR class for " + c)

def fr_pic(p):
    p = PIC_FIX.get(p, p)
    if "RS_" + p in FR_PICS:
        return "RS_" + p
    if p in FR_PICS:
        return p
    report.append("- pic %s has no FR pic" % p)
    raise SystemExit("no FR pic for " + p)

def music(m):
    return m.replace("F_TRAINER_FEMALE | ", "").strip() , ("F_TRAINER_FEMALE" in m)

def music_expr(m):
    base, fem = music(m)
    return base + (" | F_TRAINER_FEMALE" if fem else "")

# ---------------------------------------------------------------- mapping helpers (species/moves/items)
ITEM_FALLBACK = {}

def sp(s):
    k = norm(s.replace("SPECIES_", ""))
    if k not in SPECIES:
        raise SystemExit("unmapped species " + s)
    return SPECIES[k]

def mv(m):
    k = norm(m.replace("MOVE_", ""))
    if k in MOVE_FIX:
        return MOVE_FIX[k]
    if k not in MOVES:
        raise KeyError(m)
    return MOVES[k]

def it(i, who):
    if not i or i in ("ITEM_NONE", "0"):
        return "ITEM_NONE"
    k = norm(i.replace("ITEM_", ""))
    if k in ITEMS:
        return ITEMS[k]
    report.append("- %s: held item %s does not exist in FR -> none" % (who, i))
    return "ITEM_NONE"

def emit_party(sym, el_party, who, iv_floor, iv_cap=255):
    """Always the item+custom-moves struct when EVERY mon has explicit moves, else item+default moves."""
    explicit = all(m["moves"] for m in el_party)
    lines = []
    for m in el_party:
        iv = max(m["iv"], iv_floor)
        ms = ""
        if explicit:
            try:
                mvs = [mv(x) for x in m["moves"]]
            except KeyError as e:
                report.append("- %s: move %s missing in FR -> team uses default moves" % (who, e))
                explicit = False
                return emit_party_default(sym, el_party, who, iv_floor)
            ms = ", .moves = {%s}" % (", ".join(mvs + ["MOVE_NONE"] * (4 - len(mvs))))
        lines.append("    { .iv = %d, .lvl = %d, .species = %s, .heldItem = %s%s }," % (iv, m["lvl"], sp(m["species"]), it(m["item"], who), ms))
    if explicit:
        return "static const struct TrainerMonItemCustomMoves %s[] = {\n%s\n};\n" % (sym, "\n".join(lines)), "ITEM_CUSTOM_MOVES"
    return "static const struct TrainerMonItemDefaultMoves %s[] = {\n%s\n};\n" % (sym, "\n".join(lines)), "ITEM_DEFAULT_MOVES"

def emit_party_default(sym, el_party, who, iv_floor):
    lines = ["    { .iv = %d, .lvl = %d, .species = %s, .heldItem = %s }," % (max(m["iv"], iv_floor), m["lvl"], sp(m["species"]), it(m["item"], who)) for m in el_party]
    return "static const struct TrainerMonItemDefaultMoves %s[] = {\n%s\n};\n" % (sym, "\n".join(lines)), "ITEM_DEFAULT_MOVES"

FR_AI = set(re.findall(r"#define (AI_SCRIPT_\w+)", open(ROOT + "/include/constants/battle_ai.h").read()))
def ai_expr(a, strong):
    if strong:
        return "AI_SCRIPT_CHECK_BAD_MOVE | AI_SCRIPT_TRY_TO_FAINT | AI_SCRIPT_CHECK_VIABILITY"
    parts = [x.strip() for x in (a or "AI_SCRIPT_CHECK_BAD_MOVE").split("|")]
    ok = [x for x in parts if x in FR_AI or x == "0"]
    for x in parts:
        if x not in ok:
            report.append("- AI flag %s does not exist in FR -> dropped" % x)
    return " | ".join(ok) if ok else "0"

def camel(s):
    return "".join(w.capitalize() for w in re.split(r"[_&]+", s) if w)

# ---------------------------------------------------------------- the cast
T = el.trainers()
# key, EL const (largest rematch team), FR const suffix, display, music override
def largest(prefix, nums):
    best = None
    for n in nums:
        c = prefix % n if "%" in prefix else prefix
        if c in T and (best is None or len(T[c]["party"]) >= len(T[best]["party"])):
            best = c
    return best

LEADERS = [  # key, EL const, display name
    ("ROXANNE", largest("TRAINER_ROXANNE_%d", range(1, 6)), "ROXANNE"),
    ("BRAWLY", largest("TRAINER_BRAWLY_%d", range(1, 6)), "BRAWLY"),
    ("WATTSON", largest("TRAINER_WATTSON_%d", range(1, 6)), "WATTSON"),
    ("FLANNERY", largest("TRAINER_FLANNERY_%d", range(1, 6)), "FLANNERY"),
    ("NORMAN", largest("TRAINER_NORMAN_%d", range(1, 6)), "NORMAN"),
    ("WINONA", largest("TRAINER_WINONA_%d", range(1, 6)), "WINONA"),
    ("TATE_LIZA", largest("TRAINER_TATE_AND_LIZA_%d", range(1, 6)), "TATE&LIZA"),
    ("WALLACE", largest("TRAINER_WALLACE_%d", range(1, 3)), "WALLACE"),
]
LEAGUE = [  # key, EL const, display (the 6-mon second teams; Sidney/Phoebe use EL's own single-battle copies)
    ("SIDNEY", "TRAINER_SIDNEY_2_SINGLE", "SIDNEY"),
    ("PHOEBE", "TRAINER_PHOEBE_2_SINGLE", "PHOEBE"),
    ("GLACIA", "TRAINER_GLACIA_2", "GLACIA"),
    ("DRAKE", "TRAINER_DRAKE_2", "DRAKE"),
    ("STEVEN", "TRAINER_STEVEN_2", "STEVEN"),
]
GYM_MAPS = ["RustboroCity_Gym", "DewfordTown_Gym", "MauvilleCity_Gym", "LavaridgeTown_Gym_1F", "LavaridgeTown_Gym_B1F",
            "PetalburgCity_Gym", "FortreeCity_Gym", "MossdeepCity_Gym", "SootopolisCity_Gym_B1F", "SootopolisCity_Gym_1F"]

defs, parties, rows, info = [], [], [], []
nid = FIRST_ID

def add_row(const, cls, pic, name, mus, items, double, aiexpr, macro, psym):
    rows.append("""    [%s] = {
        .trainerClass = TRAINER_CLASS_%s,
        .encounterMusic_gender = %s,
        .trainerPic = TRAINER_PIC_%s,
        .trainerName = _("%s"),
        .items = {%s},
        .doubleBattle = %s,
        .aiFlags = %s,
        .party = %s(%s),
    },""" % (const, cls, mus, pic, name, items, "TRUE" if double else "FALSE", aiexpr, macro, psym))

# leaders
defs.append("// v3 Hoenn trainers (generated by tools_hns/htrain/gen_trainers.py). Ids %d+ use the Hoenn trainer-flag range (0x1500+ for ids 1792+)." % FIRST_ID)
leader_first = nid
for key, elc, disp in LEADERS:
    t = T[elc]
    who = "LEADER " + key
    psym = "sParty_HoennLeader" + camel(key)
    pt, macro = emit_party(psym, t["party"], who, 200)
    parties.append(pt)
    const = "TRAINER_HLEADER_" + key
    defs.append("#define %-40s %d" % (const, nid))
    dbl = key == "TATE_LIZA"
    add_row(const, "ELITE_FOUR" if False else "LEADER", fr_pic(t["pic"]), disp, music_expr(t["music"]), "ITEM_FULL_RESTORE, ITEM_FULL_RESTORE", dbl,
            ai_expr(None, True), macro, psym)
    info.append((nid, const, "leader", elc, t["party"], dbl))
    nid += 1
leader_last = nid - 1
defs.append("#define TRAINER_HOENN_CORE_LEADER_FIRST   %d" % leader_first)
defs.append("#define TRAINER_HOENN_CORE_LEADER_LAST    %d" % leader_last)

# which stubs are gym / route
def elconst(stub):
    b = el.labels().get(stub["emerald_script"])
    if not b:
        raise SystemExit("no EL script " + stub["emerald_script"])
    for l in b:
        l = l.strip()
        if l.startswith("trainerbattle_single") or l.startswith("trainerbattle_double") or l.startswith("trainerbattle_no_intro"):
            return l
        if l.startswith("trainerbattle "):
            return l
    return None

def parse_tb(line, body=None):
    cmd, rest = line.split(None, 1)
    if cmd == "trainerbattle_no_intro":
        a = [x.strip() for x in rest.split(",")]
        intro = None
        for l in body:
            m = re.match(r"\s*msgbox (\w+)", l)
            if m and "Intro" in m.group(1):
                intro = m.group(1)
        return dict(kind="single", const=a[0], intro=intro, defeat=a[1])
    a = [x.strip() for x in rest.split(",")]
    if cmd == "trainerbattle_single":
        return dict(kind="single", const=a[0], intro=a[1], defeat=a[2])
    if cmd == "trainerbattle_double":
        return dict(kind="double", const=a[0], intro=a[1], defeat=a[2], notenough=a[3])
    if cmd == "trainerbattle":   # trainerbattle TYPE, TRAINER, LOCALID, intro, defeat, script
        return dict(kind="double" if "DOUBLE" in a[0] else "single", const=a[1], intro=a[3], defeat=a[4])
    raise SystemExit("unhandled " + line)

recs = []
for s in STUBS:
    line = elconst(s)
    r = dict(stub=s)
    if line is None:
        r["tb"] = None
    else:
        r["tb"] = parse_tb(line, el.labels()[s["emerald_script"]])
    recs.append(r)

def is_gym(s):
    return s["map"] in GYM_MAPS

gym_recs = [r for r in recs if r["tb"] and is_gym(r["stub"])]
route_recs = [r for r in recs if r["tb"] and not is_gym(r["stub"])]
npc_recs = [r for r in recs if not r["tb"]]
gym_recs.sort(key=lambda r: (GYM_MAPS.index(r["stub"]["map"]), r["stub"]["index"]))

CONST_ID = {}
def alloc(r, prefix, iv_floor):
    global nid
    c = r["tb"]["const"]
    if c in CONST_ID:
        r["id"] = CONST_ID[c][0]; r["fr_const"] = CONST_ID[c][1]; return
    t = T[c]
    who = c[8:]
    psym = "sParty_Hoenn" + camel(c[8:])
    pt, macro = emit_party(psym, t["party"], who, iv_floor)
    parties.append(pt)
    fc = prefix + c[8:]
    defs.append("#define %-40s %d" % (fc, nid))
    cls = fr_class(t["class"])
    add_row(fc, cls, fr_pic(t["pic"]), t["name"], music_expr(t["music"]), "", t["double"], ai_expr(t["ai"], False), macro, psym)
    CONST_ID[c] = (nid, fc)
    r["id"] = nid; r["fr_const"] = fc
    info.append((nid, fc, "gym" if prefix == "TRAINER_HG_" else "route", c, t["party"], t["double"]))
    nid += 1

gym_first = nid
for r in gym_recs:
    alloc(r, "TRAINER_HG_", 150)
# Juan: a trainer in the Sootopolis gym (largest of his rematch teams)
juan = largest("TRAINER_JUAN_%d", range(1, 6))
tj = T[juan]
psym = "sParty_HoennGymJuan"
pt, macro = emit_party(psym, tj["party"], "GYM JUAN", 200)
parties.append(pt)
defs.append("#define %-40s %d" % ("TRAINER_HG_JUAN", nid))
add_row("TRAINER_HG_JUAN", "LEADER", fr_pic(tj["pic"]) if "LEADER_JUAN" in FR_PICS or "RS_LEADER_JUAN" in FR_PICS else "LEADER_WALLACE", "JUAN", music_expr(tj["music"]), "", False, ai_expr(None, True), macro, psym)
info.append((nid, "TRAINER_HG_JUAN", "gym", juan, tj["party"], False))
nid += 1
gym_last = nid - 1
defs.append("#define TRAINER_HOENN_CORE_GYM_FIRST      %d" % gym_first)
defs.append("#define TRAINER_HOENN_CORE_GYM_LAST       %d" % gym_last)

# league
league_first = nid
for key, elc, disp in LEAGUE:
    t = T[elc]
    psym = "sParty_HoennLeague" + camel(key)
    pt, macro = emit_party(psym, t["party"], "LEAGUE " + key, 255)
    parties.append(pt)
    const = "TRAINER_HLEAGUE_" + key
    defs.append("#define %-40s %d" % (const, nid))
    cls = "CHAMPION" if key == "STEVEN" else "ELITE_FOUR"
    add_row(const, cls, fr_pic(t["pic"]), disp, music_expr(t["music"]).replace("TRAINER_ENCOUNTER_MUSIC_MALE", "TRAINER_ENCOUNTER_MUSIC_ELITE_FOUR") if key == "STEVEN" else music_expr(t["music"]),
            "ITEM_FULL_RESTORE, ITEM_FULL_RESTORE", False, ai_expr(None, True), macro, psym)
    info.append((nid, const, "league", elc, t["party"], False))
    nid += 1
defs.append("#define TRAINER_HOENN_LEAGUE_FIRST        %d" % league_first)
defs.append("#define TRAINER_HOENN_LEAGUE_LAST         %d" % (nid - 1))

# route + dungeon
route_first = nid
for r in route_recs:
    alloc(r, "TRAINER_HR_", 100)
route_last = nid - 1
defs.append("#define TRAINER_HOENN_ROUTE_FIRST         %d" % route_first)
defs.append("#define TRAINER_HOENN_ROUTE_LAST          %d" % route_last)
defs.append("#define TRAINER_HOENN_COUNT_END           %d // first id after the Hoenn trainer block" % nid)

open(ROOT + "/include/constants/opponents_hoenn.h", "w").write("\n".join(defs) + "\n")
open(ROOT + "/src/data/trainer_parties_hoenn.h", "w").write(
    "// Generated by tools_hns/htrain/gen_trainers.py from Emerald Legacy. Levels are EL's; rescaled at party creation (src/hoenn_trainers.c).\n" + "\n".join(parties))
open(ROOT + "/src/data/trainers_hoenn.h", "w").write("// Generated; included inside gTrainers[].\n" + "\n".join(rows) + "\n")

# ---------------------------------------------------------------- texts + map edits
FIXTEXT = json.load(open(HERE + "/text_overrides.json")) if os.path.exists(HERE + "/text_overrides.json") else {}

def text_block(label, tag_stub):
    if label in FIXTEXT:
        lines = FIXTEXT[label]
    else:
        lines = el.text_lines(None, label)
    if not lines:
        raise SystemExit("no text %s (%s)" % (label, tag_stub["emerald_script"]))
    out = []
    for l in lines:
        m = re.match(r'^\.string\s+"(.*)"\s*$', l)
        if not m:
            raise SystemExit("odd string line in %s: %s" % (label, l))
        out.append('\t.string "%s"' % el.clean_text(m.group(1)))
    return "%s:\n%s\n" % (label, "\n".join(out))

def post_label(stub):
    b = el.labels()[stub["emerald_script"]]
    for l in b:
        m = re.match(r"\s*msgbox (\w+)", l)
        if m:
            return m.group(1)
    return None

existing = set()
import glob
for p in glob.glob(ROOT + "/data/**/*.inc", recursive=True) + glob.glob(ROOT + "/data/*.s"):
    for l in open(p, encoding="utf-8", errors="ignore"):
        m = re.match(r"^(\w+)::?\s*$", l)
        if m:
            existing.add(m.group(1))

by_map = collections.OrderedDict()
for r in gym_recs + route_recs:
    by_map.setdefault(r["stub"]["map"], []).append(r)
used = set()
sightmap = {}
nobj = 0
for mapname, rs in by_map.items():
    mpath = ROOT + "/data/maps/%s/map.json" % mapname
    d = json.load(open(mpath), object_pairs_hook=collections.OrderedDict)
    spath = ROOT + "/data/maps/%s/scripts.inc" % mapname
    s = open(spath).read().rstrip("\n")
    blocks, texts = [], []
    for r in rs:
        st = r["stub"]; tb = r["tb"]
        objs = [o for o in d["object_events"] if o["x"] == st["x"] and o["y"] == st["y"] and o["script"] == "Hoenn_EventScript_TrainerStub"]
        if len(objs) != 1:
            raise SystemExit("stub object not found %s %s" % (mapname, st))
        o = objs[0]
        label = st["emerald_script"]
        if label in existing or label in used:
            raise SystemExit("label clash " + label)
        used.add(label)
        o["trainer_type"] = st["trainer_type"]
        o["trainer_sight_or_berry_tree_id"] = str(st["sight"])
        o["script"] = label
        o["flag"] = "0"
        nobj += 1
        post = post_label(st)
        intro, defeat = tb["intro"], tb["defeat"]
        if tb["kind"] == "single":
            body = "%s::\n\ttrainerbattle_single %s, %s, %s\n\tmsgbox %s, MSGBOX_AUTOCLOSE\n\tend\n" % (label, r["fr_const"], intro, defeat, post)
        else:
            ne = tb["notenough"]
            nel = ne if el.text_lines(None, ne) else "JohtoCore_Text_NotEnoughMons"
            body = "%s::\n\ttrainerbattle_double %s, %s, %s, %s\n\tmsgbox %s, MSGBOX_AUTOCLOSE\n\tend\n" % (label, r["fr_const"], intro, defeat, nel, post)
            if nel != "JohtoCore_Text_NotEnoughMons":
                labs = [intro, defeat, nel, post]
            else:
                labs = [intro, defeat, post]
        blocks.append(body)
        labs = [intro, defeat, post] + ([tb["notenough"]] if tb["kind"] == "double" and el.text_lines(None, tb["notenough"]) else [])
        for tl in labs:
            if tl in used or tl in existing:
                continue
            used.add(tl)
            texts.append(text_block(tl, st))
    # drop the stub transition when nothing is hidden any more
    still = [o for o in d["object_events"] if o.get("flag") == "FLAG_HIDE_HOENN_TRAINER_STUBS"]
    if not still:
        s = re.sub(r"\tmap_script MAP_SCRIPT_ON_TRANSITION, Hoenn_OnTransition_HideTrainerStubs\n", "", s)
    with open(mpath, "w") as f:
        json.dump(d, f, indent=2); f.write("\n")
    with open(spath, "w") as f:
        f.write(s + "\n\n" + "\n".join(blocks) + "\n" + "\n".join(texts))

# placeholders with no battle (only the Mt. Pyre summit guard): a plain NPC with post-Emerald text
for r in npc_recs:
    st = r["stub"]
    mpath = ROOT + "/data/maps/%s/map.json" % st["map"]
    d = json.load(open(mpath), object_pairs_hook=collections.OrderedDict)
    o = [o for o in d["object_events"] if o["x"] == st["x"] and o["y"] == st["y"] and o["script"] == "Hoenn_EventScript_TrainerStub"][0]
    o["script"] = st["emerald_script"]; o["flag"] = "0"; o["trainer_type"] = "TRAINER_TYPE_NONE"; o["trainer_sight_or_berry_tree_id"] = "0"
    still = [x for x in d["object_events"] if x.get("flag") == "FLAG_HIDE_HOENN_TRAINER_STUBS"]
    spath = ROOT + "/data/maps/%s/scripts.inc" % st["map"]
    s2 = open(spath).read().rstrip("\n")
    if not still:
        s2 = re.sub(r"\tmap_script MAP_SCRIPT_ON_TRANSITION, Hoenn_OnTransition_HideTrainerStubs\n", "", s2)
    tl = "MtPyre_Summit_Text_AquaGruntOnGuard"
    s2 += "\n\n%s::\n\tmsgbox %s, MSGBOX_NPC\n\tend\n\n%s" % (st["emerald_script"], tl, text_block(tl, st))
    open(spath, "w").write(s2)
    with open(mpath, "w") as f:
        json.dump(d, f, indent=2); f.write("\n")

md = ["# Hoenn trainers (Emerald Legacy -> FR)", "",
      "Ids %d..%d. Leaders = largest EL rematch team (single battles; Tate&Liza double). League = EL second teams (6 mons), Steven = STEVEN_2." % (FIRST_ID, nid - 1), "",
      "Placeholders converted: %d objects, %d unique trainers, %d placeholders without a battle (plain NPCs, see below)." % (nobj, len(info) - 8 - 5 - 1, len(npc_recs)), ""]
for i, c, role, elc, party, dbl in info:
    md.append("- %d %s (%s, %s%s): %s" % (i, c, role, elc, ", double" if dbl else "", ", ".join("%s L%d" % (m["species"][8:], m["lvl"]) for m in party)))
md += ["", "## No-battle placeholders", ""] + ["- %s %s" % (r["stub"]["map"], r["stub"]["emerald_script"]) for r in npc_recs]
md += ["", "## Substitutions", ""] + sorted(set(report))
open(HERE + "/trainers_report.md", "w").write("\n".join(md) + "\n")
json.dump({"npc": [r["stub"] for r in npc_recs]}, open(HERE + "/npc_leftovers.json", "w"), indent=1)
print("ids", FIRST_ID, nid - 1, "objects", nobj, "npc-leftovers", len(npc_recs), "report", len(set(report)))
