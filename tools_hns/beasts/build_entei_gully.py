"""build_entei_gully.py - VARIANT of Entei's summit with a walled grassy hollow.

The hollow is Mt Ember Exterior's grass gully (vanilla x37-49, y19-34: a dead-end ravine of teal ground and tall grass,
walled by stepped cliffs, entered from a sand ledge through 393/38E rims). Its WALL cells (every non-floor cell touching
the floor) are copied verbatim; its floor is re-planted (tall grass pattern differs from vanilla); the rock beyond the
walls and the seam where the gully mouth meets the apron's SE corner are filled by the exact vanilla-window solver.
The map is widened on the east to make room. Rows/cols of the committed summit (09bb92703) west of the seam are kept.
    python3 build_entei_gully.py [seed]"""
import sys, struct, subprocess, os
sys.path.insert(0, ".")
import lib, summit, tilesolve as T
from lib import kit

NAME = summit.NAME; BASE = "09bb92703"; ROOT = lib.ROOT
W0, H0 = summit.W_, summit.H_
EXTRA = int(os.environ.get("EXTRA", "13"))
W, H = W0 + EXTRA, H0 + int(os.environ.get("EXTRAH", "0"))
DX, DY = int(os.environ.get("DX", "-11")), int(os.environ.get("DY", "-9"))                # ember (x, y) -> ours (x + DX, y + DY)
EX0, EX1, EY0, EY1 = 37, 50, 19, 34
TEAL = [0x008, 0x009, 0x010, 0x011]
GRASS = 0x00D
FLOOR = set(TEAL) | {GRASS}
RIM = [0x37C, 0x37D, 0x37E, 0x38C, 0x38D, 0x38E, 0x384, 0x386, 0x390, 0x391, 0x392, 0x393]
ROCKD = [0x334, 0x335, 0x336, 0x337, 0x33E, 0x33F, 0x345, 0x347, 0x34E, 0x34F, 0x351, 0x353, 0x355, 0x356, 0x359,
         0x35B, 0x35C, 0x35D, 0x354, 0x35E, 0x35F, 0x360, 0x361, 0x362]
SAND = 0x385
SEAM = tuple(int(v) for v in os.environ.get("SEAM", "21,27,23,26").split(","))          # x0, x1, y0, y1 of the apron/gully seam (solver, mixed domain)
SEAM2 = [tuple(int(v) for v in p.split(",")) for p in filter(None, os.environ.get("SEAM2", "").split(";"))]
EDGEPAD = int(os.environ.get("EDGEPAD", "4")); EDGEPADY = int(os.environ.get("EDGEPADY", "3"))
FREE_ROCK_X = int(os.environ.get("FRX", "26"))                # existing rock east of this column (all rows) is re-solved to meet the new columns


KEEPEX = int(os.environ.get("KEEPEX", "38"))     # ember columns >= this are always copied (walls) / planted (floor)
PROTECT = {(23, 22), (24, 22), (23, 21), (24, 21), (22, 23), (23, 23)} | {
    tuple(int(v) for v in p.split(",")) for p in filter(None, os.environ.get("PROTECT", "").split(";"))}     # cave-mouth stamp (warp tile + teal apron)


def base_blocks():
    b = subprocess.check_output(["git", "show", f"{BASE}:data/layouts/{NAME}/map.bin"], cwd=ROOT)
    return list(struct.unpack(f"<{W0 * H0}H", b))


def ember():
    return kit.current_layout(kit.map_json("MtEmber_Exterior")["layout"])


def plan():
    E = ember()
    old = base_blocks()
    floor, wall = {}, {}
    st = [(38, 32)]; seen = {(38, 32)}      # the gully's connected floor only
    while st:
        ex, ey = st.pop()
        floor[(ex + DX, ey + DY)] = E.mid(ex, ey)
        for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (ex + a, ey + b)
            if n not in seen and EX0 <= n[0] <= EX1 and EY0 <= n[1] <= EY1 and E.mid(*n) in FLOOR:
                seen.add(n); st.append(n)
    for ey in range(EY0 - 1, EY1 + 2):
        for ex in range(EX0 - 1, EX1 + 2):
            c = (ex + DX, ey + DY)
            if c in floor:
                continue
            if any((c[0] + a, c[1] + b) in floor for a in (-1, 0, 1) for b in (-1, 0, 1)):
                wc = os.environ.get("WALLCUT")
                if wc and ex <= int(wc.split(",")[0]) and ey >= int(wc.split(",")[1]):
                    continue
                wall[c] = E.raw(ex, ey)
    fr = os.environ.get("FULLRECT")          # ember x0,x1,y0,y1: copy every cell (sand strip, cliffs) verbatim too
    for rect in filter(None, (fr or "").split(";")):
        a0, a1, b0, b1 = [int(v) for v in rect.split(",")]
        for ey in range(b0, b1 + 1):
            for ex in range(a0, a1 + 1):
                c = (ex + DX, ey + DY)
                if c not in floor and c not in wall and 0 <= c[0] < W and 0 <= c[1] < H:
                    wall[c] = E.raw(ex, ey)
    return old, floor, wall


