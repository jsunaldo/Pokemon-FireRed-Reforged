#!/usr/bin/env python3
"""Release check: does every battling NPC look like what you fight?  (Python 3.9, read-only)

For every object_event on every map that battles (trainer_type NORMAL / SEE_ALL_DIRECTIONS, or whose script runs a trainerbattle_* macro;
scripts are resolved through every .inc under data/) the tool resolves the TRAINER_ id and compares

  overworld graphics_id  <->  trainerClass  <->  trainerPic  <->  encounter music gender
  and, for Johto / Hoenn, the class the ORIGINAL game gave that trainer name:
    Johto  = Crystal + Crystal Legacy (parties.asm groups) + Heart & Soul (pokemonHnS trainers.h)
    Hoenn  = Emerald + Emerald Legacy (src/data/trainers.h)

  REAL  origclass   our class is not an equivalent of any class the original game(s) gave that trainer name
  REAL  gfxclass    overworld sprite cannot plausibly be that class (compatibility table GFX_OK below: old man vs psychic kid, etc.)
  REAL  gender      overworld sprite gender contradicts the battle pic gender
  REAL  classpic    battle pic does not belong to the trainer class (class says SAGE, pic says psychic kid)
  REAL  music       encounter-music / F_TRAINER_FEMALE gender contradicts the battle pic gender
  REAL  nobattle    battling object whose script resolves to no trainer id

Vanilla Kanto trainers (ids present in the first commit's opponents.h) are never compared: the owner rule is to leave them alone.
A vanilla trainer id re-used on a Johto / Hoenn object is compared (the object, not the trainer, is ours).
Ignore list: tools_hns/trainer_sprites_ignore.json  [{"trainer","map","kind","reason"}] ("map" optional, "*" glob ok) - every entry needs a reason.
Exit status 1 on any REAL not ignored.   Usage: check_trainer_sprites.py [-v] [--md OUT.md]"""
import fnmatch, glob, json, os, re, subprocess, sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
WS = ROOT.parent                      # "FireRed Legacy" (holds pokecrystal, pokemonHnS, pokeemerald, wt-*)
HOME = Path(os.path.expanduser("~"))

# ------------------------------------------------------------------ class vocabulary
def canon(c):
    """TRAINER_CLASS_RS_HIKER -> HIKER"""
    c = re.sub(r"^TRAINER_CLASS_", "", c or "")
    return re.sub(r"^RS_", "", c)


