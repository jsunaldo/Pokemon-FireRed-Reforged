"""sanctum_entei.py - "make it feel important" pass on Entei's summit (MtMortar_EnteiChamber), owner review 2026-11-30.
Keeps the approved structure (cave mouth + hot spring apron, west stairs to the middle terrace with the Rock Smash pocket,
centre stairs to the summit) and fills it, every seam solved by the exact vanilla-window solver (tilesolve.py):
  summit   3-deep shrine alcove with Entei at the back; crater ring of boulders + two 2-tall pillars framing the
           stair-to-alcove axis; Rare Candy ball and a hidden Star Piece on the rim
  terrace  second hot spring under the summit cliff (NE), west wall recess with the Fire Stone, boulder outcrops,
           Black Belt guard by the summit stairs
  apron    jump ledge (free west end, wall-anchored east end) with a hidden Max Elixir below it, Hiker guard
Hot springs only tile against a cliff base whose right end steps (33F) - free-standing pools and the Mt Ember
Summit ridge pieces have no vanilla tiling here (searched), so they are not used.
Starts from the finished layout at BASE, so it is idempotent.   python3 sanctum_entei.py [seed]
Mask legend: = keep base tile | # rock | b rock preferring 359 | ^ ridge rock | . sand | _ shadow sand (2C1)
             ~ spring core | o boulder 357 | < > - ledge 363 / 365 / 364"""
import sys, json, struct, subprocess
sys.path.insert(0, ".")
import lib, summit, tilesolve as T

NAME = summit.NAME
BASE = "09bb92703"
ROOT = lib.ROOT
W, H = summit.W_, summit.H_

MASK = """
#############################
#############################
#############################
############.....############
############.....############
############.....############
#######...............#######
#######..o.........o..#######
#######.o...o...o...o.#######
#######.o...o...o...o.#######
#######..o.........o..#######
#############====############
#############====############
##############===############
######........===.~~~~..#####
###...........==........#####
###.....o...............=====
###.....oo........oo....=====
######.............o.ooo=====
######.....oo...........=====
######..................=====
######=======================
=============================
====================~~~~.====
====================.....====
====........o.............===
====..o.......o..........o===
====..oo......<---------->===
====......oo.............o===
=============================
=============================
=============================
"""
ROWS = [r for r in MASK.strip("\n").split("\n")]
assert len(ROWS) == H and all(len(r) == W for r in ROWS), [len(r) for r in ROWS]

SAND = [0x385, 0x384, 0x386, 0x390, 0x391, 0x392, 0x393, 0x2C1, 0x366, 0x367, 0x36F]
TEAL = [0x008, 0x009, 0x010, 0x011]
EDGES = [0x37C, 0x37D, 0x37E, 0x37F, 0x38C, 0x38D, 0x38E, 0x390, 0x391, 0x392, 0x393, 0x384, 0x386, 0x387, 0x395, 0x396]
RIDGE = [0x33C, 0x34C, 0x33D, 0x34D, 0x34B]
ROCK = sorted(set(summit.ROCK) | set(RIDGE) | {0x354})
FLOOR = sorted(set(SAND) | set(EDGES) | set(TEAL))
HARD = int(__import__("os").environ.get("HARD", "1"))
FIXED = {"o": 0x357, "<": 0x363, "-": 0x364, ">": 0x365}


def base_blocks():
    b = subprocess.check_output(["git", "show", f"{BASE}:data/layouts/{NAME}/map.bin"], cwd=ROOT)
    return list(struct.unpack(f"<{W * H}H", b))


