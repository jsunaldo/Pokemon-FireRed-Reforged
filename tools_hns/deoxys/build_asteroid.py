"""build_asteroid.py - SpaceAsteroid, Deoxys's rock adrift in space (the v3 Deoxys trip).

Tileset pair: gTileset_GeneralSpace (= General with its water palettes recoloured to space) +
gTileset_SeviiIslands67 (Birth Island's own secondary). The tiling is solved on the vanilla pair
(General + SeviiIslands67) with the exact 2x2-window solver, so every seam is a vanilla seam:
open water becomes the void, sea rocks become drifting debris, Birth Island / Sevault Canyon /
Cape Brink mountain pieces become the asteroid, and Birth Island's gravel dais is Deoxys's altar.

    python3 build_asteroid.py --dry     # solve + print
    python3 build_asteroid.py           # solve + write layout/map
"""
import os
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import functools
print = functools.partial(print, flush=True)
import lib  # noqa: E402
from lib import T, kit  # noqa: E402

PAIR = ("gTileset_General", "gTileset_SeviiIslands67")
REAL_PRIMARY = "gTileset_GeneralSpace"
NAME = "SpaceAsteroid"
BORDER = (0x276, 0x276, 0x276, 0x276)

H = lambda s: [int(t, 16) for t in s.split()]  # noqa: E731
WPLAIN = H("276 273 12B 1D9 1D0 26D 26F 27D 27F 277")
WEDGE = H("120 121 123 128 129 12A 12C 130 131 246 247 24E 24F 253 254 26A 26B 26C 268 269 270 271 272 274 275 278 279 27E 1DC 1E4")
WATER = WPLAIN + WEDGE
SHORE = H("27A 27B 27C 31D 31F 2DB 2DC 2DD")
DEBRIS = H("244 245 24C 24D 366 36E 212 213 21A 21B 110 111 118 119 1CB 1CC 1D3 1D4")
ROCK = H("068 069 06A 06B 06C 06D 070 071 072 073 075 078 079 07A 07B 07C 07D 080 081 082 084 086 088 08A "
         "090 092 0A1 0B2 0B3 0BA 0BB 30D 32F 330 338")
FLOOR = H("349 340 341 342 343 344 345 346 348 34A 350 351 352 207")
GRASS = H("008 009 010 011 132 133 134 0C2")
GRAVEL = H("329 32B 32C 32D 331 332 333 339 33A 33B 359 35A")
TREE = H("00E 00F 01E 01F 026 027")
STAIR = H("089 091")

MASK = [r.rstrip("\n") for r in (Path(__file__).resolve().parent / "asteroid_mask.txt").read_text().splitlines()]
WM = max(len(r) for r in MASK)
MASK = [r.ljust(WM) for r in MASK]


def domains(mask):
    Hh, W = len(mask), len(mask[0])
    dom = {}
    land = {(x, y) for y in range(Hh) for x in range(W) if mask[y][x] != " "}

    def near(x, y, r):
        return any((x + dx, y + dy) in land for dx in range(-r, r + 1) for dy in range(-r, r + 1))
    for y in range(Hh):
        for x in range(W):
            ch = mask[y][x]
            if ch == " ":
                dom[(x, y)] = (WATER + SHORE) if near(x, y, 1) else WPLAIN
            elif ch == "#":
                dom[(x, y)] = ROCK + SHORE + WATER if not all((x + dx, y + dy) in land for dx in (-1, 0, 1) for dy in (-1, 0, 1)) else ROCK
            elif ch == ".":
                dom[(x, y)] = FLOOR + GRASS
            elif ch == ",":
                dom[(x, y)] = GRASS + FLOOR
            elif ch == "G":
                dom[(x, y)] = GRAVEL
            elif ch == "T":
                dom[(x, y)] = TREE + GRASS
            elif ch == "=":
                dom[(x, y)] = STAIR
            elif ch == "S":
                dom[(x, y)] = ROCK
            else:
                raise SystemExit("bad mask char " + ch)
    return dom


CORE = {" ": {0x12B: 9, 0x276: 8}, "#": {0x071: 5, 0x073: 4}, ".": {0x349: 6}, ",": {0x008: 4, 0x009: 4, 0x010: 4, 0x011: 4}, "G": {0x332: 5}}


def load_rows():
    rows = (Path(__file__).resolve().parent / "asteroid_mask.txt").read_text().splitlines()
    W = max(len(r) for r in rows)
    return [r.ljust(W).replace(" ", "~") for r in rows]


def ctx_domains(rows, fixed=None, fz=1):
    import actx
    dom, bad = actx.domains(rows, fixed)
    for (x, y) in bad:
        d = actx.fuzzy(rows, x, y, fz)
        if not d:
            d = actx.fuzzy(rows, x, y, fz + 1)
        dom[(x, y)] = d
    return dom, bad


def main():
    import actx
    rows = load_rows()
    W, Hh = len(rows[0]), len(rows)
    print("class-window problems:", actx.check2(rows))
    import lns_ast
    if os.environ.get("DOM") == "ctx":
        dom, bad = ctx_domains(rows)
        print("fuzzy cells:", len(bad))
    else:
        C = lns_ast.CLS
        dom = {}
        for y in range(Hh):
            for x in range(W):
                k = rows[y][x]
                d = set(C[k])
                nb = {rows[y + b][x + a] for a in (-1, 0, 1) for b in (-1, 0, 1)
                      if 0 <= x + a < W and 0 <= y + b < Hh}
                if k in ".," and "#" in nb:
                    d |= C["#"]            # a floor cell on a rock edge may become rock (corner pieces)
                if k == "#" and "~" in nb:
                    d |= C["~"]            # an outline rock cell may become shore
                if k == "=" or (k == "#" and "=" in nb):
                    d |= C["#"] | C["="]   # stairs and the band around them: let vanilla pick the exact cut
                if k in ".," and "=" in nb:
                    d |= C["#"] | C["="]
                if k in ".," and ({".", ","} - {k}) & nb:
                    d |= C["." if k == "," else ","]
                if os.environ.get("SOFT") == "all":
                    for kk in nb:
                        if kk in "#.,~" and not (k == "~" and kk in ".,") and not (k in ".," and kk == "~"):
                            d |= C[kk]
                dom[(x, y)] = d
    I = actx.index()
    g = lambda x, y: rows[y][x] if 0 <= x < W and 0 <= y < Hh else "~"  # noqa: E731
    def pref(c, v):
        x, y = c
        k = actx.key9(g, x, y)
        h = I.hits.get(k, {}).get(v, 0)
        own = 1000 if actx.cls(v) == rows[y][x] else 0
        core = {0x276: 50, 0x12B: 40, 0x071: 20, 0x349: 20}.get(v, 0)
        return own + h + core
    P = T.Pair(PAIR)
    ids = T.solve(P, W, Hh, dom, border=BORDER, pref=pref, max_nodes=200000, log=lambda *a: None)
    for y in range(Hh):
        print("".join(actx.cls(ids[(x, y)]) for x in range(W)).replace("~", " ") + "|")
    return rows, ids


if __name__ == "__main__":
    main()