# Crystal group -> equivalent canonical classes in this ROM
CRYSTAL = {
    "Falkner": "LEADER", "Whitney": "LEADER", "Bugsy": "LEADER", "Morty": "LEADER", "Pryce": "LEADER", "Jasmine": "LEADER",
    "Chuck": "LEADER", "Clair": "LEADER", "Koga": "LEADER", "Brock": "LEADER", "Misty": "LEADER", "LtSurge": "LEADER", "Erika": "LEADER",
    "Sabrina": "LEADER", "Blaine": "LEADER", "Janine": "LEADER NINJA", "Will": "ELITE_FOUR", "Bruno": "ELITE_FOUR", "Karen": "ELITE_FOUR",
    "Champion": "CHAMPION ELITE_FOUR", "Rival1": "RIVAL RIVAL_EARLY RIVAL_LATE", "Rival2": "RIVAL RIVAL_EARLY RIVAL_LATE",
    "PokemonProf": "PKMN_PROF", "PKMNTrainer": "PKMN_TRAINER PLAYER", "PKMNTrainerF": "PKMN_TRAINER PLAYER", "Red": "CHAMPION PKMN_TRAINER",
    "Blue": "LEADER CHAMPION RIVAL_LATE", "Boss": "BOSS TEAM_ROCKET", "Archer": "TEAM_ROCKET BOSS",
    "Scientist": "SCIENTIST", "Youngster": "YOUNGSTER", "Schoolboy": "SCHOOL_KID", "BirdKeeper": "BIRD_KEEPER", "Lass": "LASS",
    "CooltrainerM": "COOLTRAINER DRAGON_TAMER EXPERT", "CooltrainerF": "COOLTRAINER EXPERT", "Beauty": "BEAUTY PARASOL_LADY LADY",
    "Pokemaniac": "POKEMANIAC COLLECTOR BUG_MANIAC", "GruntM": "TEAM_ROCKET", "GruntF": "TEAM_ROCKET", "ExecutiveM": "TEAM_ROCKET BOSS",
    "ExecutiveF": "TEAM_ROCKET BOSS", "Gentleman": "GENTLEMAN COLLECTOR", "Skier": "BEAUTY LASS COOLTRAINER BOARDER",
    "Teacher": "EXPERT LADY LASS", "BugCatcher": "BUG_CATCHER", "Fisher": "FISHERMAN", "SwimmerM": "SWIMMER_M", "SwimmerF": "SWIMMER_F",
    "Sailor": "SAILOR", "SuperNerd": "SUPER_NERD", "Guitarist": "GUITARIST ROCKER", "Hiker": "HIKER RUIN_MANIAC", "Biker": "BIKER",
    "Burglar": "BURGLAR", "Firebreather": "KINDLER", "Juggler": "JUGGLER", "Blackbelt": "BLACK_BELT", "Psychic": "PSYCHIC",
    "Picnicker": "PICNICKER", "Camper": "CAMPER", "Sage": "SAGE", "Medium": "HEX_MANIAC CHANNELER", "Boarder": "BOARDER BEAUTY LASS COOLTRAINER",
    "PokefanM": "POKEFAN COLLECTOR", "PokefanF": "POKEFAN LADY", "KimonoGirl": "KIMONO_GIRL", "Twins": "TWINS", "Officer": "OFFICER",
    "Mysticalman": "MYSTICAL_MAN PSYCHIC SAGE", "Yellow": "PKMN_TRAINER",
}
# Heart & Soul class -> equivalent canonical classes in this ROM (HnS keeps Gen-3 / Gen-4 names)
HNS = {"PSYCHIC_M": "PSYCHIC", "PSYCHIC_F": "PSYCHIC", "SCHOOL_KID_M": "SCHOOL_KID", "SCHOOL_KID_F": "SCHOOL_KID",
       "FIREBREATHER": "KINDLER", "POLICEMAN": "OFFICER", "TEAM_ROCKET_ADMIN": "TEAM_ROCKET BOSS", "ROCKET_ADMIN": "TEAM_ROCKET BOSS",
       "COOLTRAINER": "COOLTRAINER EXPERT DRAGON_TAMER", "LEADER": "LEADER", "ELITE_FOUR": "ELITE_FOUR", "SAGE": "SAGE",
       "PKMN_BREEDER": "PKMN_BREEDER", "PKMN_RANGER": "PKMN_RANGER", "TWINS": "TWINS YOUNG_COUPLE",
       "BEAUTY": "BEAUTY PARASOL_LADY LADY", "POKEFAN": "POKEFAN COLLECTOR", "COLLECTOR": "COLLECTOR POKEFAN GENTLEMAN",
       "GENTLEMAN": "GENTLEMAN COLLECTOR", "HIKER": "HIKER RUIN_MANIAC", "EXPERT": "EXPERT BLACK_BELT", "BLACK_BELT": "BLACK_BELT"}
# Emerald / Emerald Legacy class (already the same vocabulary; RS_ prefix is stripped by canon())
EM_EXTRA = {"COOLTRAINER_2": "COOLTRAINER", "TRIATHLETE": "TRIATHLETE", "RIVAL": "RIVAL BRENDAN_MAY", "COOLTRAINER": "COOLTRAINER EXPERT", "PKMN_TRAINER_1": "PKMN_TRAINER",
            "RS_PROTAG": "PKMN_TRAINER", "BATTLE_GIRL": "BATTLE_GIRL", "TEAM_MAGMA": "TEAM_MAGMA", "TEAM_AQUA": "TEAM_AQUA",
            "MAGMA_LEADER": "MAGMA_LEADER NAVEL_MAXIE_ARCHIE", "AQUA_LEADER": "AQUA_LEADER"}
# our class aliases (same class under another #define)
OUR_ALIAS = {"KIMONO_GIRL": "AROMA_LADY", "WINSTRATE": "PKMN_TRAINER_UNUSED", "BRENDAN_MAY": "BOARDER", "NAVEL_MAXIE_ARCHIE": "MAGMA_LEADER"}


def eq(c):
    return set(c.split())


