"""finish_entei.py - finishing pass on Entei's summit: clustered rocks, hot-spring pool along the apron cliff base, Rock Smash
pocket + Charcoal ball, ledge strip removed. Starts from the committed base layout (commit aaba925da), so it is idempotent.
    python3 finish_entei.py [seed]"""
import sys, json, struct, subprocess, random
sys.path.insert(0, ".")
import lib, summit, tilesolve as T
from lib import kit

NAME = summit.NAME
BASE = "aaba925da"
ROOT = lib.ROOT
SAND = 0x385
TALL = 0x00D
ROCK = 0x357
W, H = summit.W_, summit.H_

# --- design ---------------------------------------------------------------
ROCKS = [(9, 8), (9, 9), (10, 9), (19, 8), (20, 8), (20, 9), (12, 6), (13, 6), (16, 7), (17, 7), (17, 8),                  # crater rim either side of the approach
         (16, 15), (17, 15), (17, 16), (14, 20), (16, 20), (15, 19), (11, 20), (22, 18), (23, 18), (21, 18),             # terrace NE cluster; pocket roof
         (6, 27), (7, 27), (6, 26), (23, 27), (24, 27), (23, 26)]                # apron corner clusters
SMASH = [(21, 19), (21, 20)]
ITEM = (23, 20)
ENTEI = summit.ENTEI
REM = [(20, 17), (21, 17), (22, 17), (23, 17)]       # thin ledge strip -> plain sand
KEEP_ROCK_TILES = set(ROCKS)


def base_blocks():
    b = subprocess.check_output(["git", "show", f"{BASE}:data/layouts/{NAME}/map.bin"], cwd=ROOT)
    return list(struct.unpack(f"<{W * H}H", b))


BANDS = [   # hot-spring pools hugging a cliff base: (y, x0, x1); the solver draws the 386/384 ends and the 391/37D/390 bottom rim
    (23, 12, 24),     # apron: a long hot spring along the cliff base, joined to the vanilla cave-mouth pool
]
TEAL = {0x008, 0x009, 0x010, 0x011}
EDGES = {0x37C, 0x37D, 0x37E, 0x37F, 0x38C, 0x38D, 0x38E, 0x390, 0x391, 0x392, 0x393, 0x384, 0x386, 0x387, 0x395, 0x396}
FLOORS = [(8, 21, 5, 10), (6, 23, 14, 20), (4, 25, 23, 28)]       # sand tiers (x0, x1, y0, y1)


def main(seed=0, maxn=4000, bands=BANDS):
    P = T.Pair(summit.PAIR)
    blocks = base_blocks()
    cur = {(x, y): blocks[y * W + x] for y in range(H) for x in range(W)}
    stamp = {c: lib.raw(ROCK, 1, 0) for c in ROCKS}
    for c in REM:
        stamp[c] = lib.raw(SAND, 0, 3)
    for c, v in cur.items():
        if (v & 0x3FF) == ROCK and c not in stamp:
            stamp[c] = lib.raw(SAND, 0, 3)
    core = {(x, y) for (y, x0, x1) in bands for x in range(x0, x1 + 1)}
    free = set()
    for (x0, x1, y0, y1) in FLOORS:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                c = (x, y)
                if c in cur and not (cur[c] >> 10 & 3) and c not in stamp:
                    free.add(c)
    dom = {}
    for c in cur:
        if c in stamp:
            dom[c] = [stamp[c] & 0x3FF]
        elif c in free:
            dom[c] = sorted({SAND} | TEAL | EDGES)
        else:
            dom[c] = [cur[c] & 0x3FF]

    def pref(c, v):
        if len(dom[c]) == 1:
            return 1
        if c in core:
            return 4 if v in TEAL else 0
        if any(abs(c[0] - a) <= 1 and abs(c[1] - b) <= 1 for a, b in core):
            return 4 if v in EDGES else 1 if v == SAND else 0
        return 3 if v == SAND else 1 if v in EDGES else 0
    ids = T.solve(P, W, H, dom, border=summit.BORDER, pref=pref, seed=seed, max_nodes=maxn, log=print)
    out_b = []
    for y in range(H):
        for x in range(W):
            c = (x, y)
            if c in stamp:
                out_b.append(stamp[c])
            elif c in free:
                _, col, el = P.block(ids[c], 3, 0)
                out_b.append(lib.raw(ids[c], col, el))
            else:
                out_b.append(cur[c])
    return out_b


def write_events():
    p = ROOT / "data/maps" / NAME / "map.json"
    mj = json.loads(p.read_text())
    objs = [o for o in mj["object_events"] if o["graphics_id"] == "OBJ_EVENT_GFX_ENTEI"]
    for i, (x, y) in enumerate(SMASH):
        objs.append({"graphics_id": "OBJ_EVENT_GFX_ROCK_SMASH_ROCK", "x": x, "y": y, "elevation": 3,
                     "movement_type": "MOVEMENT_TYPE_LOOK_AROUND", "movement_range_x": 1, "movement_range_y": 1,
                     "trainer_type": "TRAINER_TYPE_NONE", "trainer_sight_or_berry_tree_id": "0",
                     "script": "EventScript_RockSmash", "flag": f"FLAG_TEMP_{0x12 + i:X}"})
    objs.append({"graphics_id": "OBJ_EVENT_GFX_ITEM_BALL", "x": ITEM[0], "y": ITEM[1], "elevation": 3,
                 "movement_type": "MOVEMENT_TYPE_FACE_DOWN", "movement_range_x": 1, "movement_range_y": 1,
                 "trainer_type": "TRAINER_TYPE_NONE", "trainer_sight_or_berry_tree_id": "0",
                 "script": f"{NAME}_EventScript_ItemCharcoal", "flag": "FLAG_0x0F9"})
    mj["object_events"] = objs
    p.write_text(json.dumps(mj, indent=2) + "\n")


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    b = main(seed)
    lid = lib.register_layout(NAME, W, H, *summit.PAIR, b, summit.BORDER)
    write_events()
    print("ok", lid)
