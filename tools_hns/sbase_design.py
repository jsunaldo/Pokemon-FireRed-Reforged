#!/usr/bin/env python3
"""Route119_SecretBase floor plan (original): wall mask -> solver -> furniture stamps (Emerald decoration shapes) -> events.
design() returns Emerald-numbered ids (secondary ids 0x200+); sbase_port.py renumbers them for FireRed."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sbase_solve as S, sbase_decor as D

W, H = 14, 11
RECTS = [(1, 1, 12, 4), (1, 5, 6, 7), (2, 8, 6, 9), (10, 5, 12, 8)]   # hall + west room (SW notch) + east wing
PC, EXIT = (1, 1), (4, 9)
# (stamp, x, y of top-left)
STAMPS = [
    ("PIKA_POSTER", 3, 0), ("RED_PLANT", 5, 0), ("SKY_POSTER", 7, 0), ("CUTE_POSTER", 10, 0), ("BIG_PLANT", 11, 0),
    ("ROUND_TV", 2, 1), ("HEAVY_CHAIR", 1, 2),
    ("CAMP_DESK", 7, 2), ("CAMP_CHAIR", 6, 3), ("CAMP_CHAIR", 10, 3),
    ("POKEMON_DESK", 3, 3), ("POKEMON_CHAIR", 3, 4), ("BLUE_BALLOON", 5, 4),
    ("RED_TENT", 1, 5), ("SURF_MAT", 4, 6), ("ATTRACT_MAT", 10, 6),
]
TRAINER = (4, 5)
DOLLS = [(10, 6), (12, 6), (10, 8), (12, 8)]


def mask():
    g = [["_"] * W for _ in range(H)]
    for x0, y0, x1, y1 in RECTS:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                g[y][x] = "."
    g[PC[1]][PC[0]] = "P"
    g[EXIT[1]][EXIT[0]] = "X"
    return ["".join(r) for r in g]


def terrain():
    """Wall solver output: Emerald ids of the empty base (floor + walls + PC + exit mat)."""
    r = S.solve(mask(), seed=1)
    assert isinstance(r, list), "no exact-window wall assignment for this floor plan"
    return r


def cell(mid):
    """(collision, elevation) as vanilla places the empty-base ids."""
    if mid in (0x20A, 0x204, 0x20E, 0x214):
        return 0, 3
    if mid in (0x220, 0x222, 0x223):
        return 1, 3
    return 1, 0


def design():
    ter = terrain()
    ids = [row[:] for row in ter]
    col = [[cell(v)[0] for v in row] for row in ter]
    elev = [[cell(v)[1] for v in row] for row in ter]
    stamps, st = [], D.stamps()
    for name, x0, y0 in STAMPS:
        s = st[name]
        placed = []
        for j in range(s["h"]):
            for i in range(s["w"]):
                x, y = x0 + i, y0 + j
                base = ter[y][x]
                base_wall = base == 0x202
                if s["perm"] == "NA_WALL":
                    assert base_wall, (name, x, y, "poster needs a north-wall cell")
                else:
                    assert base_wall or base == 0x20A, (name, x, y, "stamp cell is %03X" % base)
                if s["perm"] in ("BEHIND_FLOOR",) and j > 0:
                    assert not base_wall, (name, x, y)
                if s["perm"] in ("SOLID_FLOOR", "PASS_FLOOR"):
                    assert not base_wall, (name, x, y, "floor stamp on a wall")
                mid = s["tiles"][j][i] + (1 if (base_wall and s["perm"] == "BEHIND_FLOOR") else 0)
                c = D.collision(s["tiles"][j][i], s["perm"])
                if base_wall:
                    c = 1                       # stays a wall: the base row is unreachable anyway
                assert all((x, y) != p for p in (PC, EXIT, TRAINER))
                ids[y][x], col[y][x] = mid, c
                placed.append((x, y, mid, base))
        stamps.append(dict(name=name, x=x0, y=y0, perm=s["perm"], cells=placed))
    # elevation stays the underlying cell's (floor 3, wall row 0), as ShowDecorationOnMap_ does
    return dict(W=W, H=H, ids=ids, col=col, elev=elev, terrain=ter, stamps=stamps, trainer=TRAINER, dolls=DOLLS, exit=EXIT, pc=PC)


if __name__ == "__main__":
    d = design()
    for y in range(H):
        print(" ".join("%03X%s" % (d["ids"][y][x], "#" if d["col"][y][x] else " ") for x in range(W)))
