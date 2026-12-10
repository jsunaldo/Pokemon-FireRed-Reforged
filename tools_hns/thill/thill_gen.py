#!/usr/bin/env python3
"""v3 Johto Trainer Hill: floors, trainers, scripts, map events.   Run AFTER tools_hns/hns_thill.py, from anywhere:
    python3 tools_hns/hns_thill.py && python3 tools_hns/thill/thill_gen.py        (idempotent)

HnS (Emerald) builds the four floors at map load from e-Reader style data, so the shipped map.bin is an empty green field under a
5-row entrance strip.  This bakes HnS's own 'Normal' challenge floor layouts (graphics/trainer_hill/maps_normal/floor_N: metatiles,
collision) and trainer positions/facings/sight ranges into the FR layouts -- a deliberate change from the HnS map.bin.
Trainers are our own eight (Gen 1-3 only, ids 2550..2557, Johto-route scaled), plain scripted trainerbattle + a play-time clock
(src/johto_trainer_hill.c).  Flags FLAG_EXT_GENERAL 1680..1689, VARs VAR_EXT 100..109 (include/constants/flags_thill.h).
"""
import json, os, re, struct, sys
from collections import deque
from pathlib import Path

WT = Path(__file__).resolve().parent.parent.parent
HNS = WT.parent / "pokemonHnS"
os.chdir(WT)
FIRST = 2550

# ------------------------------------------------------------------------------------------------ trainers
M, F = "M", "F"
CLS = {  # key: (TRAINER_CLASS, TRAINER_PIC, encounter music, overworld gfx)
    "BLACK_BELT": ("TRAINER_CLASS_BLACK_BELT", "TRAINER_PIC_BLACK_BELT", "TRAINER_ENCOUNTER_MUSIC_SUSPICIOUS", "OBJ_EVENT_GFX_BLACK_BELT"),
    "SWIMMER_F": ("TRAINER_CLASS_SWIMMER_F", "TRAINER_PIC_SWIMMER_F", "TRAINER_ENCOUNTER_MUSIC_FEMALE | F_TRAINER_FEMALE", "OBJ_EVENT_GFX_SWIMMER_F_LAND"),
    "HIKER": ("TRAINER_CLASS_HIKER", "TRAINER_PIC_HIKER", "TRAINER_ENCOUNTER_MUSIC_SUSPICIOUS", "OBJ_EVENT_GFX_HIKER"),
    "PICNICKER": ("TRAINER_CLASS_PICNICKER", "TRAINER_PIC_PICNICKER", "TRAINER_ENCOUNTER_MUSIC_FEMALE | F_TRAINER_FEMALE", "OBJ_EVENT_GFX_PICNICKER"),
    "SUPER_NERD": ("TRAINER_CLASS_SUPER_NERD", "TRAINER_PIC_SUPER_NERD", "TRAINER_ENCOUNTER_MUSIC_SUSPICIOUS", "OBJ_EVENT_GFX_SCIENTIST"),
    "BEAUTY": ("TRAINER_CLASS_BEAUTY", "TRAINER_PIC_BEAUTY", "TRAINER_ENCOUNTER_MUSIC_FEMALE | F_TRAINER_FEMALE", "OBJ_EVENT_GFX_BEAUTY"),
    "DRAGON_TAMER": ("TRAINER_CLASS_DRAGON_TAMER", "TRAINER_PIC_DRAGON_TAMER", "TRAINER_ENCOUNTER_MUSIC_INTENSE", "OBJ_EVENT_GFX_COOLTRAINER_M"),
    "COOLTRAINER_F": ("TRAINER_CLASS_COOLTRAINER", "TRAINER_PIC_COOLTRAINER_F", "TRAINER_ENCOUNTER_MUSIC_FEMALE | F_TRAINER_FEMALE", "OBJ_EVENT_GFX_COOLTRAINER_F"),
}
FLOOR_IV = {0: 90, 1: 100, 2: 115, 3: 135}
FLOOR_AI = {0: "AI_SCRIPT_CHECK_BAD_MOVE", 1: "AI_SCRIPT_CHECK_BAD_MOVE",
            2: "AI_SCRIPT_CHECK_BAD_MOVE | AI_SCRIPT_TRY_TO_FAINT",
            3: "AI_SCRIPT_CHECK_BAD_MOVE | AI_SCRIPT_TRY_TO_FAINT | AI_SCRIPT_CHECK_VIABILITY"}