def design(seed=0, maxn=20000):
    P = T.Pair(summit.PAIR)
    base = base_blocks()
    cur = {(x, y): base[y * W + x] for y in range(H) for x in range(W)}
    dom, fixed = {}, {}
    for y in range(H):
        for x in range(W):
            ch = ROWS[y][x]
            c = (x, y)
            if ch == "=" or ch == "S":
                dom[c] = [cur[c] & 0x3FF]
                fixed[c] = cur[c]
            elif ch in FIXED:
                m = FIXED[ch]
                dom[c] = [m]
                fixed[c] = lib.raw(m, *P.block(m)[1:])
            elif ch in "#b":
                dom[c] = ROCK
            elif ch == "^":
                dom[c] = RIDGE + [0x351, 0x353, 0x355] if HARD else ROCK
            elif ch == "~" and HARD:
                dom[c] = TEAL
            elif ch == "_" and HARD:
                dom[c] = [0x2C1]
            else:
                dom[c] = FLOOR

    def pref(c, v):
        ch = ROWS[c[1]][c[0]]
        b = cur[c] & 0x3FF
        if ch == "#":
            return 5 if v == b and v in ROCK else 4 if v == 0x351 else 2 if v not in RIDGE else 0
        if ch == "b":
            return 6 if v == 0x359 else 2 if v in (0x35C, 0x351) else 1
        if ch == "^":
            return 5 if v in RIDGE else 1
        if ch == "~":
            return 5 if v in TEAL else 0
        if ch == "_":
            return 5 if v == 0x2C1 else 3 if v == 0x385 else 0
        if ch == ".":
            near = any(ROWS[c[1] + dy][c[0] + dx] == "~" for dx in (-1, 0, 1) for dy in (-1, 0, 1)
                       if 0 <= c[1] + dy < H and 0 <= c[0] + dx < W)
            if near:
                return 5 if v in EDGES else 3 if v == 0x385 else 0
            return 5 if v == 0x385 else 1 if v in EDGES else 0
        return 1
    ids = T.solve(P, W, H, dom, border=summit.BORDER, pref=pref, seed=seed, max_nodes=maxn, log=print)
    out = []
    for y in range(H):
        for x in range(W):
            c = (x, y)
            if c in fixed:
                out.append(fixed[c])
            else:
                m = ids[c]
                ch = ROWS[y][x]
                if ch in "#^b":
                    _, col, el = P.block(m)
                else:
                    _, col, el = P.block(m, want_elev=3, want_col=0)
                out.append(lib.raw(m, col, el))
    return out


# --- events -------------------------------------------------------------------------------------------------
ENTEI = (14, 3)          # back of the 3-deep shrine alcove
SMASH = [(21, 19), (21, 20)]
ITEMS = [((23, 20), "MtMortar_EnteiChamber_EventScript_ItemCharcoal", "FLAG_JITEM_MTMORTAR_ENTEICHAMBER_01"),   # Rock Smash pocket
         ((3, 16), "MtMortar_EnteiChamber_EventScript_ItemFireStone", "FLAG_JITEM_MTMORTAR_ENTEICHAMBER_02"),  # west wall recess
         ((21, 6), "JohtoItem_Find_RareCandy", "FLAG_JITEM_MTMORTAR_ENTEICHAMBER_03")]                         # summit, beside the rim
TRAINERS = [((16, 15), "OBJ_EVENT_GFX_BLACK_BELT", "MOVEMENT_TYPE_FACE_LEFT", 3, "MtMortar_EnteiChamber_EventScript_BlackBeltTakeshi"),
            ((10, 25), "OBJ_EVENT_GFX_HIKER", "MOVEMENT_TYPE_FACE_UP", 2, "MtMortar_EnteiChamber_EventScript_HikerDale")]
HIDDEN = [((7, 6), "ITEM_STAR_PIECE", "FLAG_JHID_MTMORTAR_ENTEICHAMBER_01"),      # summit rim corner
          ((23, 28), "ITEM_MAX_ELIXIR", "FLAG_JHID_MTMORTAR_ENTEICHAMBER_02")]    # under the apron ledge


def obj(gfx, x, y, script, flag="0", move="MOVEMENT_TYPE_FACE_DOWN", rx=1, ry=1, ttype="TRAINER_TYPE_NONE", sight="0"):
    return {"graphics_id": gfx, "x": x, "y": y, "elevation": 3, "movement_type": move, "movement_range_x": rx,
            "movement_range_y": ry, "trainer_type": ttype, "trainer_sight_or_berry_tree_id": sight, "script": script, "flag": flag}


def write_events():
    p = ROOT / "data/maps" / NAME / "map.json"
    mj = json.loads(p.read_text())
    objs = [o for o in mj["object_events"] if o["graphics_id"] == "OBJ_EVENT_GFX_ENTEI"]
    objs[0]["x"], objs[0]["y"] = ENTEI
    for i, (x, y) in enumerate(SMASH):
        objs.append(obj("OBJ_EVENT_GFX_ROCK_SMASH_ROCK", x, y, "EventScript_RockSmash", f"FLAG_TEMP_{0x12 + i:X}", "MOVEMENT_TYPE_LOOK_AROUND"))
    for (x, y), script, flag in ITEMS:
        objs.append(obj("OBJ_EVENT_GFX_ITEM_BALL", x, y, script, flag))
    for (x, y), gfx, move, sight, script in TRAINERS:
        objs.append(obj(gfx, x, y, script, "0", move, 0, 0, "TRAINER_TYPE_NORMAL", str(sight)))
    mj["object_events"] = objs
    mj["bg_events"] = [{"type": "hidden_item", "x": x, "y": y, "elevation": 3, "item": item, "flag": flag,
                        "quantity": 1, "underfoot": False} for (x, y), item, flag in HIDDEN]
    p.write_text(json.dumps(mj, indent=2) + "\n")


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    b = design(seed)
    lid = lib.register_layout(NAME, W, H, *summit.PAIR, b, summit.BORDER)
    write_events()
    print("ok", lid)
