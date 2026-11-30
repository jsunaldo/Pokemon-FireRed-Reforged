#!/usr/bin/env python3
"""v3 Johto core: generate the 8 Johto leaders + gym trainers (trainer ids, party data, trainer table rows)
from Crystal Legacy's data/trainers/parties.asm (read-only).

Outputs (all generated, committed):
  include/constants/opponents_johto_core.h   ids
  src/data/trainer_parties_johto_core.h      party arrays
  src/data/trainers_johto_core.h             gTrainers rows (included inside the array)
  tools_hns/jcore/trainers_report.md         CL -> FR mapping report
Run from the worktree root with python3 -B.
"""
import re, os, sys, json

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CL = os.path.expanduser("~/Pokemon Legacy Sources/Pokemon_Crystal_Legacy/data/trainers/parties.asm")

# (key, CL group, CL name, display name, class, pic, female, double, role)
LEADERS = [
    ("FALKNER", "FalknerGroup", "FALKNER", "FALKNER", "LEADER", "LEADER_FALKNER", 0),
    ("BUGSY", "BugsyGroup", "BUGSY", "BUGSY", "LEADER", "LEADER_BUGSY", 0),
    ("WHITNEY", "WhitneyGroup", "WHITNEY", "WHITNEY", "LEADER", "LEADER_WHITNEY", 1),
    ("MORTY", "MortyGroup", "MORTY", "MORTY", "LEADER", "LEADER_MORTY", 0),
    ("CHUCK", "ChuckGroup", "CHUCK", "CHUCK", "LEADER", "LEADER_CHUCK", 0),
    ("JASMINE", "JasmineGroup", "JASMINE", "JASMINE", "LEADER", "LEADER_JASMINE", 1),
    ("PRYCE", "PryceGroup", "PRYCE", "PRYCE", "LEADER", "LEADER_PRYCE", 0),
    ("CLAIR", "ClairGroup", "CLAIR", "CLAIR", "LEADER", "LEADER_CLAIR", 1),
]
# gym trainers: key, CL group, CL name, display, class, pic, female, double
GYM = [
    ("ROD", "BirdKeeperGroup", "ROD", "ROD", "BIRD_KEEPER", "BIRD_KEEPER", 0, 0),
    ("ABE", "BirdKeeperGroup", "ABE", "ABE", "BIRD_KEEPER", "BIRD_KEEPER", 0, 0),
    ("AL", "BugCatcherGroup", "AL", "AL", "BUG_CATCHER", "BUG_CATCHER", 0, 0),
    ("BENNY", "BugCatcherGroup", "BENNY", "BENNY", "BUG_CATCHER", "BUG_CATCHER", 0, 0),
    ("JOSH", "BugCatcherGroup", "JOSH", "JOSH", "BUG_CATCHER", "BUG_CATCHER", 0, 0),
    ("AMY_AND_MAY", "TwinsGroup", "AMY & MAY", "AMY & MAY", "TWINS", "TWINS", 1, 1),
    ("CARRIE", "LassGroup", "CARRIE", "CARRIE", "LASS", "LASS", 1, 0),
    ("BRIDGET", "LassGroup", "BRIDGET", "BRIDGET", "LASS", "LASS", 1, 0),
    ("VICTORIA", "BeautyGroup", "VICTORIA", "VICTORIA", "BEAUTY", "BEAUTY", 1, 0),
    ("SAMANTHA", "BeautyGroup", "SAMANTHA", "SAMANTHA", "BEAUTY", "BEAUTY", 1, 0),
    ("JEFFREY", "SageGroup", "JEFFREY", "JEFFREY", "PSYCHIC", "PSYCHIC_M", 0, 0),
    ("PING", "SageGroup", "PING", "PING", "PSYCHIC", "PSYCHIC_M", 0, 0),
    ("MARTHA", "MediumGroup", "MARTHA", "MARTHA", "CHANNELER", "CHANNELER", 1, 0),
    ("GRACE", "MediumGroup", "GRACE", "GRACE", "CHANNELER", "CHANNELER", 1, 0),
    ("NOB", "BlackbeltGroup", "NOB", "NOB", "BLACK_BELT", "BLACK_BELT", 0, 0),
    ("YOSHI", "BlackbeltGroup", "YOSHI", "YOSHI", "BLACK_BELT", "BLACK_BELT", 0, 0),
    ("LAO", "BlackbeltGroup", "LAO", "LAO", "BLACK_BELT", "BLACK_BELT", 0, 0),
    ("LUNG", "BlackbeltGroup", "LUNG", "LUNG", "BLACK_BELT", "BLACK_BELT", 0, 0),
    ("CLARISSA", "SkierGroup", "CLARISSA", "CLARISSA", "LADY", "LADY", 1, 0),
    ("ROXANNE", "SkierGroup", "ROXANNE", "ROXANNE", "LADY", "LADY", 1, 0),
    ("BRAD", "BoarderGroup", "BRAD", "BRAD", "GENTLEMAN", "GENTLEMAN", 0, 0),
    ("RONALD", "BoarderGroup", "RONALD", "RONALD", "GENTLEMAN", "GENTLEMAN", 0, 0),
    ("DOUGLAS", "BoarderGroup", "DOUGLAS", "DOUGLAS", "GENTLEMAN", "GENTLEMAN", 0, 0),
    ("MIKE", "CooltrainerMGroup", "MIKE", "MIKE", "COOLTRAINER", "COOLTRAINER_M", 0, 0),
    ("PAUL", "CooltrainerMGroup", "PAUL", "PAUL", "COOLTRAINER", "COOLTRAINER_M", 0, 0),
    ("CODY", "CooltrainerMGroup", "CODY", "CODY", "COOLTRAINER", "COOLTRAINER_M", 0, 0),
    ("LOLA", "CooltrainerFGroup", "LOLA", "LOLA", "COOLTRAINER", "COOLTRAINER_F", 1, 0),
    ("FRAN", "CooltrainerFGroup", "FRAN", "FRAN", "COOLTRAINER", "COOLTRAINER_F", 1, 0),
]