# ------------------------------------------------------------------ pic vocabulary
FEMALE_PICS = {"CHANNELER", "HEX_MANIAC", "AROMA_LADY", "BATTLE_GIRL", "BEAUTY", "CRUSH_GIRL", "JANINE", "KIMONO_GIRL", "LADY", "LASS", "LEAF", "LEADER_ERIKA",
               "LEADER_MISTY", "LEADER_SABRINA", "LEADER_WHITNEY", "LEADER_JASMINE", "LEADER_CLAIR", "LEADER_ROXANNE", "LEADER_FLANNERY",
               "LEADER_WINONA", "ELITE_FOUR_LORELEI", "ELITE_FOUR_AGATHA", "ELITE_FOUR_KAREN", "ELITE_FOUR_PHOEBE", "ELITE_FOUR_GLACIA",
               "MAY_EM", "NURSE_JOY", "OFFICER_JENNY", "PARASOL_LADY", "PICNICKER", "POKEMON_BREEDER", "TWINS", "RS_TWINS", "RS_MAY_1", "RS_MAY_2",
               "PSYCHIC_F", "TUBER_F", "SWIMMER_F"}
NEUTRAL_PICS = {"COOL_COUPLE", "YOUNG_COUPLE", "RS_YOUNG_COUPLE", "SIS_AND_BRO", "RS_SIS_AND_BRO", "OLD_COUPLE", "SR_AND_JR", "CRUSH_KIN",
                "LEADER_TATE_AND_LIZA", "NAVEL_MAXIE_ARCHIE", "CHAMPION_RIVAL", "RIVAL_EARLY", "RIVAL_LATE", "RS_BRENDAN_1", "RS_BRENDAN_2",
                "BRENDAN_EM", "GOLD_GBC", "GOLD_HGSS", "SILVER_GBC", "SILVER_HGSS"}


def pic_gender(pic):
    p = re.sub(r"^TRAINER_PIC_", "", pic or "")
    if p in NEUTRAL_PICS:
        return None
    if p in FEMALE_PICS or p.endswith("_F") or p.startswith("RS_") and p[3:] in FEMALE_PICS or p.startswith("RS_") and p[3:].endswith("_F"):
        return "F"
    if "WILL" in p and False:
        return None
    return "M"


def pic_family(p):
    p = re.sub(r"^TRAINER_PIC_", "", p or "")
    p = re.sub(r"^RS_", "", p)
    p = re.sub(r"_(M|F|EM|HGSS|GBC)$", "", p)
    return p


# class -> pic families it may use (anything not listed must share the class name)
CLASS_PIC_OK = {
    "LEADER": {"LEADER_*", "JANINE"}, "ELITE_FOUR": {"ELITE_FOUR_*", "LEADER_KOGA"}, "CHAMPION": {"CHAMPION_*", "RED", "ELITE_FOUR_*"}, "BOSS": {"LEADER_GIOVANNI"},
    "TEAM_ROCKET": {"ROCKET_GRUNT"}, "TEAM_AQUA": {"AQUA_GRUNT"}, "TEAM_MAGMA": {"MAGMA_GRUNT"}, "AQUA_ADMIN": {"AQUA_ADMIN"},
    "MAGMA_ADMIN": {"MAGMA_ADMIN"}, "AQUA_LEADER": {"AQUA_LEADER_ARCHIE"}, "MAGMA_LEADER": {"MAGMA_LEADER_MAXIE", "NAVEL_MAXIE_ARCHIE"},
    "TRIATHLETE": {"CYCLING_TRIATHLETE", "RUNNING_TRIATHLETE", "SWIMMING_TRIATHLETE"}, "PKMN_BREEDER": {"POKEMON_BREEDER"},
    "PKMN_RANGER": {"POKEMON_RANGER"}, "PKMN_PROF": {"PROFESSOR_OAK", "PROF_ELM", "SCIENTIST"}, "PKMN_TRAINER": {"RED", "LEAF", "GOLD_*", "SILVER_*", "RS_*", "*_EM", "WALLY"},
    "RIVAL_EARLY": {"RIVAL_EARLY", "RIVAL_LATE"}, "RIVAL_LATE": {"RIVAL_LATE", "CHAMPION_RIVAL"}, "RIVAL": {"RS_*", "*_EM", "RIVAL_*", "WALLY"},
    "PLAYER": {"RED", "LEAF", "RS_*"}, "BRENDAN_MAY": {"RS_*", "*_EM"}, "KIMONO_GIRL": {"KIMONO_GIRL"}, "WINSTRATE": {"*"},
    "NINJA": {"JANINE"}, "AQUA_LEADER": {"AQUA_LEADER_ARCHIE"}, "OFFICER": {"OFFICER_JENNY", "ENGINEER"}, "NURSE": {"NURSE_JOY"},
    "MYSTICAL_MAN": {"EUSINE"}, "PSYCHIC": {"PSYCHIC"}, "POKEFAN": {"POKEFAN"}, "COOLTRAINER": {"COOLTRAINER"}, "EXPERT": {"EXPERT"}, "SCHOOL_KID": {"SCHOOL_KID"},
    "TUBER": {"TUBER"}, "SWIMMER_M": {"SWIMMER"}, "SWIMMER_F": {"SWIMMER"}, "HEX_MANIAC": {"HEX_MANIAC"},
}


