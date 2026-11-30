"""summit.py - Entei's summit: General + SeviiIslands123 (MtEmber_Exterior / MtEmber_Summit vocabulary).
Composed as terraced sand tiers joined by stair stamps cut through 3-row cliff walls (35C,35C,359), a cave-mouth stamp
at the foot of the peak, a jump-ledge row, boulders and a crater-rim notch around Entei."""
import sys, json
sys.path.insert(0, ".")
import lib, design, tilesolve as T
from lib import kit

PAIR = ("gTileset_General", "gTileset_SeviiIslands123")
NAME = "MtMortar_EnteiChamber"
W_, H_ = 29, 32
EDGE = int(__import__("os").environ.get("EDGE", "4"))
NEAR = int(__import__("os").environ.get("NEAR", "99"))
BAND = 0
MAXN = int(__import__("os").environ.get("MAXN", "3000"))
FILL = [0x351]
BORDER = (0x071,) * 4

SAND = [0x385, 0x384, 0x386, 0x390, 0x391, 0x392, 0x393, 0x2C1, 0x366, 0x367, 0x36F]
ROCK = [0x334, 0x335, 0x336, 0x337, 0x33C, 0x33D, 0x33E, 0x33F, 0x34B, 0x34C, 0x34D, 0x34E, 0x34F, 0x351, 0x353, 0x355,
        0x359, 0x35B, 0x35C, 0x35D, 0x35E, 0x35F, 0x361]
GRASS = [0x008, 0x009, 0x010, 0x011, 0x37C, 0x37D, 0x37E, 0x38C, 0x38D, 0x38E, 0x384, 0x385, 0x386, 0x390, 0x391, 0x392, 0x393]
CLASSES = {"G": dict(domain=GRASS, elev=3, col=0), "W": dict(domain=ROCK, elev=0, col=1), "F": dict(domain=SAND, elev=3, col=0)}
LEG = {"#": "W", ".": "F", "g": "G"}

# sand rectangles (x0, x1, y0, y1). Each lower tier is 2 columns wider than the one above on both sides,
# which is how the vanilla Mt Ember walls end (upper edge at x, lower edge at x+2).
SAND_RECTS = [
    (11, 17, 3, 5),    # summit notch (Entei's alcove)
    (7, 21, 6, 10),    # summit plateau
    (5, 23, 14, 20),   # tier 2
    (3, 25, 23, 28),   # apron
]
ROCK_RECTS = []
# stairs: (x of the 091 column, y0, y1, width): cut through the wall rows y0..y1
STAIRS = [(14, 11, 13, 2), (8, 21, 22, 2)]
MOUTH = (23, 22)
ENTEI = (14, 4)
LEDGE = (17, 20, 23)    # y, x0, x1 (vanilla Exterior 4-wide ledge: boulders over both ends, rock on the right)
BOULDERS = [(10, 7), (18, 7), (11, 9), (17, 9), (9, 8), (19, 8),          # crater-rim scatter either side of the approach
            (20, 16), (23, 16), (23, 18), (7, 16), (10, 18), (13, 17), (16, 15), (17, 19), (8, 19),
            (7, 25), (12, 26), (17, 25), (22, 26), (20, 27), (5, 26), (15, 27)]
# cliff walls (35C face rows, 359 base row) as soft preferences; corners/ends are left to the exact solver
WALLS = [(11, 13, [(9, 19)]), (21, 22, [(5, 22)])]
FACES = [(29, 30, 5, 23)]    # sand sits above these 35C rows (the apron's south cliff)


def mask():
    g = [["#"] * W_ for _ in range(H_)]
    for (x0, x1, y0, y1) in SAND_RECTS:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                g[y][x] = "."
    for (x0, x1, y0, y1) in ROCK_RECTS:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                g[y][x] = "#"
    return g


