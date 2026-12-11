"""Storm Cave (1F + 2F): the climb between the new Lake of Rage cave mouth and Raikou's plateau.
Original layouts on gTileset_HnsJohtoNorthEast + gTileset_HnsCaveGray (the Mt Mortar pair); every 2x2 window comes
from a vanilla layout (tilesolve), collision/elevation from vanilla usage. Run from tools_hns/beasts."""
import sys; sys.path.insert(0, ".")
import json
import lib, tilesolve as T
from lib import kit
R = lib.raw
PAIR = ("gTileset_HnsJohtoNorthEast", "gTileset_HnsCaveGray")
P = T.Pair(PAIR)
BORDER = (0x291,) * 4
SOFT = 2


def dominant(mid):
    o = P.attr.get(mid)
    return max(o.items(), key=lambda kv: kv[1])[0] if o else None


INPAIR = {m for m in P.C.id_count if P.C.id_count[m] > 0}
WALL_ALL = sorted(m for m in P.attr if m in INPAIR and dominant(m) and dominant(m)[0] == 1 and kit.behavior(PAIR, m) in (0, 8) and m not in (0x2a7,))
FLOOR_ALL = sorted(m for m in P.attr if m in INPAIR and dominant(m) == (0, 3) and kit.behavior(PAIR, m) == 8)

WALL = [0x291, 0x292, 0x290, 0x298, 0x299, 0x29A, 0x29B, 0x29C, 0x2C4, 0x2C6, 0x2C7, 0x2C3, 0x2A1, 0x289, 0x28A, 0x288, 0x2A3, 0x2A4, 0x314, 0x2F1, 0x28B, 0x28C, 0x28D, 0x2C8, 0x2C9, 0x2CA, 0x2C5]
FLOOR = [0x281, 0x2D9, 0x2D8, 0x2DA, 0x2E1, 0x2E0, 0x2E2, 0x2DB, 0x2DC, 0x282, 0x283]
RUBBLE = {0x2A1, 0x289, 0x28A, 0x288, 0x314, 0x2F1}
# ---- designs: rect lists (x0,y0,x1,y1) of floor, pillars (wall inside floor) -------------------------------
F1 = dict(W=26, H=28,
          floor=[(3, 20, 10, 24), (4, 13, 7, 20), (4, 10, 15, 13), (12, 4, 15, 10), (10, 2, 21, 7)],
          pillars=[(7, 21, 8, 22)],
          fixed={(6, 24): (0x287, 0, 3), (20, 3): (0x285, 0, 3)})
F2 = dict(W=24, H=24,
          floor=[(3, 17, 9, 21), (7, 11, 10, 17), (7, 8, 19, 11), (13, 4, 19, 8)],
          pillars=[(5, 18, 6, 19)],
          fixed={(8, 20): (0x285, 0, 3), (16, 6): (0x285, 0, 3)})


def mask(d):
    W, H = d["W"], d["H"]
    g = [["#"] * W for _ in range(H)]
    for x0, y0, x1, y1 in d["floor"]:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                g[y][x] = "."
    for x0, y0, x1, y1 in d["pillars"]:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                g[y][x] = "#"
    for (x, y) in d["fixed"]:
        if d["fixed"][(x, y)][0] == 0x294:
            g[y][x] = "#"
        else:
            g[y][x] = "."
    return g


def solve(d, seed=0, log=print):
    g = mask(d); W, H = d["W"], d["H"]
    FLOORX = d.get("floor_ids", FLOOR)
    dom = {}

    def near_other(x, y, r):
        for dx in range(-r, r + 1):
            for dy in range(-r, r + 1):
                xx, yy = x + dx, y + dy
                if 0 <= xx < W and 0 <= yy < H and g[yy][xx] != g[y][x]:
                    return True
        return False
    for y in range(H):
        for x in range(W):
            c = g[y][x]
            if (x, y) in d["fixed"]:
                base = {d["fixed"][(x, y)][0]}
            elif (x in (0, W - 1) or y in (0, H - 1)) and not (d.get("topfree") and y == 0):
                base = {0x291}
            elif near_other(x, y, 1):
                base = set(FLOORX + WALL)
            elif c == ".":
                base = set(f for f in FLOORX if f not in (0x282, 0x283))
            elif near_other(x, y, 3):
                base = set(WALL)
            else:
                base = {0x291}
            dom[(x, y)] = sorted(base)
    own = {(x, y): set(FLOORX if g[y][x] == "." else WALL) for y in range(H) for x in range(W)}
    # prefer plain floor 0x281 and common ids
    pref = lambda c, v: (3 if v in own[c] else 0) + (2 if v == 0x291 and own[c] == set(WALL) else 0) + min(P.use[v], 200) / 200.0
    ids = T.solve(P, W, H, dom, border=BORDER, pref=pref, seed=seed, max_nodes=30000, log=log)
    blocks = []
    for y in range(H):
        for x in range(W):
            mid = ids[(x, y)]
            if (x, y) in d["fixed"]:
                blocks.append(R(*d["fixed"][(x, y)]))
            else:
                _, col, el = P.block(mid, 3 if g[y][x] == "." else 0, 0 if g[y][x] == "." else 1)
                blocks.append(R(mid, col, el))
    return g, blocks


def _alarm(*a):
    raise TimeoutError()


def junk(g, blocks, W):
    """floor-class cells holding blocking rock ids (rubble piles in the walkway)"""
    return sum(1 for i, r in enumerate(blocks) if g[i // W][i % W] == "." and (r & 0x3FF) in (0x282, 0x283, 0x2A1, 0x2F1, 0x314, 0x289, 0x28A, 0x288))


def solve_any(d, seeds=range(30), secs=8):
    import signal
    signal.signal(signal.SIGALRM, _alarm)
    best = None
    for sd in seeds:
        signal.alarm(secs)
        try:
            g, blocks = solve(d, seed=sd, log=lambda *a: None)
            signal.alarm(0)
        except (TimeoutError, T.Fail):
            signal.alarm(0)
            continue
        j = junk(g, blocks, d["W"])
        if best is None or j < best[0]:
            best = (j, sd, (g, blocks))
        if j == 0:
            break
    if best is None:
        raise SystemExit("no solution")
    print("  junk floor cells:", best[0])
    return best[1], best[2]


if __name__ == "__main__":
    for name, d in (("Route43_StormCave_1F", F1), ("Route43_StormCave_2F", F2)):
        sd, (g, blocks) = solve_any(d)
        lib.register_layout(name, d["W"], d["H"], *PAIR, blocks, BORDER)
        lj = lib.ROOT / "data/layouts/layouts.json"
        txt = lj.read_text().replace("STORM_CAVE_1_F", "STORM_CAVE_1F").replace("STORM_CAVE_2_F", "STORM_CAVE_2F")
        dd = json.loads(txt)
        seen = {}
        for l in dd["layouts"]:
            if l:
                seen[l["id"]] = l          # later (fresh) entry wins
        dd["layouts"] = [l for l in dd["layouts"] if not l or seen[l["id"]] is l]
        lj.write_text(json.dumps(dd, indent=2) + "\n")
        print(name, "ok seed", sd)