def class_pic_ok(cls, pic):
    fam = pic_family(pic)
    allowed = CLASS_PIC_OK.get(cls)
    cn = re.sub(r"_(M|F)$", "", cls)
    if fam == cn or fam.startswith(cn) or cn.startswith(fam):
        return True
    if allowed:
        return any(fnmatch.fnmatch(fam, a) or fnmatch.fnmatch(re.sub(r"^TRAINER_PIC_", "", pic), a) for a in allowed)
    return False


# ------------------------------------------------------------------ overworld sprite table
FEMALE_GFX = {"BEAUTY", "COOLTRAINER_F", "CRUSH_GIRL", "LASS", "LITTLE_GIRL", "OLD_WOMAN", "PICNICKER", "ROCKET_F", "SWIMMER_F_WATER",
              "SWIMMER_F_LAND", "TUBER_F", "WOMAN_1", "WOMAN_2", "WOMAN_3", "WORKER_F", "KIMONO_GIRL", "NURSE", "HOENN_ROXANNE", "HOENN_FLANNERY",
              "HOENN_WINONA", "HOENN_LIZA", "JOHTO_WHITNEY", "JOHTO_JASMINE", "JOHTO_CLAIR", "MISTY", "ERIKA", "SABRINA", "E4_KAREN", "CROWN_PHOEBE",
              "CROWN_GLACIA", "CHANNELER", "GIRL", "JANINE", "LORELEI", "AGATHA", "LEAF", "MAY", "HOENN_MAY"}
NEUTRAL_GFX = {"WORKER_F", "WORKER_M", "VAR_0", "VAR_1", "VAR_2", "VAR_3", "VAR_4", "VAR_5", "VAR_6", "VAR_7", "VAR_8", "VAR_9", "VAR_A", "VAR_B",
               "VAR_C", "VAR_D", "VAR_E", "VAR_F", "HOENN_TATE", "NAVEL_MAXIE", "NAVEL_ARCHIE"}

ANY_M, ANY_F = "*M", "*F"
OLDERLY = {"GENTLEMAN", "POKEFAN", "SAGE", "COLLECTOR", "EXPERT", "RUIN_MANIAC", "OLD_COUPLE", "SCIENTIST", "SUPER_NERD", "HIKER",
           "FISHERMAN", "BLACK_BELT", "POKEMANIAC", "PKMN_PROF"}
