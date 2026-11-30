"""build_entei_hollow.py - VARIANT of Entei's summit: a walled grassy hollow in the apron's SW corner (teal ground + tall grass, 
sand shore on the open sides, cliff on the west and south) like Kindle Road's grass beside its cliff.
Starts from commit 09bb92703's layout (idempotent).   python3 build_entei_hollow.py [seed]"""
import sys, struct, subprocess
sys.path.insert(0, ".")
import lib, summit, tilesolve as T
from finish_entei import TEAL, EDGES, SAND
NAME = summit.NAME; BASE = "09bb92703"; ROOT = lib.ROOT
W, H = summit.W_, summit.H_
X0, X1, Y0, Y1 = 4, 12, 24, 28            # free region
TEALX = set(TEAL)
# mask: g grass core, t teal, others sand (solver may pick shore tiles in between)
MASK = {"g": [(x, y) for x in range(4, 9) for y in range(26, 29)] , "t": [(x, y) for x in range(4, 11) for y in range(25, 29)]}
WALL = set()

def base_blocks():
    b = subprocess.check_output(["git", "show", f"{BASE}:data/layouts/{NAME}/map.bin"], cwd=ROOT)
    return list(struct.unpack(f"<{W * H}H", b))

def main(seed=0, maxn=60000, grass=None, teal=None):
    grass = set(MASK["g"] if grass is None else grass); teal = set(MASK["t"] if teal is None else teal) | grass
    P = T.Pair(summit.PAIR); old = base_blocks()
    cur = {(x, y): old[y * W + x] for y in range(H) for x in range(W)}
    free = {(x, y) for x in range(X0, X1 + 1) for y in range(Y0, Y1 + 1)}
    wall = WALL
    dom = {}
    for c, v in cur.items():
        if c in wall:
            dom[c] = sorted(set(summit.ROCK) | {0x345, 0x356, 0x347, 0x385}); continue
        if c in free:
            dom[c] = sorted({SAND, 0x00D} | TEALX | EDGES) if c in teal or True else [SAND]
            if c in grass: dom[c] = [0x00D] + sorted(TEALX)
            elif c in teal: dom[c] = sorted(TEALX | {0x00D})
            else: dom[c] = sorted({SAND, 0x00D} | TEALX | EDGES)
        else:
            dom[c] = [v & 0x3FF]
    def pref(c, v):
        if len(dom[c]) == 1: return 1
        if c in grass: return 4 if v == 0x00D else 2
        if c in teal: return 4 if v in TEALX else 1
        if any(abs(c[0]-a)<=1 and abs(c[1]-b)<=1 for a,b in teal): return 4 if v in EDGES else 1 if v == SAND else 0
        return 4 if v == SAND else 0
    ids = T.solve(P, W, H, dom, border=summit.BORDER, pref=pref, seed=seed, max_nodes=maxn, log=print)
    out = []
    for y in range(H):
        for x in range(W):
            c = (x, y)
            out.append(lib.raw(ids[c], 0, 3) if c in free else lib.raw(ids[c], 1, 0) if c in wall and ids[c] != 0x385 else lib.raw(ids[c], 0, 3) if c in wall else cur[c])
    return out

if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    b = main(seed)
    lid = lib.register_layout(NAME, W, H, *summit.PAIR, b, summit.BORDER)
    print("ok", lid)