# floor, slot (0/1 = HnS trainer slot: position/facing/range come from the HnS floor data), key, name, class, party
# party: (species, DATA level, item, moves).  Levels are data levels: JohtoRouteScaleLevel shifts the whole group (peak 64) per badge count.
T = [
 dict(f=0, s=0, k="AMOS", name="AMOS", cls="BLACK_BELT",
      party=[("HITMONLEE", 48, None, ["HI_JUMP_KICK", "BRICK_BREAK", "ROCK_SLIDE", "ENDURE"]),
             ("MACHOKE", 50, None, ["CROSS_CHOP", "EARTHQUAKE", "ROCK_SLIDE", "BULK_UP"]),
             ("PRIMEAPE", 51, None, ["CROSS_CHOP", "ROCK_SLIDE", "SCREECH", "THRASH"])],
      seen="Welcome to the first floor!\\nLet's see if you can keep up!", beaten="Too slow to stop you!",
      after="Keep climbing.\\nThe clock is still running!"),
 dict(f=0, s=1, k="BETH", name="BETH", cls="SWIMMER_F",
      party=[("GOLDUCK", 48, None, ["SURF", "PSYCHIC", "ICE_BEAM", "DISABLE"]),
             ("SEAKING", 50, None, ["WATERFALL", "ICE_BEAM", "MEGAHORN", "AGILITY"]),
             ("STARMIE", 51, None, ["SURF", "PSYCHIC", "ICE_BEAM", "RECOVER"])],
      seen="Don't rush past me!\\nThe water here runs deep!", beaten="I got swept away...",
      after="Go on up.\\nMind the next floor."),
 dict(f=1, s=0, k="CARL", name="CARL", cls="HIKER",
      party=[("GOLEM", 52, None, ["EARTHQUAKE", "ROCK_SLIDE", "EXPLOSION", "DEFENSE_CURL"]),
             ("STEELIX", 53, "METAL_COAT", ["IRON_TAIL", "EARTHQUAKE", "ROCK_SLIDE", "SANDSTORM"]),
             ("DONPHAN", 53, None, ["EARTHQUAKE", "ROCK_SLIDE", "BODY_SLAM", "ROLLOUT"]),
             ("RHYDON", 54, "HARD_STONE", ["EARTHQUAKE", "ROCK_SLIDE", "MEGAHORN", "SWORDS_DANCE"])],
      seen="This floor is a maze of rock.\\nI'm the boulder in your way!", beaten="Cracked like a rock!",
      after="Mind your step.\\nThe stairs are past the last turn."),
 dict(f=1, s=1, k="DORA", name="DORA", cls="PICNICKER",
      party=[("ARCANINE", 52, "CHARCOAL", ["FLAMETHROWER", "EXTREME_SPEED", "CRUNCH", "IRON_TAIL"]),
             ("MILOTIC", 53, None, ["SURF", "ICE_BEAM", "RECOVER", "TOXIC"]),
             ("VENUSAUR", 53, "MIRACLE_SEED", ["SOLAR_BEAM", "SLUDGE_BOMB", "SLEEP_POWDER", "SYNTHESIS"]),
             ("GYARADOS", 54, "MYSTIC_WATER", ["WATERFALL", "DRAGON_DANCE", "EARTHQUAKE", "HYPER_BEAM"])],
      seen="A trainer on the move!\\nAnd I'm right in your path!", beaten="You blew right past me!",
      after="Hurry!\\nEvery second counts."),
 dict(f=2, s=0, k="EMIL", name="EMIL", cls="SUPER_NERD",
      party=[("ALAKAZAM", 56, "TWISTED_SPOON", ["PSYCHIC", "RECOVER", "SHADOW_BALL", "THUNDER_WAVE"]),
             ("GENGAR", 56, "SPELL_TAG", ["SHADOW_BALL", "SLUDGE_BOMB", "THUNDERBOLT", "HYPNOSIS"]),
             ("WEEZING", 57, None, ["SLUDGE_BOMB", "THUNDERBOLT", "FIRE_BLAST", "EXPLOSION"]),
             ("MAGNETON", 57, "MAGNET", ["THUNDERBOLT", "THUNDER_WAVE", "TRI_ATTACK", "SCREECH"])],
      seen="Third floor, third degree.\\nYour moves are predictable!", beaten="My calculations were off...",
      after="So many variables.\\nKeep going."),
 dict(f=2, s=1, k="FAYE", name="FAYE", cls="BEAUTY",
      party=[("JYNX", 56, "NEVER_MELT_ICE", ["ICE_BEAM", "PSYCHIC", "LOVELY_KISS", "SHADOW_BALL"]),
             ("CLEFABLE", 57, None, ["SOFT_BOILED", "THUNDERBOLT", "ICE_BEAM", "MINIMIZE"]),
             ("ROSELIA", 57, None, ["GIGA_DRAIN", "SLUDGE_BOMB", "SLEEP_POWDER", "TOXIC"]),
             ("GARDEVOIR", 58, "TWISTED_SPOON", ["PSYCHIC", "THUNDERBOLT", "CALM_MIND", "SHADOW_BALL"]),
             ("SLOWKING", 58, "LEFTOVERS", ["SURF", "PSYCHIC", "YAWN", "CALM_MIND"])],
      seen="You've come a long way, dear.\\nShall we dance?", beaten="Oh my, you're quick!",
      after="The last floor is not for\\nthe faint of heart."),
 dict(f=3, s=0, k="GUS", name="GUS", cls="DRAGON_TAMER",
      party=[("DRAGONITE", 61, "DRAGON_FANG", ["OUTRAGE", "EARTHQUAKE", "EXTREME_SPEED", "DRAGON_DANCE"]),
             ("KINGDRA", 61, None, ["SURF", "ICE_BEAM", "HYDRO_PUMP", "DRAGON_BREATH"]),
             ("FLYGON", 62, None, ["EARTHQUAKE", "DRAGON_CLAW", "FLAMETHROWER", "ROCK_SLIDE"]),
             ("SALAMENCE", 62, "LEFTOVERS", ["DRAGON_CLAW", "FIRE_BLAST", "EARTHQUAKE", "DRAGON_DANCE"]),
             ("TYRANITAR", 63, "SOFT_SAND", ["CRUNCH", "EARTHQUAKE", "ROCK_SLIDE", "FIRE_BLAST"])],
      seen="Almost at the top!\\nI guard the last stairs!", beaten="The stairs are yours.",
      after="The owner waits on the roof.\\nDon't dawdle."),
 dict(f=3, s=1, k="HANA", name="HANA", cls="COOLTRAINER_F",
      party=[("VAPOREON", 62, None, ["SURF", "ICE_BEAM", "ACID_ARMOR", "WISH"]),
             ("JOLTEON", 62, "MAGNET", ["THUNDERBOLT", "THUNDER_WAVE", "SHADOW_BALL", "PIN_MISSILE"]),
             ("FLAREON", 63, "CHARCOAL", ["FIRE_BLAST", "QUICK_ATTACK", "SHADOW_BALL", "IRON_TAIL"]),
             ("ESPEON", 63, "TWISTED_SPOON", ["PSYCHIC", "SHADOW_BALL", "MORNING_SUN", "REFLECT"]),
             ("UMBREON", 63, "LEFTOVERS", ["FAINT_ATTACK", "TOXIC", "MOONLIGHT", "CONFUSE_RAY"]),
             ("SNORLAX", 64, "LEFTOVERS", ["BODY_SLAM", "EARTHQUAKE", "SHADOW_BALL", "CURSE"])],
      seen="You made it to the top floor.\\nI'm the last test!", beaten="Splendid!\\nGo and meet the owner!",
      after="The roof is just upstairs.\\nSee how fast you were!"),
]
for i, t in enumerate(T):
    t["id"] = FIRST + i
    t["const"] = "TRAINER_THILL_" + t["k"]
    t["sym"] = "Thill" + t["k"].capitalize()
    t["script"] = "Thill_EventScript_" + t["k"].capitalize()