# overworld sprite -> canonical classes it may stand in for.  ANY_M / ANY_F = any class of that gender (generic stand-in sprites).
GFX_OK = {
    "MAN": ANY_M, "BOY": ANY_M, "FAT_MAN": ANY_M, "BALDING_MAN": ANY_M, "WOMAN_1": ANY_F, "WOMAN_2": ANY_F, "WOMAN_3": ANY_F,
    "COOLTRAINER_M": ANY_M, "COOLTRAINER_F": ANY_F, "WORKER_F": ANY_F, "WORKER_M": ANY_M,
    "OLD_MAN_1": OLDERLY, "OLD_MAN_2": OLDERLY, "OLD_WOMAN": OLDERLY | {"LADY", "AROMA_LADY"},
    "BEAUTY": {"BEAUTY", "PARASOL_LADY", "LADY", "AROMA_LADY", "BATTLE_GIRL", "KIMONO_GIRL", "COOLTRAINER", "PKMN_BREEDER", "SWIMMER_F"},
    "LASS": ANY_F, "PICNICKER": ANY_F, "LITTLE_GIRL": {"TWINS", "LASS", "PICNICKER", "SCHOOL_KID", "YOUNG_COUPLE", "SIS_AND_BRO", "SR_AND_JR"},
    "LITTLE_BOY": {"SCHOOL_KID", "YOUNGSTER", "BUG_CATCHER", "RICH_BOY", "NINJA_BOY", "CAMPER", "TRIATHLETE", "SIS_AND_BRO", "SR_AND_JR"},
    "YOUNGSTER": {"YOUNGSTER", "BUG_CATCHER", "SCHOOL_KID", "CAMPER", "NINJA_BOY", "RICH_BOY", "TRIATHLETE", "BIRD_KEEPER", "PSYCHIC", "GAMER"},
    "BUG_CATCHER": {"BUG_CATCHER", "BUG_MANIAC", "YOUNGSTER"}, "CAMPER": {"CAMPER", "PKMN_RANGER", "YOUNGSTER", "TRIATHLETE", "NINJA_BOY"},
    "HIKER": {"HIKER", "RUIN_MANIAC", "KINDLER", "PKMN_BREEDER"}, "FISHER": {"FISHERMAN"}, "SAILOR": {"SAILOR"},
    "BLACK_BELT": {"BLACK_BELT", "EXPERT", "CRUSH_KIN"}, "BIKER": {"BIKER", "TRIATHLETE", "CUE_BALL", "ROCKER", "BOARDER"},
    "ROCKER": {"ROCKER", "BIRD_KEEPER", "JUGGLER", "COOLTRAINER", "GUITARIST", "BIKER", "CUE_BALL", "GAMER", "TAMER", "BURGLAR"},
    "SCIENTIST": {"SCIENTIST", "SUPER_NERD", "ENGINEER", "POKEMANIAC"},   # HnS draws its Pokemaniacs with the SUPER_NERD sprite = FRLG SCIENTIST, "GENTLEMAN": {"GENTLEMAN", "RICH_BOY", "COLLECTOR", "POKEFAN", "BURGLAR", "SCIENTIST"},
    "POKE_MANIAC": {"POKEMANIAC", "BUG_MANIAC", "BURGLAR", "COLLECTOR", "SUPER_NERD", "GAMER", "RUIN_MANIAC", "SCIENTIST"},
    "CHANNELER": {"CHANNELER", "HEX_MANIAC"}, "ROCKET_M": {"TEAM_ROCKET", "TEAM_AQUA", "TEAM_MAGMA", "AQUA_ADMIN", "MAGMA_ADMIN", "BOSS", "BURGLAR"},
    "ROCKET_F": {"TEAM_ROCKET", "TEAM_AQUA", "TEAM_MAGMA", "AQUA_ADMIN", "MAGMA_ADMIN"},
    "SWIMMER_M_WATER": {"SWIMMER_M", "TRIATHLETE", "SIS_AND_BRO"}, "SWIMMER_M_LAND": {"SWIMMER_M", "TRIATHLETE"},
    "SWIMMER_F_WATER": {"SWIMMER_F", "TRIATHLETE", "SIS_AND_BRO"}, "SWIMMER_F_LAND": {"SWIMMER_F", "TRIATHLETE"},
    "TUBER_M_LAND": {"TUBER"}, "TUBER_M_WATER": {"TUBER", "SIS_AND_BRO"}, "TUBER_F": {"TUBER"}, "CRUSH_GIRL": {"CRUSH_GIRL", "TRIATHLETE", "COOLTRAINER"},
    "POLICEMAN": {"OFFICER"}, "KIMONO_GIRL": {"KIMONO_GIRL"}, "MR_FUJI": {"PSYCHIC", "SAGE"},
}
# leaders / E4 / champions / rivals / named cast: their own sprite is the identity, any class that is a boss class is fine
CAST_PREFIX = ("HOENN_", "JOHTO_", "CROWN_", "E4_", "LORELEI", "BRUNO", "AGATHA", "LANCE", "BROCK", "MISTY", "LT_SURGE", "ERIKA", "KOGA",
               "SABRINA", "BLAINE", "GIOVANNI", "RED", "LEAF", "BLUE", "OAK", "RIVAL", "EUSINE", "STEVEN", "AGATHA", "NAVEL_", "GOLD", "SILVER",
               "MAY", "BRENDAN", "WALLY", "MAXIE", "ARCHIE", "ARIANA", "PETREL", "PROTON", "ARCHER", "JANINE", "ELM", "NURSE", "JOY", "JENNY",
               "FLYING_", "SS_", "KRIS", "CHAMPION", "WINSTRATE", "VAR_")
