#!/usr/bin/env python3
"""v3 E4 round 2 / rematch trainers. Generates (committed):
  include/constants/opponents_e4r2.h, src/data/trainer_parties_e4r2.h, src/data/trainers_e4r2.h
Teams come from tools_legacy/v3/crystal_legacy_teams.json (parent dir of the worktree).
Run from the worktree root: python3 -B tools_hns/e4r2/gen_trainers.py"""
import os, json
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
JC = os.path.join(ROOT, "tools_hns/jcore/jcore_trainers.py")
src = open(JC).read().rsplit("\nmain()", 1)[0]
ns = {"__file__": JC, "__name__": "jc"}
exec(compile(src, JC, "exec"), ns)
species_of, move_of, item_of, report = ns["species_of"], ns["move_of"], ns["item_of"], ns["report"]
JSON = os.path.join(ROOT, "..", "tools_legacy/v3/crystal_legacy_teams.json")
teams = json.load(open(JSON))

FIRST = 1300
# key, json key, display name, class, pic, music, ai-extra
NEW = [
    ("E4R2_WILL",   "Will / WILL / 2",       "WILL",   "ELITE_FOUR", "ELITE_FOUR_WILL",   "ELITE_FOUR"),
    ("E4R2_KOGA",   "Koga / KOGA / 2",       "KOGA",   "ELITE_FOUR", "LEADER_KOGA",       "ELITE_FOUR"),
    ("E4R2_BRUNO",  "Bruno / BRUNO / 2",     "BRUNO",  "ELITE_FOUR", "ELITE_FOUR_BRUNO",  "ELITE_FOUR"),
    ("E4R2_KAREN",  "Karen / KAREN / 2",     "KAREN",  "ELITE_FOUR", "ELITE_FOUR_KAREN",  "ELITE_FOUR|F"),
    ("E4R2_LANCE",  "Champion / LANCE / 2",  "LANCE",  "CHAMPION",   "ELITE_FOUR_LANCE",  "ELITE_FOUR"),
    ("RED_SILVER",  "Red / RED / 2",         "RED",    "CHAMPION",   "RED",               "ELITE_FOUR"),
    ("BLUE_G12",    "Blue / BLUE / 2",       "BLUE",   "LEADER",     "CHAMPION_RIVAL",    "INTENSE"),
    ("JANINE_G12",  "Janine / JANINE / 1",   "JANINE", "LEADER",     "JANINE",            "FEMALE"),
]
# reuse existing party arrays under a new trainer id: key, party symbol, name, class, pic, music
REUSE = [
    ("JANINE_R3",     "sParty_KogaR3",       "JANINE",  "LEADER",     "JANINE",                "FEMALE"),
    ("BLUE_R3",       "sParty_ChampionR3",   "BLUE",    "LEADER",     "CHAMPION_RIVAL",        "INTENSE"),
    ("LORELEI_HOUSE_R3", "sParty_LoreleiR3", "LORELEI", "ELITE_FOUR", "ELITE_FOUR_LORELEI",    "FEMALE"),
    ("AGATHA_TOWER_R3", "sParty_AgathaR3",   "AGATHA",  "ELITE_FOUR", "ELITE_FOUR_AGATHA",     "ELITE_FOUR"),
]

# Lorelei / Agatha have no Crystal Legacy team, and the existing v2 rematch teams (EliteFourLorelei2 / Agatha2) contain Gen 3
# species, so their Gen 1-2 tier is built here from their own Kanto cast + Gen 2 additions (custom moves/items).
# Levels are placeholders: the ace is rescaled to the level cap at battle time and the rest keeps these gaps.
GEN12 = [
    ("LORELEI_HOUSE", "LORELEI", "ELITE_FOUR", "ELITE_FOUR_LORELEI", "FEMALE",
     [(58, "DEWGONG", "NEVER_MELT_ICE", ["SURF", "ICE_BEAM", "REST", "TOXIC"]), (58, "CLOYSTER", "MYSTIC_WATER", ["SURF", "ICE_BEAM", "SPIKES", "TOXIC"]), (59, "SLOWKING", "LEFTOVERS", ["SURF", "PSYCHIC", "ICE_BEAM", "CALM_MIND"]), (59, "JYNX", "TWISTED_SPOON", ["LOVELY_KISS", "PSYCHIC", "ICE_BEAM", "SHADOW_BALL"]), (59, "PILOSWINE", "SOFT_SAND", ["EARTHQUAKE", "ICE_BEAM", "ROCK_TOMB", "REST"]), (61, "LAPRAS", "SITRUS_BERRY", ["SURF", "THUNDERBOLT", "ICE_BEAM", "BODY_SLAM"])]),
    ("AGATHA_TOWER", "AGATHA", "ELITE_FOUR", "ELITE_FOUR_AGATHA", "ELITE_FOUR",
     [(58, "ARBOK", "POISON_BARB", ["SLUDGE_BOMB", "GLARE", "EARTHQUAKE", "REST"]), (59, "CROBAT", "SHARP_BEAK", ["FLY", "TOXIC", "CONFUSE_RAY", "SHADOW_BALL"]), (58, "MISDREAVUS", "SPELL_TAG", ["SHADOW_BALL", "THUNDERBOLT", "MEAN_LOOK", "PERISH_SONG"]), (59, "HAUNTER", "LUM_BERRY", ["HYPNOSIS", "SHADOW_BALL", "DREAM_EATER", "SLUDGE_BOMB"]), (60, "UMBREON", "LEFTOVERS", ["MEAN_LOOK", "MOONLIGHT", "TOXIC", "FAINT_ATTACK"]), (61, "GENGAR", "SITRUS_BERRY", ["SHADOW_BALL", "PSYCHIC", "THUNDERBOLT", "HYPNOSIS"])]),
]