LAST = FIRST + len(T) - 1
assert [t["k"] for t in T] == ["AMOS", "BETH", "CARL", "DORA", "EMIL", "FAYE", "GUS", "HANA"]
assert len({t["k"][0] for t in T}) == len(T), "fiction rule: unique first letters"

# ------------------------------------------------------------------------------------------------ validation vs this build
def defs(path, prefix):
    return set(re.findall(r"#define (%s\w+)" % prefix, Path(path).read_text()))
SPECIES, MOVES, ITEMS = defs("include/constants/species.h", "SPECIES_"), defs("include/constants/moves.h", "MOVE_"), defs("include/constants/items.h", "ITEM_")
_pd = Path("include/constants/pokedex.h").read_text()
_enum = _pd[_pd.index("NATIONAL_DEX_NONE"):_pd.index("NATIONAL_DEX_DEOXYS") + 40]
dex = {n: i for i, n in enumerate(re.findall(r"NATIONAL_DEX_(\w+)", _enum))}   # enum order = national number (NONE = 0)
for t in T:
    for sp, lv, it, mv in t["party"]:
        assert "SPECIES_" + sp in SPECIES, sp
        assert int(dex[sp]) <= 386, (sp, "not Gen 1-3")
        assert it is None or "ITEM_" + it in ITEMS, it
        assert len(mv) == 4 and all("MOVE_" + m in MOVES for m in mv), (sp, mv)
        assert 2 <= lv <= 100

# ------------------------------------------------------------------------------------------------ floors (layout bake)
W, H, MARGIN = 16, 21, 5
COORDS = {  # from HnS sFloors_Normal .map: trainerCoords, TRAINER_DIRS (slot 0 = LOW nibble = 2nd macro arg), TRAINER_RANGE (same)
    0: [((11, 1), "DOWN", 1), ((13, 2), "LEFT", 2)],
    1: [((4, 11), "RIGHT", 5), ((9, 14), "UP", 3)],
    2: [((5, 2), "RIGHT", 3), ((9, 2), "LEFT", 3)],
    3: [((7, 4), "DOWN", 3), ((7, 10), "UP", 3)],
}
FLOORS = ["1F", "2F", "3F", "4F"]


def block(meta, coll):
    return (meta & 0x3FF) | (coll << 10) | (3 << 12)


def build_floor(n):
    tmpl = (HNS / ("data/layouts/TrainerHill_%s/map.bin" % FLOORS[n])).read_bytes()
    cells = list(struct.unpack("<%dH" % (W * H), tmpl))
    md = (HNS / ("graphics/trainer_hill/maps_normal/floor_%d/metatiles.bin" % n)).read_bytes()
    cd = struct.unpack("<16H", (HNS / ("graphics/trainer_hill/maps_normal/floor_%d/collision.bin" % n)).read_bytes())
    for y in range(16):
        for x in range(W):
            cells[(MARGIN + y) * W + x] = block(md[y * W + x] + 640, (cd[y] >> (15 - x)) & 1)
    return cells


def collision(cells, x, y):
    return (cells[y * W + x] >> 10) & 3


def sight_tiles(cells, x, y, face, rng):
    dx, dy = {"UP": (0, -1), "DOWN": (0, 1), "LEFT": (-1, 0), "RIGHT": (1, 0)}[face]
    out = set()
    for d in range(1, rng + 1):
        tx, ty = x + dx * d, y + dy * d
        if not (0 <= tx < W and 0 <= ty < H) or collision(cells, tx, ty):
            break
        out.add((tx, ty))
    return out


_attr = (WT / "data/tilesets/secondary/hns_trainer_hill/metatile_attributes.bin").read_bytes()
MB_JUMP_SOUTH = 0x3B


def is_ledge_south(cells, x, y):
    mid = cells[y * W + x] & 0x3FF
    return mid >= 640 and (struct.unpack_from("<I", _attr, (mid - 640) * 4)[0] & 0xFF) == MB_JUMP_SOUTH


def bfs(cells, start, blocked):
    """Reachable tiles.  Walls block; a south-jump ledge (the blue bars: collision bit set but MB_JUMP_SOUTH, so ShouldJumpLedge
    fires first) can only be crossed moving south, landing two tiles down on a free tile."""
    seen, q = {start}, deque([start])
    while q:
        x, y = q.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if not (0 <= nx < W and 0 <= ny < H):
                continue
            if is_ledge_south(cells, nx, ny):
                if (dx, dy) == (0, 1) and ny + 1 < H and not collision(cells, nx, ny + 1) and (nx, ny + 1) not in blocked:
                    t = (nx, ny + 1)
                    if t not in seen:
                        seen.add(t); q.append(t)
                continue
            if (nx, ny) not in seen and not collision(cells, nx, ny) and (nx, ny) not in blocked:
                seen.add((nx, ny)); q.append((nx, ny))
    return seen