CAST_OK_CLASSES = {"LEADER", "ELITE_FOUR", "CHAMPION", "BOSS", "RIVAL", "RIVAL_EARLY", "RIVAL_LATE", "PKMN_TRAINER", "PLAYER", "PKMN_PROF", "NINJA",
                   "MAGMA_LEADER", "AQUA_LEADER", "TEAM_ROCKET", "TEAM_AQUA", "TEAM_MAGMA", "NURSE", "OFFICER", "BRENDAN_MAY", "WINSTRATE",
                   "PKMN_TRAINER_UNUSED", "AQUA_ADMIN", "MAGMA_ADMIN", "NAVEL_MAXIE_ARCHIE", "KIMONO_GIRL", "MYSTICAL_MAN"}


def gfx_gender(g):
    if g in NEUTRAL_GFX:
        return None
    return "F" if g in FEMALE_GFX else "M"


# ------------------------------------------------------------------ loading
def read(p):
    return Path(p).read_text(errors="replace")


def norm_name(s):
    return re.sub(r"[^A-Z0-9]", "", (s or "").upper())


def parse_trainers(path):
    """src/data/trainers*.h style: {TRAINER_ID: dict}."""
    out = {}
    t = read(path)
    for m in re.finditer(r"\[(TRAINER_\w+)\]\s*=\s*\{(.*?)\n\s*\},", t, re.S):
        b = m.group(2)

        def g(k):
            r = re.search(r"\.%s\s*=\s*([^,\n]+(?:\s*\|\s*[^,\n]+)*)\s*,[^\n]*\n" % k, b)
            return r.group(1).strip() if r else None
        nm = re.search(r'\.trainerName\s*=\s*_\("([^"]*)"\)', b)
        out[m.group(1)] = dict(cls=g("trainerClass"), music=g("encounterMusic_gender"), pic=g("trainerPic"), name=nm.group(1) if nm else "", file=str(path))
    return out


def load_ours():
    tr = {}
    for f in sorted(glob.glob(str(ROOT / "src/data/trainers*.h"))):
        tr.update(parse_trainers(f))
    return tr


def vanilla_ids():
    try:
        first = subprocess.check_output(["git", "-C", str(ROOT), "log", "--diff-filter=A", "--format=%H", "--", "include/constants/opponents.h"],
                                        text=True).split()[-1]
        t = subprocess.check_output(["git", "-C", str(ROOT), "show", "%s:include/constants/opponents.h" % first], text=True)
        return set(re.findall(r"#define\s+(TRAINER_\w+)\s", t))
    except Exception:
        return set()


def load_labels():
    lab = {}
    for f in glob.glob(str(ROOT / "data/**/*.inc"), recursive=True) + glob.glob(str(ROOT / "data/**/*.s"), recursive=True):
        parts = re.split(r"^(\w+)::?[ \t]*$", read(f), flags=re.M)
        for i in range(1, len(parts), 2):
            lab.setdefault(parts[i], parts[i + 1])
    return lab


def script_trainer(label, lab, depth=0):
    b = lab.get(label, "")
    m = re.search(r"trainerbattle_\w+\s+(TRAINER_\w+)", b)
    if m:
        return m.group(1)
    if depth < 3:
        for g in re.findall(r"^\s*(?:goto|call)(?:_if_\w+)?\s+(?:[\w]+,\s*)*([A-Za-z_]\w+)\s*$", b, re.M):
            if g in lab and g != label:
                r = script_trainer(g, lab, depth + 1)
                if r:
                    return r
    return None