# Crystal Legacy item -> FR item (Gen 3 has no Gen 2 held items; nearest Gen 3 equivalent).
ITEM_MAP = {
    "BERRY": "ORAN_BERRY", "GOLD_BERRY": "SITRUS_BERRY", "MIRACLEBERRY": "LUM_BERRY",
    "MINT_BERRY": "CHESTO_BERRY", "PRZCUREBERRY": "CHERI_BERRY", "PSNCUREBERRY": "PECHA_BERRY",
    "ICE_BERRY": "ASPEAR_BERRY", "BURNT_BERRY": "RAWST_BERRY", "BITTER_BERRY": "PERSIM_BERRY",
    "BERRY_JUICE": "ORAN_BERRY", "PINK_BOW": "SILK_SCARF", "POLKADOT_BOW": "SILK_SCARF",
    "BLACKBELT_I": "BLACK_BELT", "BLACKBELT": "BLACK_BELT", "NEVERMELTICE": "NEVER_MELT_ICE",
    "TWISTEDSPOON": "TWISTED_SPOON", "SILVERPOWDER": "SILVER_POWDER", "KINGS_ROCK": "KINGS_ROCK",
    "BLACKGLASSES": "BLACK_GLASSES", "BRIGHTPOWDER": "BRIGHT_POWDER", "METAL_COAT": "METAL_COAT",
    "DRAGON_SCALE": "DRAGON_SCALE", "DRAGON_FANG": "DRAGON_FANG", "LUCKY_PUNCH": "LUCKY_PUNCH",
    "FOCUS_BAND": "FOCUS_BAND", "SCOPE_LENS": "SCOPE_LENS", "QUICK_CLAW": "QUICK_CLAW",
    "LEFTOVERS": "LEFTOVERS", "STICK": "STICK", "THICK_CLUB": "THICK_CLUB", "SHARP_BEAK": "SHARP_BEAK",
    "POISON_BARB": "POISON_BARB", "SPELL_TAG": "SPELL_TAG", "SOFT_SAND": "SOFT_SAND",
    "HARD_STONE": "HARD_STONE", "MIRACLE_SEED": "MIRACLE_SEED", "MYSTIC_WATER": "MYSTIC_WATER",
    "MAGNET": "MAGNET", "CHARCOAL": "CHARCOAL", "METAL_POWDER": "METAL_POWDER", "LIGHT_BALL": "LIGHT_BALL",
    "STAR_PIECE": "STAR_PIECE", "UP_GRADE": "UP_GRADE", "DEEPSEATOOTH": "DEEP_SEA_TOOTH",
    "DEEPSEASCALE": "DEEP_SEA_SCALE", "LUCKY_EGG": "LUCKY_EGG", "MENTAL_HERB": "MENTAL_HERB",
    "AMULET_COIN": "AMULET_COIN", "SMOKE_BALL": "SMOKE_BALL", "EVERSTONE": "EVERSTONE",
    "BRICK_PIECE": None, "NO_ITEM": None, "SLOWPOKETAIL": None, "TINYMUSHROOM": None, "BIG_MUSHROOM": None,
}


def norm(s):
    return re.sub(r"[^A-Z0-9]", "", s.upper())


def const_table(path, prefix):
    out = {}
    for l in open(os.path.join(ROOT, path)):
        m = re.match(r"#define (%s[A-Z0-9_]+)\s" % prefix, l)
        if m:
            out.setdefault(norm(m.group(1)[len(prefix):]), m.group(1))
    return out