floor_cells, floor_report = {}, {}
for n in range(4):
    cells = build_floor(n)
    floor_cells[n] = cells
    tr = []
    for (cx, cy), face, rng in COORDS[n]:
        x, y = cx, cy + MARGIN
        assert not collision(cells, x, y), ("trainer on a wall tile", n, x, y)
        tr.append((x, y, face, rng))
    COORDS[n] = tr
    obstacles = {(x, y) for x, y, _, _ in tr}
    sight = set()
    for x, y, f, r in tr:
        sight |= sight_tiles(cells, x, y, f, r)
    start, goal = (2, 2), (12, 2)   # tile below each stair warp (stairs at (2,1) and (12,1))
    open_all = bfs(cells, start, obstacles)
    open_nosight = bfs(cells, start, obstacles | sight) if start not in sight else set()
    floor_report[n] = {"trainers": tr, "stairs_reachable": goal in open_all, "bypass_without_sight": goal in open_nosight}
    assert goal in open_all, ("floor unsolvable", n)
    lay = WT / ("data/layouts/TrainerHill_%s/map.bin" % FLOORS[n])
    lay.write_bytes(struct.pack("<%dH" % (W * H), *cells))
(WT / "tools_hns/thill/thill_floor_report.json").write_text(json.dumps(floor_report, indent=1))
print("floors:", json.dumps(floor_report))

# ------------------------------------------------------------------------------------------------ constants + trainer data
c = ["// v3 Johto Trainer Hill pack (generated by tools_hns/thill/thill_gen.py). Ids %d..%d (after the fled-Rockets block)." % (FIRST, LAST),
     "// Johto-route scaled (IsJohtoRouteScaledTrainer): one location group, top mon = (70 + Johto badges + 1) - 8, the group shifts together."]
for t in T:
    c.append("#define %-40s %d" % (t["const"], t["id"]))
c += ["#define TRAINER_THILL_FIRST                      %d" % FIRST, "#define TRAINER_THILL_LAST                       %d" % LAST,
      "#define TRAINER_THILL_COUNT_END                  %d // first id after the Trainer Hill block" % (LAST + 1), ""]
Path("include/constants/opponents_thill.h").write_text("\n".join(c))

tr, pt = ["// Generated by tools_hns/thill/thill_gen.py; included inside gTrainers[]."], \
         ["// v3 Johto Trainer Hill. Levels are DATA levels; JohtoRouteScaleLevel() rescales the whole group at party creation."]
for t in T:
    cls, pic, mus, _ = CLS[t["cls"]]
    items = "{ITEM_HYPER_POTION}" if t["f"] >= 2 else "{}"
    tr.append("""    [%s] = {
        .trainerClass = %s,
        .encounterMusic_gender = %s,
        .trainerPic = %s,
        .trainerName = _("%s"),
        .items = %s,
        .doubleBattle = FALSE,
        .aiFlags = %s,
        .party = ITEM_CUSTOM_MOVES(sParty_%s),
    },""" % (t["const"], cls, mus, pic, t["name"], items, FLOOR_AI[t["f"]], t["sym"]))
    pt.append("static const struct TrainerMonItemCustomMoves sParty_%s[] = {" % t["sym"])
    for sp, lv, it, mv in t["party"]:
        pt.append("    { .iv = %d, .lvl = %d, .species = SPECIES_%s, .heldItem = %s, .moves = {%s} }," %
                  (FLOOR_IV[t["f"]], lv, sp, "ITEM_" + it if it else "ITEM_NONE", ", ".join("MOVE_" + m for m in mv)))
    pt.append("};\n")
Path("src/data/trainers_thill.h").write_text("\n".join(tr) + "\n")
Path("src/data/trainer_parties_thill.h").write_text("\n".join(pt))

# ------------------------------------------------------------------------------------------------ scripts + text
def string_block(label, txt):
    parts = re.split(r"(\\n|\\p|\\l)", txt)
    segs, cur = [], ""
    for p in parts:
        if p in ("\\n", "\\p", "\\l"):
            cur += p; segs.append(cur); cur = ""
        else:
            cur += p
    if cur:
        segs.append(cur)
    out = ["%s:" % label]
    for j, sg in enumerate(segs):
        out.append('\t.string "%s%s"' % (sg, "$" if j == len(segs) - 1 else ""))
    return "\n".join(out) + "\n"


