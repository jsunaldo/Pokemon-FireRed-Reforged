"""hollow2.py - Entei summit VARIANT: a walled grassy hollow (teal ground + tall grass) below the apron's south cliff,
reached by a stair cut through that cliff. Rows 0-28 of the committed summit (09bb92703) are kept verbatim; the cliff
rows and the new rows below are solved with the exact vanilla-window solver from a hand-drawn mask.
    python3 hollow2.py [seed]"""
import sys, struct, subprocess, os
sys.path.insert(0, ".")
import lib, summit, tilesolve as T

NAME = summit.NAME; BASE = "09bb92703"; ROOT = lib.ROOT
W, H0 = summit.W_, summit.H_
KEEP = int(os.environ.get("KEEP", "29"))                     # rows 0..KEEP-1 are kept as-is
TEAL = [0x008, 0x009, 0x010, 0x011]
GRASS = 0x00D
ROCKD = [0x334, 0x335, 0x336, 0x337, 0x33E, 0x33F, 0x345, 0x347, 0x34E, 0x34F, 0x351, 0x353, 0x355, 0x356, 0x359,
         0x35B, 0x35C, 0x35D, 0x385, 0x354, 0x35E, 0x35F, 0x360, 0x361, 0x362, 0x366, 0x367, 0x368, 0x369, 0x36A, 0x36F]
RIM = [0x37C, 0x37D, 0x37E, 0x38C, 0x38D, 0x38E, 0x384, 0x386, 0x390, 0x391, 0x392, 0x393]
# mask rows from y=KEEP; '#' rock, 's' stair, '.' teal floor, 'g' tall grass core, '?' rock-or-floor
MASK = os.environ.get("MASK_FILE")
DEFAULT = r"""
#############################
#############################
#############################
#############################
#############################
#############################
#############################
#############################
#############################
#############################
#############################
#############################
"""


OVR = {}
if os.environ.get("STAIR"):
    sx, sy0 = [int(v) for v in os.environ["STAIR"].split(",")]
    for yy in range(sy0, int(os.environ.get("KEEP", "29"))):
        OVR[(sx, yy)] = OVR[(sx + 1, yy)] = "s"
        OVR[(sx - 1, yy)] = OVR[(sx + 2, yy)] = "#"

for part in filter(None, os.environ.get("FREE", "").split(";")):
    a, b, c_, d = [int(v) for v in part.split(",")]
    for yy in range(c_, d + 1):
        for xx in range(a, b + 1):
            OVR.setdefault((xx, yy), "#")


def base_blocks():
    b = subprocess.check_output(["git", "show", f"{BASE}:data/layouts/{NAME}/map.bin"], cwd=ROOT)
    return list(struct.unpack(f"<{W * H0}H", b))


def load_mask(text):
    rows = [r for r in text.strip("\n").split("\n")]
    assert all(len(r) == W for r in rows), [len(r) for r in rows]
    return rows


def main(rows, seed=0, maxn=int(os.environ.get("MAXN", "50000"))):
    H = KEEP + len(rows)
    P = T.Pair(summit.PAIR); old = base_blocks()
    dom, cls = {}, {}
    for y in range(H):
        for x in range(W):
            c = (x, y)
            if y < KEEP:
                dom[c] = [old[y * W + x] & 0x3FF]; cls[c] = "fixed"
                if c in OVR:
                    cls[c] = OVR[c]; dom[c] = [0x091, 0x089] if OVR[c] == "s" else ROCKD
                continue
            ch = rows[y - KEEP][x]
            cls[c] = ch
            if ch == "#":
                dom[c] = ROCKD
            elif ch == "s":
                dom[c] = [0x091, 0x089]
            elif ch in ".g":
                dom[c] = TEAL + [GRASS]
            elif ch == "R":            # sand floor; rims/teal allowed (walkable)
                dom[c] = [0x385] + RIM + TEAL
            elif ch == "t":            # teal ring (walkable)
                dom[c] = TEAL + RIM
            elif ch == "G":            # tall grass, forced
                dom[c] = [GRASS]
            elif ch == "F":            # keep the committed tile
                dom[c] = [old[y * W + x] & 0x3FF]
            elif ch == "X":            # rock or sand/rim (solver decides the tier outline)
                dom[c] = ROCKD + [0x385] + RIM
            elif ch == "B":
                dom[c] = [0x357]
            elif ch == "S":
                dom[c] = [0x385, 0x357]
            elif ch == "?":
                dom[c] = ROCKD + TEAL + [GRASS] + (RIM if os.environ.get("RIMQ") else [])
            elif ch == "~":            # sand rim tiles allowed
                dom[c] = ROCKD + [0x385, 0x384, 0x386, 0x390, 0x391, 0x392, 0x393, 0x37C, 0x37D, 0x37E, 0x38C, 0x38D, 0x38E]

    def pref(c, v):
        k = cls[c]
        if k == "fixed":
            return 1
        if k == "g":
            return 5 if v == GRASS else 1
        if k == ".":
            return 4 if v in TEAL else 0
        if k == "X":
            return 2 if v == 0x385 else 1
        if k == "R":
            return 4 if v == 0x385 else 1
        if k == "t":
            return 3 if v in TEAL else 1
        if k == "S":
            return 3 if v == 0x385 else 0
        if k == "#":
            # deep fill far from floor
            near = any(cls.get((c[0] + dx, c[1] + dy), "#") in ".gs?" for dx in (-1, 0, 1) for dy in (-1, 0, 1))
            if not near:
                return 3 if v in (0x351, 0x353) else 0
            return 1
        return 1
    ids = None
    if os.environ.get("BAND"):
        ids = T.solve_banded(P, W, H, dom, summit.BORDER, band=int(os.environ["BAND"]), tries=8, seed=seed, pref=pref,
                             max_nodes=maxn)
    for sd in ([] if ids else range(seed, seed + int(os.environ.get("RESTARTS", "1")))):
        try:
            ids = T.solve(P, W, H, dom, border=summit.BORDER, pref=pref, seed=sd, max_nodes=maxn, log=print,
                          raster=bool(os.environ.get("RASTER")))
            print("seed", sd); break
        except T.Fail as e:
            if "initial" in str(e):
                raise
            print("seed", sd, "fail", str(e)[:60])
    if ids is None:
        raise T.Fail("all restarts failed")
    out = []
    for y in range(H):
        for x in range(W):
            c = (x, y)
            if (y < KEEP and c not in OVR) or cls.get(c) == "F" or (cls.get(c) == "B" and y < H0):
                out.append(old[y * W + x]); continue
            v = ids[c]
            walk = cls[c] == "G" or (cls[c] == "S" and v == 0x385) or cls[c] in "Rt" or (cls[c] == "X" and v in [0x385] + RIM) or v in TEAL or v in (GRASS, 0x091, 0x089) or (cls[c] in "~?" and v in (0x385, 0x384, 0x386, 0x390, 0x391, 0x392, 0x393, 0x37C, 0x37D, 0x37E, 0x38C, 0x38D, 0x38E))
            out.append(lib.raw(v, 0, 3) if walk else lib.raw(v, 1, 0))
    return out, H


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    rows = load_mask(open(MASK).read() if MASK else DEFAULT)
    b, H = main(rows, seed)
    if os.environ.get("WRITE", "1") == "1":
        lib.register_layout(NAME, W, H, *summit.PAIR, b, summit.BORDER)
        print("ok", W, H)