def load_origins():
    """{'J': {name: set(canon classes)}, 'H': {...}} plus raw class strings for the report."""
    J, H = defaultdict(set), defaultdict(set)
    Jraw, Hraw = defaultdict(set), defaultdict(set)
    srcs = []
    for p in (WS / "pokecrystal/data/trainers/parties.asm", HOME / "Pokemon Legacy Sources/Pokemon_Crystal_Legacy/data/trainers/parties.asm"):
        if not p.exists():
            continue
        srcs.append(str(p))
        grp = None
        for ln in read(p).splitlines():
            m = re.match(r"^(\w+)Group:", ln)
            if m:
                grp = m.group(1)
                continue
            m = re.match(r"^\s*;\s*([A-Z0-9 .'&\-é♂♀]+?)\s*\(\d+\)", ln)
            if m and grp:
                key = norm_name(m.group(1))
                J[key] |= eq(CRYSTAL.get(grp, grp.upper()))
                Jraw[key].add("Crystal:" + grp.replace("Group", ""))
        # NAME@ lines carry the real in-game name (the comment is the same, but be safe)
        grp = None
        for ln in read(p).splitlines():
            m = re.match(r"^(\w+)Group:", ln)
            if m:
                grp = m.group(1)
                continue
            m = re.match(r'^\s*db\s+"([^"@]+)@"\s*,\s*TRAINERTYPE', ln)
            if m and grp:
                key = norm_name(m.group(1))
                J[key] |= eq(CRYSTAL.get(grp, grp.upper()))
                Jraw[key].add("Crystal:" + grp.replace("Group", ""))
    p = WS / "pokemonHnS/src/data/trainers.h"
    if p.exists():
        srcs.append(str(p))
        for tid, t in parse_trainers(p).items():
            c = canon(t["cls"])
            J[norm_name(t["name"])] |= eq(HNS.get(c, c))
            Jraw[norm_name(t["name"])].add("HnS:" + c)
    for p in (WS / "pokeemerald/src/data/trainers.h", WS / "Pokemon_Emerald_Legacy/src/data/trainers.h"):
        if not p.exists():
            continue
        srcs.append(str(p))
        for tid, t in parse_trainers(p).items():
            c = canon(t["cls"])
            H[norm_name(t["name"])] |= eq(EM_EXTRA.get(c, c))
            Hraw[norm_name(t["name"])].add("Emerald:" + c)
    return J, H, Jraw, Hraw, srcs


def load_regions():
    mg = json.loads(read(ROOT / "data/maps/map_groups.json"))
    hg = {g for g in mg["group_order"] if "Hoenn" in g}
    jg = {g for g in mg["group_order"] if "Johto" in g}
    reg = {}
    for g in mg["group_order"]:
        for n in mg[g]:
            reg[n] = "H" if g in hg else "J" if g in jg else "K"
    return reg


def music_gender(music):
    if not music:
        return None
    f = "F_TRAINER_FEMALE" in music
    base = music.split("|")[0].strip()
    if base == "TRAINER_ENCOUNTER_MUSIC_FEMALE":      # MUSIC_GIRL is shared by male Tubers / Young Couples, so it says nothing
        f = True
    if f:
        return "F"
    if base == "TRAINER_ENCOUNTER_MUSIC_MALE":
        return "M"
    return None            # INTENSE / COOL / AQUA / MAGMA / TWINS / ... are gender-neutral tunes