TEXTS = {
 # courtyard
 "Thill_Text_CourtyardYoungster": "The TRAINER HILL has four floors\\nof tough TRAINERS.\\pReach the roof and the owner\\nhas a gift for you!",
 "Thill_Text_CourtyardBattleGirl": "They time you from the reception\\ncounter all the way to the roof.\\pI keep losing to the TRAINER\\non the second floor!",
 "Thill_Text_CourtyardSailor": "I came all the way from the coast\\nto climb this hill.\\pThe TRAINERS up there are no joke.",
 "Thill_Text_HillSign": "TRAINER HILL\\nFour floors of TRAINERS, one clock.\\pReception is straight ahead.",
 "Thill_Text_TentArena": "BATTLE TENT: ARENA\\nMay the Greatest Teams Gather!\\pCurrently closed.",
 "Thill_Text_TentPalace": "BATTLE TENT: PALACE\\nFeast Your Eyes on Battles!\\pCurrently closed.",
 "Thill_Text_TentFactory": "BATTLE TENT: FACTORY\\nFind it! The ultimate POKéMON!\\pCurrently closed.",
 # entrance
 "Thill_Text_Welcome": "Welcome!\\pThis is the TRAINER HILL where you\\ncan take on four floors of\\lTRAINERS against the clock!",
 "Thill_Text_LikeToChallenge": "Would you like to challenge the\\nwaiting TRAINERS?\\pYour POKéMON will be fully healed\\nand I will start the clock.",
 "Thill_Text_Go": "I will time your progress.\\nBest of luck!\\pOn your marks...\\pGet set...\\pGo!",
 "Thill_Text_VisitAgain": "Please do visit us again!",
 "Thill_Text_ChallengeEnded": "Your challenge here has ended.\\pYour POKéMON are fully healed.\\nPlease come back and try again!",
 "Thill_Text_HopeYouGiveItYourBest": "I hope you give it your best.",
 "Thill_Text_ThankYouForPlaying": "Welcome to TRAINER HILL!\\pTo start a timed climb, step up\\nto the counter on the left.\\pThe fastest time is posted on\\nthe Time Board.",
 "Thill_Text_NurseWelcome": "Welcome!\\nWould you like me to heal your\\nPOKéMON?",
 "Thill_Text_NurseDone": "Thank you for waiting.\\nYour POKéMON are fully healed!",
 "Thill_Text_NurseNo": "Please come again!",
 "Thill_Text_ClerkWelcome": "Welcome! How may I serve you?",
 "Thill_Text_ClerkBye": "Please come again!",
 "Thill_Text_Girl": "Do you see the Time Board over there?\\pMy friends and I are trying to see\\nwho can reach the top in the least\\ltime.",
 "Thill_Text_Man": "Who knows what sort of TRAINERS\\nand POKéMON combos are ahead?\\pAll I know is that I'll knock aside\\nanyone that stands in my way!",
 "Thill_Text_Man2": "I heard the owner on the roof has\\na marvelous gift for anyone who\\lreaches the top.\\pBut only the first time!",
 "Thill_Text_BoardNone": "TIME BOARD\\pNobody has reached the roof yet.",
 "Thill_Text_BoardBest": "TIME BOARD\\pFastest climb:\\n{STR_VAR_1} min. {STR_VAR_2} sec.",
 # roof
 "Thill_Text_OwnerArrived": "Hm! Hm!\\pYou finally came!\\nYes, you have arrived!\\pI watched you on your way up.\\nMarvelous battling! Bravo, indeed!",
 "Thill_Text_OwnerGift": "For a marvelous someone like you,\\nI have a most marvelous gift!",
 "Thill_Text_OwnerBagFull": "Oh, no, full up with things!\\nYou'll be back later for this!",
 "Thill_Text_OwnerGiftDone": "Take care of them!",
 "Thill_Text_OwnerTime": "Your time was {STR_VAR_1} min.\\n{STR_VAR_2} sec.",
 "Thill_Text_OwnerNewRecord": "Oh, hold on here! Did you possibly get\\nhere marvelously quickly?\\pHow splendid! I'll have the Time\\nBoard at reception updated!",
 "Thill_Text_OwnerNoRecord": "But, oh...\\nYou weren't very quick getting here.",
 "Thill_Text_OwnerBye": "Perhaps it would please me more if you\\narrived zippier next time.\\pUntil we meet again, amigo!",
 "Thill_Text_OwnerIdle": "Fancy a climb? The reception counter\\nis down the elevator.\\pI shall be right here, amigo!",
 # elevator
 "Thill_Text_GateBlocked": "A TRAINER on this floor still\\nstands in your way!",
 "Thill_Text_ReturnToReception": "Would you like to return to\\nthe reception counter?",
 "Thill_Text_ReturnEndsRun": "Going down now will end your\\nchallenge and no time is recorded.\\pReturn to the reception counter?",
}

S = []
A = S.append
A("@ v3 Johto Trainer Hill (HnS port).  Generated by tools_hns/thill/thill_gen.py -- edit the generator, not this file.")
A("@ Plain trainerbattle scripts + a play-time clock (src/johto_trainer_hill.c).  VAR_THILL_STATE: 0 no run, 1 run in progress.")
A("@ A run ends when the owner on the roof is spoken to (time recorded) or on arrival at the reception hall with state 1")
A("@ (lost / walked out / elevator early): ThillAbortRun, party healed, trainers stand up again.\n")
# ---- trainers
for t in T:
    A("%s::" % t["script"])
    A("\ttrainerbattle_single %s, %s_Text_Seen, %s_Text_Beaten" % (t["const"], t["script"], t["script"]))
    A("\tmsgbox %s_Text_After, MSGBOX_AUTOCLOSE" % t["script"])
    A("\tend\n")
# ---- courtyard
for lab, txt, kind in (("Youngster", "CourtyardYoungster", "NPC"), ("BattleGirl", "CourtyardBattleGirl", "NPC"), ("Sailor", "CourtyardSailor", "NPC")):
    A("Thill_EventScript_%s::\n\tmsgbox Thill_Text_%s, MSGBOX_NPC\n\tend\n" % (lab, txt))
for lab, txt in (("HillSign", "HillSign"), ("TentArena", "TentArena"), ("TentPalace", "TentPalace"), ("TentFactory", "TentFactory")):
    A("Thill_EventScript_%s::\n\tmsgbox Thill_Text_%s, MSGBOX_SIGN\n\tend\n" % (lab, txt))