SPECIES = const_table("include/constants/species.h", "SPECIES_")
MOVES = const_table("include/constants/moves.h", "MOVE_")
ITEMS = const_table("include/constants/items.h", "ITEM_")
MOVE_FIX = {"PSYCHICM": "MOVE_PSYCHIC", "FAINTATTACK": "MOVE_FAINT_ATTACK", "SMOKESCREEN": "MOVE_SMOKESCREEN",
            "SOLARBEAM": "MOVE_SOLAR_BEAM", "DOUBLEEDGE": "MOVE_DOUBLE_EDGE", "SELFDESTRUCT": "MOVE_SELF_DESTRUCT"}

report = []


def species_of(s):
    k = norm(s)
    if k not in SPECIES:
        raise SystemExit("unmapped species " + s)
    return SPECIES[k]


def move_of(s):
    k = norm(s)
    if k in MOVE_FIX:
        return MOVE_FIX[k]
    if k not in MOVES:
        raise SystemExit("unmapped move " + s)
    return MOVES[k]


def item_of(s, who):
    if s in ("NO_ITEM", ""):
        return "ITEM_NONE"
    if s in ITEM_MAP:
        v = ITEM_MAP[s]
    else:
        v = ITEMS.get(norm(s)) and ITEMS[norm(s)][5:]
    if not v:
        report.append("- %s: held item %s has no FR equivalent -> none" % (who, s))
        return "ITEM_NONE"
    if "ITEM_" + v not in ITEMS.values():
        raise SystemExit("bad FR item " + v)
    if norm(s) != norm(v):
        report.append("- %s: held item %s -> ITEM_%s" % (who, s, v))
    return "ITEM_" + v


def parse_cl():
    groups = {}
    cur = None
    trainer = None
    for raw in open(CL):
        line = raw.split(";")[0].rstrip()
        s = line.strip()
        m = re.match(r"(\w+Group):", s)
        if m:
            cur = m.group(1); groups[cur] = []; continue
        if cur is None or not s:
            continue
        m = re.match(r'db "([^@]*)@",\s*(.*)$', s)
        if m:
            trainer = {"name": m.group(1), "type": m.group(2).strip(), "mons": []}
            groups[cur].append(trainer); continue
        if s.startswith("db -1"):
            trainer = None; continue
        if trainer is not None and s.startswith("db"):
            parts = [p.strip() for p in s[2:].split(",")]
            trainer["mons"].append(parts)
    return groups


def mons_of(tr, who):
    t = tr["type"]
    if any(x in t for x in ("NICKNAME", "DVS", "STAT_EXP", "HAPPINESS", "VARIABLE")):
        raise SystemExit("unsupported flags %s for %s" % (t, who))
    has_item = "ITEM" in t
    has_moves = "MOVES" in t
    out = []
    for p in tr["mons"]:
        lvl = int(p[0]); sp = p[1]; i = 2
        item = "NO_ITEM"
        if has_item:
            item = p[i]; i += 1
        moves = []
        if has_moves:
            moves = [m for m in p[i:i + 4] if m != "NO_MOVE"]
        out.append((lvl, sp, item, moves))
    return out


def emit_party(name, mons, who, iv):
    explicit = all(m[3] for m in mons)
    anyexp = any(m[3] for m in mons)
    if anyexp and not explicit:
        report.append("- %s: mixed explicit/default moves -> all default moves" % who)
    lines = []
    for lvl, sp, item, mv in mons:
        fr = species_of(sp)
        it = item_of(item, who)
        if norm(sp) != norm(fr[8:]):
            report.append("- %s: species %s -> %s" % (who, sp, fr))
        if explicit:
            ms = ", ".join(move_of(x) for x in mv) + ", MOVE_NONE" * (4 - len(mv))
            lines.append("    { .iv = %d, .lvl = %d, .species = %s, .heldItem = %s, .moves = {%s} }," % (iv, lvl, fr, it, ms))
        else:
            lines.append("    { .iv = %d, .lvl = %d, .species = %s, .heldItem = %s }," % (iv, lvl, fr, it))
    if explicit:
        return "static const struct TrainerMonItemCustomMoves %s[] = {\n%s\n};\n" % (name, "\n".join(lines)), "ITEM_CUSTOM_MOVES"
    return "static const struct TrainerMonItemDefaultMoves %s[] = {\n%s\n};\n" % (name, "\n".join(lines)), "ITEM_DEFAULT_MOVES"