def fixed_cells():
    f = {}
    for (sx, y0, y1, w) in STAIRS:
        for y in range(y0, y1 + 1):
            f[(sx, y)] = (0x091, 0, 3)
            for k in range(1, w):
                f[(sx + k, y)] = (0x089, 0, 3)
            base = (y == y1)
            f[(sx - 1, y)] = (0x359 if base else 0x35C, 1, 0)
            f[(sx + w, y)] = (0x359 if base else 0x35C, 1, 0)
    x, y = MOUTH
    if x > 0:
      f[(x, y)] = (0x346, 0, 3)
      f[(x + 1, y)] = (0x359, 1, 0)
      f[(x + 2, y)] = (0x33F, 1, 0)
      f[(x, y - 1)] = (0x35C, 1, 0)
      f[(x + 1, y - 1)] = (0x35D, 1, 0)
      f[(x + 2, y - 1)] = (0x334, 1, 0)
      f[(x - 1, y + 1)] = (0x008, 0, 3)
      f[(x, y + 1)] = (0x009, 0, 3)
    ly, lx0, lx1 = LEDGE
    for x in range(lx0, lx1 + 1):
        f[(x, ly)] = (0x363 if x == lx0 else 0x365 if x == lx1 else 0x364, 1, 0)
    for b in BOULDERS:
        f[b] = (0x357, 1, 0)
    return f


def build(log=print, seed=0, pads=(0, 0, 0, 0), maxn=None):
    """pads = extra rock columns/rows (left, top, right, bottom) around the 40x48 design: the flank fill has
    parity constraints against the border, so feasible pads are searched (see search.py)."""
    pl, pt, pr, pb = pads
    W, H = W_ + pl + pr, H_ + pt + pb
    g0 = mask()
    fixed0 = fixed_cells()
    for (x, y), (mid, col, el) in sorted(fixed0.items()):
        if mid in (0x091, 0x089, 0x346, 0x363, 0x364, 0x365, 0x357, 0x008, 0x009):
            g0[y][x] = "."
        else:
            g0[y][x] = "#"
    mx, my = MOUTH
    for y in (my + 1, my + 2) if mx > 0 else ():
        for x in range(mx - 3, mx + 3):
            g0[y][x] = "g"
    g = [["#"] * W for _ in range(H)]
    for y in range(H_):
        for x in range(W_):
            g[y + pt][x + pl] = g0[y][x]
    fixed = {(x + pl, y + pt): v for (x, y), v in fixed0.items()}
    rows = ["".join(r) for r in g]
    hard = set(fixed) | {(ENTEI[0] + pl, ENTEI[1] + pt)}
    restrict = None
    if NEAR < 50:
        near = set()
        for y in range(H):
            for x in range(W):
                if rows[y][x] != "#" or (x, y) in fixed:
                    for dx in range(-NEAR, NEAR + 1):
                        for dy in range(-NEAR, NEAR + 1):
                            near.add((x + dx, y + dy))
        restrict = {(x, y): set(FILL) for y in range(H) for x in range(W) if (x, y) not in near and min(x, y, W - 1 - x, H - 1 - y) >= EDGE}
    want = {}
    for (y0, y1, segs) in WALLS:
        for (xa, xb) in segs:
            for y in range(y0, y1 + 1):
                for x in range(xa, xb + 1):
                    want[(x + pl, y + pt)] = 0x359 if y == y1 else 0x35C
    for (fy0, fy1, fxa, fxb) in FACES:
        for y in range(fy0, fy1 + 1):
            for x in range(fxa, fxb + 1):
                want[(x + pl, y + pt)] = 0x35C
    P_ = design.T.Pair(PAIR)
    flo = set(SAND + GRASS)

    def pref(c, v):
        if c in want:
            return 3 if v == want[c] else 0
        own = (v in flo) == (rows[c[1]][c[0]] != "#")
        return 2 if own else 0
    blocks, ids = design.build(PAIR, rows, LEG, CLASSES, fixed=fixed, restrict=restrict, pref=pref, hard=hard, border=BORDER, seed=seed,
                               log=log, raster=False, max_nodes=maxn or MAXN, band=BAND)
    return blocks, ids, rows, (W, H)


if __name__ == "__main__":
    blocks, ids, rows, wh = build()
    print("\n".join(rows))