# ---- entrance
A("""Thill_Entrance_OnLoad::
	call_if_eq VAR_THILL_FROM_ELEVATOR, 1, Thill_Entrance_OpenCounterDoor
	end

Thill_Entrance_OpenCounterDoor::
	setmetatile 17, 10, 0x387, FALSE
	return

Thill_Entrance_OnFrame::
	map_script_2 VAR_THILL_FROM_ELEVATOR, 1, Thill_Entrance_ExitElevator
	map_script_2 VAR_TEMP_0, 0, Thill_Entrance_CheckRun
	.2byte 0

Thill_Entrance_ExitElevator::
	lockall
	applymovement OBJ_EVENT_ID_PLAYER, Thill_Movement_WalkDown2
	waitmovement 0
	setmetatile 17, 10, 0x3B4, TRUE
	special DrawWholeMapView
	playse SE_CLICK
	waitse
	setvar VAR_THILL_FROM_ELEVATOR, 0
	releaseall
	end

@ First frame after every entry to the reception hall: a run still marked active here has ended without the roof.
Thill_Entrance_CheckRun::
	setvar VAR_TEMP_0, 1
	goto_if_eq VAR_THILL_STATE, 0, Thill_EndScript
	lockall
	special ThillAbortRun
	special HealPlayerParty
	msgbox Thill_Text_ChallengeEnded, MSGBOX_DEFAULT
	releaseall
	end

Thill_EndScript::
	releaseall
	end

Thill_Entrance_EntryTrigger::
	lockall
	applymovement OBJ_EVENT_ID_PLAYER, Thill_Movement_FaceRight
	waitmovement 0
	msgbox Thill_Text_Welcome, MSGBOX_DEFAULT
	msgbox Thill_Text_LikeToChallenge, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Thill_Entrance_CancelEntry
	special HealPlayerParty
	special ThillStartRun
	msgbox Thill_Text_Go, MSGBOX_DEFAULT
	releaseall
	end

Thill_Entrance_CancelEntry::
	msgbox Thill_Text_VisitAgain, MSGBOX_DEFAULT
	closemessage
	applymovement OBJ_EVENT_ID_PLAYER, Thill_Movement_WalkDown1
	waitmovement 0
	releaseall
	end

Thill_Entrance_Attendant::
	lock
	faceplayer
	goto_if_eq VAR_THILL_STATE, 1, Thill_Entrance_AttendantRun
	msgbox Thill_Text_ThankYouForPlaying, MSGBOX_DEFAULT
	release
	end

Thill_Entrance_AttendantRun::
	msgbox Thill_Text_HopeYouGiveItYourBest, MSGBOX_DEFAULT
	release
	end

Thill_Entrance_Nurse::
	lock
	faceplayer
	msgbox Thill_Text_NurseWelcome, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Thill_Entrance_NurseNo
	fadescreen FADE_TO_BLACK
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	msgbox Thill_Text_NurseDone, MSGBOX_DEFAULT
	release
	end

Thill_Entrance_NurseNo::
	msgbox Thill_Text_NurseNo, MSGBOX_DEFAULT
	release
	end

Thill_Entrance_Clerk::
	lock
	faceplayer
	message Thill_Text_ClerkWelcome
	waitmessage
	pokemart Thill_Entrance_Mart
	msgbox Thill_Text_ClerkBye, MSGBOX_DEFAULT
	release
	end

	.align 2
Thill_Entrance_Mart:
	.2byte ITEM_X_SPEED
	.2byte ITEM_X_SPECIAL
	.2byte ITEM_X_ATTACK
	.2byte ITEM_X_DEFEND
	.2byte ITEM_DIRE_HIT
	.2byte ITEM_GUARD_SPEC
	.2byte ITEM_X_ACCURACY
	.2byte ITEM_NONE
	release
	end

Thill_Entrance_Girl::
	msgbox Thill_Text_Girl, MSGBOX_NPC
	end

Thill_Entrance_Man::
	msgbox Thill_Text_Man, MSGBOX_NPC
	end

Thill_Entrance_Man2::
	msgbox Thill_Text_Man2, MSGBOX_NPC
	end

Thill_Entrance_Records::
	lockall
	special ThillBufferBest
	goto_if_eq VAR_RESULT, 0, Thill_Entrance_RecordsNone
	msgbox Thill_Text_BoardBest, MSGBOX_DEFAULT
	releaseall
	end

Thill_Entrance_RecordsNone::
	msgbox Thill_Text_BoardNone, MSGBOX_DEFAULT
	releaseall
	end

Thill_Movement_FaceRight:
	face_right
	step_end

Thill_Movement_WalkDown1:
	walk_down
	step_end

Thill_Movement_WalkDown2:
	walk_down
	walk_down
	step_end
""")
# ---- stair gates: the tile below each up-stair; both floor trainers must be beaten (the floors 3-4 mazes have routes around the sight lines)
for n in range(4):
    a, b = [t for t in T if t["f"] == n]
    A("""Thill_Gate_%s::
	goto_if_defeated %s, Thill_Gate_%s_Second
	goto Thill_Gate_Block

Thill_Gate_%s_Second::
	goto_if_defeated %s, Thill_EndScript
	goto Thill_Gate_Block
""" % (FLOORS[n], a["const"], FLOORS[n], FLOORS[n], b["const"]))
A("""Thill_Gate_Block::
	lockall
	msgbox Thill_Text_GateBlocked, MSGBOX_DEFAULT
	closemessage
	applymovement OBJ_EVENT_ID_PLAYER, Thill_Movement_WalkDown1
	waitmovement 0
	releaseall
	end
""")
# ---- roof owner
A("""@ Owner: first talk of a run stops the clock and records the time; the gift (rare candies, PP Max, Sun Stone) is handed over ONCE,
@ part by part with a flag each so a full bag never double-pays; the owner repeats the time-board lines after every run.
Thill_Roof_Owner::
	lock
	faceplayer
	goto_if_eq VAR_THILL_STATE, 1, Thill_Roof_Finish
	goto_if_unset FLAG_THILL_PRIZE_DONE, Thill_Roof_Gift
	msgbox Thill_Text_OwnerIdle, MSGBOX_DEFAULT
	release
	end

Thill_Roof_Finish::
	special ThillFinishRun
	copyvar VAR_0x8004, VAR_RESULT
	msgbox Thill_Text_OwnerArrived, MSGBOX_DEFAULT
	msgbox Thill_Text_OwnerTime, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8004, 0, Thill_Roof_NewRecord
	msgbox Thill_Text_OwnerNoRecord, MSGBOX_DEFAULT
	goto Thill_Roof_AfterTime

Thill_Roof_NewRecord::
	msgbox Thill_Text_OwnerNewRecord, MSGBOX_DEFAULT
Thill_Roof_AfterTime::
	goto_if_unset FLAG_THILL_PRIZE_DONE, Thill_Roof_Gift
	msgbox Thill_Text_OwnerBye, MSGBOX_DEFAULT
	release
	end

Thill_Roof_Gift::
	msgbox Thill_Text_OwnerGift, MSGBOX_DEFAULT
	goto_if_set FLAG_THILL_PRIZE_RARE_CANDY, Thill_Roof_GiftPPMax
	giveitem ITEM_RARE_CANDY, 3
	goto_if_eq VAR_RESULT, FALSE, Thill_Roof_BagFull
	setflag FLAG_THILL_PRIZE_RARE_CANDY
Thill_Roof_GiftPPMax::
	goto_if_set FLAG_THILL_PRIZE_PP_MAX, Thill_Roof_GiftSunStone
	giveitem ITEM_PP_MAX, 2
	goto_if_eq VAR_RESULT, FALSE, Thill_Roof_BagFull
	setflag FLAG_THILL_PRIZE_PP_MAX
Thill_Roof_GiftSunStone::
	goto_if_set FLAG_THILL_PRIZE_SUN_STONE, Thill_Roof_GiftDone
	giveitem ITEM_SUN_STONE, 1
	goto_if_eq VAR_RESULT, FALSE, Thill_Roof_BagFull
	setflag FLAG_THILL_PRIZE_SUN_STONE
Thill_Roof_GiftDone::
	setflag FLAG_THILL_PRIZE_DONE
	msgbox Thill_Text_OwnerGiftDone, MSGBOX_DEFAULT
	msgbox Thill_Text_OwnerBye, MSGBOX_DEFAULT
	release
	end

Thill_Roof_BagFull::
	msgbox Thill_Text_OwnerBagFull, MSGBOX_DEFAULT
	release
	end
""")
# ---- elevator
A("""Thill_Elevator_OnFrame::
	map_script_2 VAR_TEMP_4, 0, Thill_Elevator_Enter
	.2byte 0

Thill_Elevator_Enter::
	lockall
	setvar VAR_TEMP_4, 1
	applymovement LOCALID_THILL_ELEVATOR_ATTENDANT, Thill_Movement_FaceRight
	waitmovement 0
	goto_if_eq VAR_THILL_STATE, 1, Thill_Elevator_AskEndsRun
	msgbox Thill_Text_ReturnToReception, MSGBOX_YESNO
	goto Thill_Elevator_Answer

Thill_Elevator_AskEndsRun::
	msgbox Thill_Text_ReturnEndsRun, MSGBOX_YESNO
Thill_Elevator_Answer::
	goto_if_eq VAR_RESULT, NO, Thill_Elevator_ExitToRoof
	setvar VAR_THILL_FROM_ELEVATOR, 1
	closemessage
	warp MAP_TRAINER_HILL_ENTRANCE, 17, 8
	waitstate
	end

Thill_Elevator_ExitToRoof::
	closemessage
	warp MAP_TRAINER_HILL_ROOF, 15, 5
	waitstate
	end

Thill_Elevator_Attendant::
	end
""")
# ---- text
for t in T:
    S.append(string_block("%s_Text_Seen" % t["script"], t["seen"]))
    S.append(string_block("%s_Text_Beaten" % t["script"], t["beaten"]))
    S.append(string_block("%s_Text_After" % t["script"], t["after"]))
