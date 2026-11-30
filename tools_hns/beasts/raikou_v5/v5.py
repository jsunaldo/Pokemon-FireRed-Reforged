"""Round 3 ("too blank") driver: incremental sculpting of the approved c10 tiling.

Each step = rectangle class edits (+ new vanilla stamps) pulled into the valid tiling by raikou_v4/sculpt.py (local
exact LNS re-solves; every intermediate map keeps every 2x2 window vanilla). Stamps (stairs) and the cave mouth stay
fixed at their exact ids.

    python3 raikou_v5/v5.py STEP_IN STEP_OUT name        (name = a key of STEPS)
"""
import json, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE.parent / "raikou_v4"))
import ctxdom as C, ev, rk, stamps, sculpt, lns

R45 = stamps.grab(*stamps.STAMPS["r45_stair"])


def find_fixed(ids):
    """exact ids that must never move: every r45 stair stamp (located by its 089/091 pair) + the cave mouth."""
    fx = {}
    for (x, y), v in ids.items():
        if v == 0x089 and ids.get((x + 1, y)) == 0x091:
            ox, oy = x - 3, y - 2
            if all(ids.get((ox + i, oy + j)) == R45[j][i] for j in range(4) for i in range(6)):
                for j in range(4):
                    for i in range(6):
                        fx[(ox + i, oy + j)] = R45[j][i]
        if v == 0x0A9:
            for j in (-1, 0):
                for i in range(-2, 3):
                    fx[(x + i, y + j)] = ids[(x + i, y + j)]
    return fx


def stamp_edit(X, Y, grass_above):
    """r45 corridor-end stair with the stairs at (X, Y), X+1: returns (edits, fixed)."""
    ed = [(X - 1, Y - 2 - grass_above, X + 2, Y - 3, "g")] if grass_above else []
    fx = {}
    for j in range(4):
        for i in range(6):
            m = R45[j][i]
            fx[(X - 3 + i, Y - 2 + j)] = m
            ch = C.cls(m)
            ed.append((X - 3 + i, Y - 2 + j, X - 3 + i, Y - 2 + j, ch if ch in ".gSL" else "#"))
    return ed, fx


def R(x0, y0, x1, y1, ch):
    return [(x0, y0, x1, y1, ch)]


STEPS = {}
# 1: east arm off the pocket (x42-47 rows 28-39); pocket widened to x47
STEPS["arm"] = lambda: (R(42, 28, 47, 39, ".") + R(47, 40, 47, 44, ".") + R(44, 31, 46, 34, "g"), {})


def run(src, dst, name):
    ids = ev.load(src)
    edits, fx_new = STEPS[name]()
    fixed = find_fixed(ids)
    fixed.update(fx_new)
    t = time.time()
    ids2, rows = sculpt.run(ids, edits, fixed, log=print, rounds=3)
    off = lns.offcells(rows, ids2)
    print(f"{name}: {time.time()-t:.0f}s unmet {off}")
    json.dump({f"{x},{y}": v for (x, y), v in ids2.items()}, open(dst, "w"))
    W = max(x for x, y in ids2) + 1; H = max(y for x, y in ids2) + 1
    rk.render_blocks(C.PAIR, W, H, [ids2[(x, y)] for y in range(H) for x in range(W)], dst.replace(".json", ".png"),
                     scale=1, marks=[(x, y, (255, 0, 0)) for x, y in off])
    return off



# 2: east terrace (T2 level) rows 12-17 x30-45, joined to T2 by rows 14-17 x27-29 (corridor B's right wall x27 stays
#    straight from row 18 down); a 4-wide neck rows 18-19 x42-45 above corridor D
STEPS["terrace"] = lambda: (R(27, 14, 29, 17, ".") + R(30, 12, 45, 17, ".") + R(42, 18, 45, 19, ".") + R(31, 13, 36, 16, "g"), {})
def _corrD():
    ed, fx = stamp_edit(43, 27, 5)
    return ed, fx
STEPS["corrD"] = _corrD
STEPS["bulge"] = lambda: (R(34, 7, 45, 11, ".") + R(36, 8, 39, 10, "g") + R(42, 8, 43, 10, "d"), {})


STEPS["terrace2"] = lambda: (R(30, 12, 37, 17, "."), {})
# 3: east block content (sand only, real grass boxes), arm content
def ringed(x0, y0, x1, y1):
    """grass box with a 1-cell '.' ring (sand or green halo, as vanilla draws it)"""
    return R(x0 - 1, y0 - 1, x1 + 1, y1 + 1, ".") + R(x0, y0, x1, y1, "g")
STEPS["eastfill"] = lambda: (R(30, 12, 45, 17, "s") + R(35, 6, 45, 11, "s") + R(43, 7, 44, 9, "d")
                             + ringed(38, 8, 40, 9) + ringed(32, 14, 39, 15)
                             + R(42, 28, 47, 39, "s") + R(42, 40, 47, 44, "s") + ringed(44, 31, 45, 34), {})
STEPS["armgrass"] = lambda: (R(42, 30, 47, 35, "g") + R(35, 6, 35, 6, "s"), {})
# 4: T1 cleanup: no green strip, no dead-end stub, straight bottom edge, corridor C neck rows 35-36
STEPS["t1fix"] = lambda: (R(30, 2, 31, 2, "#") + R(14, 30, 15, 37, "#") + R(16, 35, 33, 37, "#") + R(34, 35, 37, 36, "s") + R(16, 30, 17, 34, "s"), {})
# 5: summit widened east (rows 1-6 to x26), lookout ledge row 7 over a T2 north extension rows 8-13 x18-26
STEPS["summitE"] = lambda: (R(15, 2, 22, 6, "s") + R(23, 3, 26, 6, "s") + R(18, 7, 26, 7, "L") + R(18, 8, 26, 13, "s"), {})
# 6: Raikou's throne: alcove in the summit's back wall (x13-15 row 1) between two 3-wide rock spurs; old stubs closed
STEPS["throne"] = lambda: (R(30, 2, 31, 2, "#") + R(13, 1, 15, 1, "s") + R(10, 1, 12, 3, "#") + R(16, 1, 18, 3, "#")
                           + R(13, 2, 15, 6, "s") + R(19, 2, 22, 6, "s") + R(1, 6, 3, 6, "s") + R(5, 6, 10, 6, "s")
                           + R(3, 7, 5, 8, "#"), {})
STEPS["extgrass"] = lambda: (R(20, 8, 26, 13, "s") + ringed(22, 10, 24, 11) + R(16, 30, 16, 30, "s"), {})
STEPS["trees"] = lambda: (R(20, 2, 21, 4, "d") + R(24, 3, 24, 3, "#") + R(19, 6, 19, 6, "#"), {})
# ---- MAIN (keep last)
if __name__ == "__main__":
    run(sys.argv[1], sys.argv[2], sys.argv[3])