# ------------------------------------------------------------------ main
def main():
    verbose = "-v" in sys.argv
    mdout = sys.argv[sys.argv.index("--md") + 1] if "--md" in sys.argv else None
    tr = load_ours()
    van = vanilla_ids()
    lab = load_labels()
    J, H, Jraw, Hraw, srcs = load_origins()
    reg = load_regions()
    ign = json.loads(read(HERE / "trainer_sprites_ignore.json")) if (HERE / "trainer_sprites_ignore.json").exists() else []
    bad_ign = [i for i in ign if not str(i.get("reason", "")).strip()]
    rows, seen_pairs = [], set()
    nbattle = 0

    def add(kind, mp, idx, o, tid, detail):
        rows.append(dict(kind=kind, map=mp, idx=idx, gfx=o["graphics_id"].replace("OBJ_EVENT_GFX_", ""), trainer=tid, detail=detail))

    # trainers referenced anywhere in the maps (class/pic/music checks are per trainer, gfx checks per object)
    checked_tr = set()
    for d in sorted(glob.glob(str(ROOT / "data/maps/*/map.json"))):
        mp = os.path.basename(os.path.dirname(d))
        for idx, o in enumerate(json.loads(read(d)).get("object_events", [])):
            tid = script_trainer(o.get("script", ""), lab)
            battles = o.get("trainer_type") in ("TRAINER_TYPE_NORMAL", "TRAINER_TYPE_SEE_ALL_DIRECTIONS") or tid
            if not battles:
                continue
            nbattle += 1
            if not tid:
                add("nobattle", mp, idx, o, None, "trainer_type %s but script %s runs no trainerbattle" % (o.get("trainer_type"), o.get("script")))
                continue
            T = tr.get(tid)
            if T is None:
                add("nobattle", mp, idx, o, tid, "trainer id not in any src/data/trainers*.h")
                continue
            r = reg.get(mp, "K")
            if tid in van and r == "K":
                continue
            g = o["graphics_id"].replace("OBJ_EVENT_GFX_", "")
            cls, pic = canon(T["cls"]), T["pic"]
            cls = {"RS_AROMA_LADY": "AROMA_LADY"}.get(cls, cls)
            ccls = OUR_ALIAS.get(cls, cls) if T["cls"] and "KIMONO" in T["name"].upper() else cls
            # ---- object-level: sprite vs class / gender
            ok = GFX_OK.get(g)
            is_cast = g.startswith(CAST_PREFIX)
            if is_cast:
                if cls not in CAST_OK_CLASSES:
                    add("gfxclass", mp, idx, o, tid, "cast sprite %s fights as class %s (%s)" % (g, cls, pic))
            elif ok is None:
                pass                                   # unknown sprite: nothing to say
            else:
                pg, gg = pic_gender(pic), gfx_gender(g)
                if ok in (ANY_M, ANY_F):
                    want = "M" if ok == ANY_M else "F"
                    if pg is not None and pg != want:
                        add("gender", mp, idx, o, tid, "sprite %s (%s) vs pic %s (%s)" % (g, want, pic, pg))
                else:
                    cn = re.sub(r"_(M|F)$", "", cls)
                    if cn not in ok and cls not in ok:
                        add("gfxclass", mp, idx, o, tid, "sprite %s cannot be class %s (pic %s)" % (g, cls, pic))
                    elif pg is not None and gg is not None and pg != gg:
                        add("gender", mp, idx, o, tid, "sprite %s (%s) vs pic %s (%s)" % (g, gg, pic, pg))
            # ---- trainer-level, once
            if tid in checked_tr:
                continue
            checked_tr.add(tid)
            if not class_pic_ok(cls, pic):
                add("classpic", mp, idx, o, tid, "class %s uses pic %s" % (cls, pic))
            mg, pg = music_gender(T["music"]), pic_gender(pic)
            if mg and pg and mg != pg:
                add("music", mp, idx, o, tid, "music %s (%s) vs pic %s (%s)" % (T["music"], mg, pic, pg))
            if not (T["music"] and "F_TRAINER_FEMALE" in T["music"]) and pg == "F" and mg is None and not is_cast and False:
                pass
            key = norm_name(T["name"])
            origin = J if r == "J" else H if r == "H" else None
            raw = Jraw if r == "J" else Hraw
            if origin is not None and key in origin:
                allowed = origin[key]
                if cls not in allowed and ccls not in allowed and cls not in CAST_OK_CLASSES:
                    add("origclass", mp, idx, o, tid, "class %s but original = %s" % (cls, ",".join(sorted(raw[key]))))
                elif cls not in allowed and ccls not in allowed:
                    pass
    live, ignored = [], []
    for r in rows:
        hit = any(i.get("kind") in (None, r["kind"]) and fnmatch.fnmatch(r["trainer"] or "", i.get("trainer", "*")) and
                  fnmatch.fnmatch(r["map"], i.get("map", "*")) for i in ign if str(i.get("reason", "")).strip())
        (ignored if hit else live).append(r)
    for r in live:
        print("REAL  %-9s %-32s %-14s %-28s %s" % (r["kind"], r["map"], r["gfx"], r["trainer"], r["detail"]))
    for i in bad_ign:
        print("IGNORE ENTRY WITHOUT REASON:", i)
    print("check_trainer_sprites: %d battling objects, %d REAL (%d ignored); origins: %s" %
          (nbattle, len(live), len(ignored), ", ".join(os.path.basename(os.path.dirname(os.path.dirname(os.path.dirname(s)))) or s for s in srcs)))
    if mdout:
        Path(mdout).write_text("\n".join("%s\t%s\t%s\t%s\t%s\t%s" % (r["kind"], r["map"], r["idx"], r["gfx"], r["trainer"], r["detail"]) for r in rows))
    return 1 if live or bad_ign else 0


if __name__ == "__main__":
    sys.exit(main())