for lab, txt in TEXTS.items():
    S.append(string_block(lab, txt))
Path("data/scripts/thill.inc").write_text("\n".join(S) + "\n")

# ------------------------------------------------------------------------------------------------ map events
def load(n):
    return json.loads(Path("data/maps/%s/map.json" % n).read_text())


def save(n, d):
    Path("data/maps/%s/map.json" % n).write_text(json.dumps(d, indent=2) + "\n")


def obj(gfx, x, y, script, mv="MOVEMENT_TYPE_FACE_DOWN", rx=0, ry=0, tt="TRAINER_TYPE_NONE", sight="0", local_id=None):
    o = {}
    if local_id:
        o["local_id"] = local_id
    o.update({"graphics_id": gfx, "x": x, "y": y, "elevation": 3 if tt != "TRAINER_TYPE_NONE" else 0, "movement_type": mv,
              "movement_range_x": rx, "movement_range_y": ry, "trainer_type": tt, "trainer_sight_or_berry_tree_id": sight,
              "script": script, "flag": "0"})
    return o


def sign(x, y, script, facing="BG_EVENT_PLAYER_FACING_ANY"):
    return {"type": "sign", "x": x, "y": y, "elevation": 0, "player_facing_dir": facing, "script": script}


hns = {n: json.loads((HNS / ("data/maps/%s/map.json" % n)).read_text()) for n in
       ("TrainerHill_Courtyard", "TrainerHill_Entrance", "TrainerHill_Roof", "TrainerHill_Elevator")}


def hpos(m, script):
    o = next(o for o in hns[m]["object_events"] if o["script"].endswith(script))
    return o["x"], o["y"], o["movement_type"]


def mv(s):
    return s if s in ("MOVEMENT_TYPE_FACE_UP", "MOVEMENT_TYPE_FACE_DOWN", "MOVEMENT_TYPE_FACE_LEFT", "MOVEMENT_TYPE_FACE_RIGHT",
                      "MOVEMENT_TYPE_WANDER_AROUND", "MOVEMENT_TYPE_LOOK_AROUND") else "MOVEMENT_TYPE_FACE_DOWN"