def music(m):
    if m.endswith("|F"):
        return "TRAINER_ENCOUNTER_MUSIC_ELITE_FOUR | F_TRAINER_FEMALE"
    if m == "FEMALE":
        return "TRAINER_ENCOUNTER_MUSIC_FEMALE | F_TRAINER_FEMALE"
    return "TRAINER_ENCOUNTER_MUSIC_" + m

ids, parties, rows, md = [], [], [], []
nid = FIRST
def row(cname, cls, pic, name, mus, party_expr, ai):
    return """    [%s] = {
        .trainerClass = TRAINER_CLASS_%s,
        .encounterMusic_gender = %s,
        .trainerPic = TRAINER_PIC_%s,
        .trainerName = _("%s"),
        .items = {ITEM_FULL_RESTORE, ITEM_FULL_RESTORE},
        .doubleBattle = FALSE,
        .aiFlags = %s,
        .party = %s,
    },""" % (cname, cls, music(mus), pic, name, ai, party_expr)
AI = "AI_SCRIPT_CHECK_BAD_MOVE | AI_SCRIPT_TRY_TO_FAINT | AI_SCRIPT_CHECK_VIABILITY"
for key, jk, name, cls, pic, mus in NEW:
    mons = teams[jk]
    pname = "sParty_E4R2_" + key.title().replace("_", "")
    lines = []
    for m in mons:
        sp = species_of(m["species_const"].replace("_", "") if False else m["species"])
        it = item_of(m["item_const"] or "NO_ITEM", key)
        mv = [move_of(x) for x in m["moves"]]
        mv += ["MOVE_NONE"] * (4 - len(mv))
        lines.append("    { .iv = 250, .lvl = %d, .species = %s, .heldItem = %s, .moves = {%s} }," % (m["level"], sp, it, ", ".join(mv)))
    parties.append("static const struct TrainerMonItemCustomMoves %s[] = {\n%s\n};\n" % (pname, "\n".join(lines)))
    cname = "TRAINER_" + key
    ids.append("#define %-34s %d" % (cname, nid))
    rows.append(row(cname, cls, pic, name, mus, "ITEM_CUSTOM_MOVES(%s)" % pname, AI))
    md.append("- %s (id %d) = %s: %s" % (key, nid, jk, ", ".join("%s L%d" % (m["species"], m["level"]) for m in mons)))
    nid += 1
for key, name, cls, pic, mus, mons in GEN12:
    pname = "sParty_E4R2_" + key.title().replace("_", "")
    lines = ["    { .iv = 250, .lvl = %d, .species = SPECIES_%s, .heldItem = ITEM_%s, .moves = {%s} }," % (lv, sp, it, ", ".join("MOVE_" + x for x in mv)) for lv, sp, it, mv in mons]
    parties.append("static const struct TrainerMonItemCustomMoves %s[] = {\n%s\n};\n" % (pname, "\n".join(lines)))
    cname = "TRAINER_" + key
    ids.append("#define %-34s %d" % (cname, nid))
    rows.append(row(cname, cls, pic, name, mus, "ITEM_CUSTOM_MOVES(%s)" % pname, AI))
    md.append("- %s (id %d) = hand-built Gen 1-2 team (custom moves/items): %s" % (key, nid, ", ".join("%s L%d" % (m[1], m[0]) for m in mons)))
    nid += 1
for key, party, name, cls, pic, mus in REUSE:
    cname = "TRAINER_" + key
    ids.append("#define %-34s %d" % (cname, nid))
    rows.append(row(cname, cls, pic, name, mus, "ITEM_CUSTOM_MOVES(%s)" % party, AI))
    md.append("- %s (id %d) = existing party %s" % (key, nid, party))
    nid += 1
ids.append("#define TRAINER_E4R2_FIRST                 %d" % FIRST)
ids.append("#define TRAINER_E4R2_LAST                  %d" % (nid - 1))
open(os.path.join(ROOT, "include/constants/opponents_e4r2.h"), "w").write(
    "// v3 E4 round 2 + rematch trainers (generated by tools_hns/e4r2/gen_trainers.py). Ids 1300-1339 are this block's.\n" + "\n".join(ids) + "\n")
open(os.path.join(ROOT, "src/data/trainer_parties_e4r2.h"), "w").write(
    "// Generated by tools_hns/e4r2/gen_trainers.py from crystal_legacy_teams.json. CL levels; rescaled at party creation (src/e4_round2.c).\n" + "\n".join(parties))
open(os.path.join(ROOT, "src/data/trainers_e4r2.h"), "w").write("// Generated; included inside gTrainers[].\n" + "\n".join(rows) + "\n")
open(os.path.join(ROOT, "tools_hns/e4r2/trainers_report.md"), "w").write("# E4 round 2 trainers\n\n" + "\n".join(md) + "\n\n## Substitutions\n\n" + "\n".join(sorted(set(report))) + "\n")
print("ids", FIRST, nid - 1)
