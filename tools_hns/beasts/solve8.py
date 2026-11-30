import sys, pickle, time; sys.path.insert(0, ".")
import build_suicune2 as B, lib, auto
T = lib.T
rows = B.mask(); H, W = len(rows), len(rows[0])
P = T.Pair(B.PAIR)
A = auto.auto_ids(rows)
A.update({(x, y): 0x071 for y in range(H) for x in range(W) if rows[y][x] == "R"})
A[B.DOOR] = 0x0A9
cl = lambda x, y: rows[y][x] if 0 <= x < W and 0 <= y < H else None
def near(x, y, r, pred):
    return any(pred(cl(x + dx, y + dy)) for dx in range(-r, r + 1) for dy in range(-r, r + 1) if cl(x + dx, y + dy) is not None)
TREE = set(B.TREE) | {0x00E, 0x00F}
NATG = set(B.GRASS) | {0x00D, 0x004, 0x005, 0x22A, 0x22B, 0x00E, 0x00F}
WAT = set(B.WATER)
ROCK = set(B.XDOM)
dom = {}
own = {}
G4 = {0x000, 0x001, 0x008, 0x009}
GX = G4 | {0x004, 0x00D, 0x00E, 0x00F}
T4 = {0x014, 0x015, 0x01C, 0x01D}
TX = T4 | {0x012, 0x013, 0x01A, 0x01B, 0x022, 0x023, 0x024, 0x025}
BUSH = {0x005, 0x22A, 0x22B}
SAND = {0x0D3, 0x0D4, 0x0D5, 0x0D8, 0x0D9, 0x0DA, 0x0DB, 0x0DC, 0x0DD, 0x0E0, 0x0E1, 0x0E2, 0x0E4, 0x0E5}
for y in range(H):
    for x in range(W):
        c = rows[y][x]
        own[(x, y)] = set(B.CLASSES[c]["domain"])
        n3 = {cl(x + dx, y + dy) for dx in range(-3, 4) for dy in range(-3, 4)} - {None}
        n1 = {cl(x + dx, y + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1)} - {None, c}
        if c == "R":
            dom[(x, y)] = {0x071} | (ROCK if n1 else set())
        elif c in "ucx":
            dom[(x, y)] = ROCK | {0x071}
        elif c == "i":
            dom[(x, y)] = set(B.CLASSES["i"]["domain"])
        elif c == "~":
            dom[(x, y)] = {0x12B} if len(n3) == 1 else (WAT | TX | BUSH)
        else:
            if c == "T" and n3 == {"T"}:
                dom[(x, y)] = set(T4)
            elif c in "Gtf" and len(n3) == 1:
                dom[(x, y)] = set(G4) | ({0x00D} if c == "t" else set())
            else:
                dom[(x, y)] = GX | TX | BUSH | SAND | WAT | ROCK
WATERALL = set(B.WATER) | {0x1FB, 0x1AD, 0x1AE, 0x1AF}
NEARW = set()
for t in P.S:
    if any(v in WATERALL for v in t):
        NEARW |= set(t)
NEARW -= {v for v in NEARW if v >= 0x280 and v not in (0x308, 0x309, 0x310, 0x311)}
print("NEARW", len(NEARW), flush=True)
for (x, y) in list(dom):
    if rows[y][x] in "i": continue
    if any(cl(x + dx, y + dy) == "~" for dx in (-1, 0, 1) for dy in (-1, 0, 1)) and (rows[y][x] != "~" or any(cl(x + dx, y + dy) not in ("~", "i") for dx in (-1, 0, 1) for dy in (-1, 0, 1))):
        dom[(x, y)] = set(dom[(x, y)]) | NEARW
dom[B.DOOR] = {0x0A9}
d = {c: sorted(v) for c, v in dom.items()}
free = sum(1 for v in d.values() if len(v) > 1)
print("free cells", free, "avg dom", sum(len(v) for v in d.values() if len(v) > 1) / max(1, free), flush=True)
def pref(c, v):
    if A.get(c) == v: return 3
    if v in own[c]: return 2
    return 0
t = time.time()
for sd in range(int(sys.argv[1]), int(sys.argv[1]) + 6):
    try:
        r = T.solve(P, W, H, d, border=B.BORDER, pref=pref, seed=sd, max_nodes=int(sys.argv[2]), log=lambda *a: print(*a, flush=True), scan=True)
        pickle.dump(r, open("/tmp/basin_sol.pkl", "wb")); print("SOLVED seed", sd, time.time() - t, flush=True); break
    except T.Fail as e:
        print("seed", sd, str(e)[:300], flush=True)