# courtyard
d = load("TrainerHill_Courtyard")
objs = []
for gfx, scr, key in (("OBJ_EVENT_GFX_YOUNGSTER", "Thill_EventScript_Youngster", "Courtyard_EventScript_Youngster"),
                      ("OBJ_EVENT_GFX_CRUSH_GIRL", "Thill_EventScript_BattleGirl", "Courtyard_EventScript_Beauty"),
                      ("OBJ_EVENT_GFX_SAILOR", "Thill_EventScript_Sailor", "Courtyard_EventScript_Sailor")):
    x, y, m_ = hpos("TrainerHill_Courtyard", key)
    objs.append(obj(gfx, x, y, scr, mv(m_)))
d["object_events"] = objs
d["bg_events"] = [sign(15, 29, "Thill_EventScript_HillSign"), sign(25, 20, "Thill_EventScript_TentArena"),
                  sign(22, 29, "Thill_EventScript_TentPalace"), sign(32, 29, "Thill_EventScript_TentFactory")]
save("TrainerHill_Courtyard", d)

# entrance
d = load("TrainerHill_Entrance")
objs = []
for gfx, scr, key in (("OBJ_EVENT_GFX_WORKER_F", "Thill_Entrance_Attendant", "Attendant"), ("OBJ_EVENT_GFX_NURSE", "Thill_Entrance_Nurse", "Nurse"),
                      ("OBJ_EVENT_GFX_CLERK", "Thill_Entrance_Clerk", "Clerk"), ("OBJ_EVENT_GFX_LASS", "Thill_Entrance_Girl", "Girl"),
                      ("OBJ_EVENT_GFX_WORKER_M", "Thill_Entrance_Man", "Man"), ("OBJ_EVENT_GFX_BLACK_BELT", "Thill_Entrance_Man2", "Man2")):
    x, y, m_ = hpos("TrainerHill_Entrance", "EventScript_" + key)
    objs.append(obj(gfx, x, y, scr, mv(m_)))
d["object_events"] = objs
d["bg_events"] = [sign(8, 10, "Thill_Entrance_Records", "BG_EVENT_PLAYER_FACING_NORTH")]
d["coord_events"] = [{"type": "trigger", "x": 9, "y": 6, "elevation": 3, "var": "VAR_THILL_STATE", "var_value": "0", "script": "Thill_Entrance_EntryTrigger"}]
save("TrainerHill_Entrance", d)
Path("data/maps/TrainerHill_Entrance/scripts.inc").write_text(
    "TrainerHill_Entrance_MapScripts::\n\tmap_script MAP_SCRIPT_ON_LOAD, Thill_Entrance_OnLoad\n\tmap_script MAP_SCRIPT_ON_FRAME_TABLE, Thill_Entrance_OnFrame\n\t.byte 0\n")

# floors
for n in range(4):
    nm = "TrainerHill_" + FLOORS[n]
    d = load(nm)
    objs = []
    for t in T:
        if t["f"] != n:
            continue
        x, y, face, rng = COORDS[n][t["s"]]
        objs.append(obj(CLS[t["cls"]][3], x, y, t["script"], "MOVEMENT_TYPE_FACE_" + face, tt="TRAINER_TYPE_NORMAL", sight=str(rng)))
    d["object_events"] = objs
    d["coord_events"] = [{"type": "trigger", "x": 12, "y": 2, "elevation": 3, "var": "VAR_TEMP_F", "var_value": "0", "script": "Thill_Gate_" + FLOORS[n]}]
    save(nm, d)
    Path("data/maps/%s/scripts.inc" % nm).write_text("%s_MapScripts::\n\t.byte 0\n" % nm)

# roof
d = load("TrainerHill_Roof")
x, y, m_ = hpos("TrainerHill_Roof", "EventScript_Owner")
d["object_events"] = [obj("OBJ_EVENT_GFX_GENTLEMAN", x, y, "Thill_Roof_Owner", mv(m_))]
save("TrainerHill_Roof", d)
Path("data/maps/TrainerHill_Roof/scripts.inc").write_text("TrainerHill_Roof_MapScripts::\n\t.byte 0\n")

# elevator
d = load("TrainerHill_Elevator")
x, y, m_ = hpos("TrainerHill_Elevator", "EventScript_Attendant")
d["object_events"] = [obj("OBJ_EVENT_GFX_WORKER_F", x, y, "Thill_Elevator_Attendant", "MOVEMENT_TYPE_FACE_DOWN", local_id="LOCALID_THILL_ELEVATOR_ATTENDANT")]
save("TrainerHill_Elevator", d)
Path("data/maps/TrainerHill_Elevator/scripts.inc").write_text(
    "TrainerHill_Elevator_MapScripts::\n\tmap_script MAP_SCRIPT_ON_FRAME_TABLE, Thill_Elevator_OnFrame\n\t.byte 0\n")
Path("data/maps/TrainerHill_Courtyard/scripts.inc").write_text("TrainerHill_Courtyard_MapScripts::\n\t.byte 0\n")

# courtyard: the three Battle Tent doors lost their warps (Hoenn lobbies are not in this build) -> make the door blocks solid
lay = WT / "data/layouts/TrainerHill_Courtyard/map.bin"
b = bytearray(lay.read_bytes())
for (tx, ty) in ((27, 19), (20, 28), (34, 28)):
    i = (ty * 46 + tx) * 2
    v = struct.unpack_from("<H", b, i)[0]
    struct.pack_into("<H", b, i, v | (1 << 10))
lay.write_bytes(bytes(b))
print("thill_gen: %d trainers %d..%d" % (len(T), FIRST, LAST))