def main(seed=0, maxn=None):
    old, floor, wall = plan()
    P = T.Pair(summit.PAIR)
    sx0, sx1, sy0, sy1 = SEAM
    dom, cls = {}, {}
    for y in range(H):
        for x in range(W):
            c = (x, y)
            inseam = (sx0 <= x <= sx1 and sy0 <= y <= sy1 or any(a <= x <= b and cc <= y <= d for a, b, cc, d in SEAM2)) \
                and c not in PROTECT and \
                not ((c in floor or c in wall) and x - DX >= KEEPEX)
            if c in floor and not inseam:
                dom[c] = TEAL + [GRASS]; cls[c] = "floor"
            elif c in wall and not inseam:
                dom[c] = [wall[c] & 0x3FF]; cls[c] = "wall"
            elif inseam:
                o = old[y * W0 + x] if x < W0 and y < H0 else None
                om = (o & 0x3FF) if o is not None else None
                if om == 0x357 and os.environ.get("KEEPBOULDERS", "1") == "1":
                    dom[c] = [om]; cls[c] = "keep"
                elif x < EDGEPAD or x >= W - EDGEPAD or y >= H - EDGEPADY:
                    dom[c] = ROCKD; cls[c] = "rock"
                else:
                    dom[c] = ROCKD + RIM + TEAL + [SAND, GRASS]; cls[c] = "seam"
            elif x < W0 and y < H0 and (x < FREE_ROCK_X or not (old[y * W0 + x] >> 10 & 1) or (old[y * W0 + x] & 0x3FF) == 0x357):
                dom[c] = [old[y * W0 + x] & 0x3FF]; cls[c] = "keep"
            else:
                dom[c] = ROCKD; cls[c] = "rock"
    E = ember()

    def pref(c, v):
        k = cls[c]
        if k == "floor":
            ex, ey = c[0] - DX, c[1] - DY
            van = E.mid(ex, ey)
            # re-plant: grass where vanilla had bare teal on the odd diagonal, keep a bare path elsewhere
            want_grass = (van == GRASS) != (((ex + ey) % 3) == 0)
            return 5 if (v == GRASS) == want_grass else 1
        if k == "seam":
            x, y = c
            o = old[y * W0 + x] if x < W0 and y < H0 else None
            if o is not None and (o & 0x3FF) == v:
                return 4
            return 2 if v in (SAND, 0x351, 0x353) else 1
        if k == "rock":
            x, y = c
            near = any(cls.get((x + a, y + b)) in ("floor", "wall", "seam") for a in (-1, 0, 1) for b in (-1, 0, 1))
            if near:
                return 1
            return 3 if v in (0x351, 0x353) else 0
        return 1
    ids = None
    for sd in range(seed, seed + int(os.environ.get("RESTARTS", "4"))):
        try:
            ids = T.solve(P, W, H, dom, border=summit.BORDER, pref=pref, seed=sd,
                          max_nodes=maxn or int(os.environ.get("MAXN", "4000")), log=print)
            print("seed", sd)
            break
        except T.Fail as e:
            print("seed", sd, "fail", str(e)[:300])
            if "initial" in str(e):
                raise
    if ids is None:
        raise T.Fail("all restarts failed")
    out = []
    walkable = set(RIM) | set(TEAL) | {SAND, GRASS, 0x091, 0x089}
    for y in range(H):
        for x in range(W):
            c = (x, y)
            v = ids[c]
            if cls[c] == "keep" and x < W0 and y < H0 and (old[y * W0 + x] & 0x3FF) == v:
                out.append(old[y * W0 + x])
            elif cls[c] == "wall":
                out.append(wall[c])
            elif cls[c] in ("floor",) or (cls[c] == "seam" and v in walkable):
                out.append(lib.raw(v, 0, 3))
            else:
                out.append(lib.raw(v, 1, 0))
    return out


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    b = main(seed)
    if os.environ.get("WRITE", "1") == "1":
        lib.register_layout(NAME, W, H, *summit.PAIR, b, summit.BORDER)
        print("ok", W, H)