def main():
    groups = parse_cl()
    ids, parties, rows = [], [], []
    nid = 769
    ids.append("// v3 Johto core (generated by tools_hns/jcore/jcore_trainers.py). Ids 769+ use the extended trainer-flag range.")
    info = []
    first = nid
    for (key, grp, clname, disp, cls, pic, fem) in LEADERS:
        occ = [t for t in groups[grp] if t["name"] == clname]
        tr = occ[0]
        for t in occ:   # LARGEST team (the full rematch team); on a tie the later one
            if len(t["mons"]) >= len(tr["mons"]):
                tr = t
        mons = mons_of(tr, key)
        who = "LEADER " + key
        pname = "sParty_JohtoCoreLeader" + key.title()
        pt, macro = emit_party(pname, mons, who, 250)
        parties.append(pt)
        cname = "TRAINER_JOHTO_LEADER_" + key
        ids.append("#define %-44s %d" % (cname, nid))
        rows.append("""    [%s] = {
        .trainerClass = TRAINER_CLASS_%s,
        .encounterMusic_gender = %s,
        .trainerPic = TRAINER_PIC_%s,
        .trainerName = _("%s"),
        .items = {ITEM_FULL_RESTORE, ITEM_FULL_RESTORE},
        .doubleBattle = FALSE,
        .aiFlags = AI_SCRIPT_CHECK_BAD_MOVE | AI_SCRIPT_TRY_TO_FAINT | AI_SCRIPT_CHECK_VIABILITY,
        .party = %s(%s),
    },""" % (cname, cls, "TRAINER_ENCOUNTER_MUSIC_FEMALE | F_TRAINER_FEMALE" if fem else "TRAINER_ENCOUNTER_MUSIC_INTENSE", pic, disp, macro, pname))
        info.append((key, nid, "leader", [(m[0], m[1]) for m in mons]))
        nid += 1
    last_leader = nid - 1
    ids.append("#define TRAINER_JOHTO_CORE_LEADER_FIRST   %d" % first)
    ids.append("#define TRAINER_JOHTO_CORE_LEADER_LAST    %d" % last_leader)
    gfirst = nid
    for (key, grp, clname, disp, cls, pic, fem, dbl) in GYM:
        tr = next(t for t in groups[grp] if t["name"] == clname)
        mons = mons_of(tr, key)
        who = "GYM " + key
        pname = "sParty_JohtoCoreGym" + key.title().replace("_", "")
        pt, macro = emit_party(pname, mons, who, 150)
        parties.append(pt)
        cname = "TRAINER_JGYM_" + key
        ids.append("#define %-44s %d" % (cname, nid))
        music = "TRAINER_ENCOUNTER_MUSIC_TWINS" if dbl else ("TRAINER_ENCOUNTER_MUSIC_FEMALE | F_TRAINER_FEMALE" if fem else "TRAINER_ENCOUNTER_MUSIC_MALE")
        rows.append("""    [%s] = {
        .trainerClass = TRAINER_CLASS_%s,
        .encounterMusic_gender = %s,
        .trainerPic = TRAINER_PIC_%s,
        .trainerName = _("%s"),
        .items = {},
        .doubleBattle = %s,
        .aiFlags = AI_SCRIPT_CHECK_BAD_MOVE | AI_SCRIPT_TRY_TO_FAINT,
        .party = %s(%s),
    },""" % (cname, cls, music, pic, disp, "TRUE" if dbl else "FALSE", macro, pname))
        info.append((key, nid, "gym", [(m[0], m[1]) for m in mons]))
        nid += 1
    ids.append("#define TRAINER_JOHTO_CORE_GYM_FIRST      %d" % gfirst)
    ids.append("#define TRAINER_JOHTO_CORE_GYM_LAST       %d" % (nid - 1))
    ids.append("#define TRAINER_JOHTO_CORE_COUNT_END      %d // first id after the Johto core block" % nid)
    open(os.path.join(ROOT, "include/constants/opponents_johto_core.h"), "w").write("\n".join(ids) + "\n")
    open(os.path.join(ROOT, "src/data/trainer_parties_johto_core.h"), "w").write(
        "// Generated by tools_hns/jcore/jcore_trainers.py from Crystal Legacy parties.asm. Levels are CL's; scaled at party creation.\n" + "\n".join(parties))
    open(os.path.join(ROOT, "src/data/trainers_johto_core.h"), "w").write("// Generated; included inside gTrainers[].\n" + "\n".join(rows) + "\n")
    md = ["# Johto core trainers: Crystal Legacy -> FR", "", "Source: Crystal Legacy data/trainers/parties.asm. Leaders: the LARGEST team per leader (ties -> the later one). Gym trainers: first occurrence.",
          "Levels shown are CL's raw levels; the game rescales them by Johto badge count (see johto_scaling.c).", ""]
    for key, i, role, mons in info:
        md.append("- %s %s (id %d): %s" % (role, key, i, ", ".join("%s L%d" % (s, l) for l, s in mons)))
    md += ["", "## Substitutions", ""] + sorted(set(report))
    open(os.path.join(ROOT, "tools_hns/jcore/trainers_report.md"), "w").write("\n".join(md) + "\n")
    print("ids", first, "-", nid - 1, "report lines", len(set(report)))


main()
