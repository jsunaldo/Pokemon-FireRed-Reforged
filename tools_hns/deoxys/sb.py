"""sb.py - Suicune's basin (MtSilver_SuicuneGrotto), round 3.

Outdoor hidden forest basin on HnsJohtoNorthEast + HnsMahoganyTown (the Lake of Rage / Route 42 /
Mt Silver Outside pair). The picture is authored as a class mask (MASK below); trees are laid out
only as 2x2 blocks on the tree grid (even x, even y with the 1C 1D 14 15 border), lake cells take
their shore piece from the Lake of Rage shore rules, and the exact-seam solver (tilesolve) picks the
remaining edge pieces so that every 2x2 window occurs in a vanilla layout on this pair.

    python3 sb.py            # solve + write layout/map.json
    python3 sb.py --dry      # solve only, print the id grid
"""
import json
import functools
print = functools.partial(print, flush=True)
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib  # noqa: E402
from lib import T, kit  # noqa: E402

PAIR = ("gTileset_HnsJohtoNorthEast", "gTileset_HnsMahoganyTown")
NAME = "MtSilver_SuicuneGrotto"
BORDER = (0x01C, 0x01D, 0x014, 0x015)

GRASS = [0x000, 0x001, 0x008, 0x009, 0x00E, 0x00F, 0x016, 0x004, 0x22A, 0x22B, 0x005, 0x133, 0x134, 0x2E3, 0x2E4]
TREE = [0x012, 0x013, 0x014, 0x015, 0x01A, 0x01B, 0x01C, 0x01D, 0x022, 0x023, 0x024, 0x025, 0x018, 0x019]
TALL = [0x00D, 0x00B, 0x00C]
WATER = [0x122, 0x123, 0x124, 0x12A, 0x12B, 0x12C, 0x130, 0x131]
ROCK = [0x071]
ROCKX = [0x068, 0x069, 0x06A, 0x06B, 0x06C, 0x06D, 0x070, 0x071, 0x072, 0x073, 0x075, 0x078, 0x079, 0x07A,
         0x07B, 0x07C, 0x07D, 0x0B2, 0x0B3, 0x0B4, 0x0B5, 0x0BA, 0x0BB]
SAND = [0x0D0, 0x0D1, 0x0D2, 0x0D3, 0x0D4, 0x0D5, 0x0D8, 0x0D9, 0x0DA, 0x0E0, 0x0E1, 0x0E2, 0x0E3, 0x0E4, 0x0E5]

CLASSES = {
    ".": GRASS, ",": TALL, "T": TREE, "~": WATER, "R": ROCK, "x": ROCKX, "u": [0x07C], "c": [0x079],
    "s": SAND, "b": [0x005], "f": [0x004, 0x000, 0x001, 0x008, 0x009],
}
CLASSES["F"] = sorted(set(WATER) | set(TREE) | set(GRASS) | set(TALL))
# Lake of Rage shoreline palette for EV["flex"] cells: the solver may bend the shore with tree lips (2E3 2E4),
# shore bushes (272), lilypad trees (308-311) and logs, the way Lake of Rage's own shore is drawn
FLEX = sorted(set(WATER) | set(TREE) | set(GRASS) | set(TALL) | {0x272, 0x308, 0x309, 0x310, 0x311, 0x30A, 0x30C, 0x30D,
              0x30E, 0x30F, 0x314, 0x315, 0x316, 0x317, 0x01E, 0x01F, 0x026, 0x027})
CLASSES["K"] = sorted(set(TREE) | set(GRASS) - {0x133, 0x134, 0x2E3, 0x2E4} | set(TALL))
CLASSES["J"] = sorted(set(ROCKX) | set(TREE) | set(GRASS) - {0x133, 0x134, 0x2E3, 0x2E4} | set(TALL))
# plateau end against the border forest: plain rock, its straight right edge (072/075 over 07A) or whole trees
CLASSES["E"] = sorted({0x071, 0x072, 0x075, 0x079, 0x07A} | set(TREE))
# spit-tip shore over a wooded flank: plain shore (133 134) or a tree lip (2E3 2E4) whose tree runs on below
CLASSES["L"] = [0x133, 0x134, 0x2E3, 0x2E4]
CLASSES["5"] = [0x075]
CLASSES["2"] = [0x072]

MASK = None  # filled in by design() below


def design():
    from sb_mask import MASK as M, EVENTS
    return M, EVENTS


def water_rule(m, x, y):
    """Lake of Rage shore piece for a water cell (rim drawn on the water side for N/W/E; the south rim
    belongs to the land tile below)."""
    H, W = len(m), len(m[0])
    def land(xx, yy):
        if not (0 <= xx < W and 0 <= yy < H):
            return True
        return m[yy][xx] != "~"
    n, s, w, e = land(x, y - 1), land(x, y + 1), land(x - 1, y), land(x + 1, y)
    if n and w:
        return 0x122
    if n and e:
        return 0x124
    if n:
        return 0x123
    if w:
        return 0x12A
    if e:
        return 0x12C
    if land(x + 1, y - 1):
        return 0x130
    if land(x - 1, y - 1):
        return 0x131
    return 0x12B


def build(seed=1, dry=False, log=print, max_nodes=15000):
    M, EV = design()
    M = [list(r) for r in M]
    for _ in range(200):
        try:
            return _build(["".join(r) for r in M], EV, seed, log, max_nodes)
        except T.Fail as e:
            if MEADOW_WIDE:
                raise                   # tall grass cells already may fall back to grass: nothing to loosen
            cells = [c for c in e.cells if 0 <= c[0] < len(M[0]) and 0 <= c[1] < len(M) and M[c[1]][c[0]] == ","]
            if not cells:
                near = {(c[0] + dx, c[1] + dy) for c in e.cells for dx in (-1, 0, 1) for dy in (-1, 0, 1)}
                cells = [c for c in near if 0 <= c[0] < len(M[0]) and 0 <= c[1] < len(M) and M[c[1]][c[0]] == ","]
            if not cells:
                if not e.cells:
                    raise
                cx, cy = e.cells[0]
                for yy in range(max(0, cy - 4), min(len(M), cy + 6)):
                    print(f"{yy:2} " + "".join(M[yy][max(0, cx - 8):cx + 9]), file=sys.stderr)
                raise
            for (x, y) in cells:
                M[y][x] = "."
            log(f"  tall grass -> grass at {cells}")
    raise SystemExit("too many loosenings")


MEADOW_WIDE = True
TREE_SAFE = True
SOFT = False
SCAN = True


def domains(M, EV, notall=False):
    H, W = len(M), len(M[0])
    dom = {}
    for y in range(H):
        for x in range(W):
            ch = M[y][x]
            if notall and ch == ",":
                ch = "."
            if (x, y) in EV.get("fixed", {}):
                dom[(x, y)] = [EV["fixed"][(x, y)]]
                continue
            d = list(CLASSES[ch])
            if ch in ".," and y > 0 and M[y - 1][x] == "~":
                d = [0x133, 0x134]
            elif ch in ".,":
                d = [v for v in GRASS + TALL if v not in (0x133, 0x134, 0x2E3, 0x2E4)] if MEADOW_WIDE else \
                    [v for v in d if v not in (0x133, 0x134, 0x2E3, 0x2E4)]
            dom[(x, y)] = d
    for c in EV.get("flex", ()):
        if c not in EV.get("fixed", {}) and c not in EV.get("hard", ()):
            dom[c] = list(FLEX)
    if SOFT:
        # soft shoreline: a cell on a water/meadow boundary may take either side's pieces
        hard = set(EV.get("hard", ()))
        soft = {}
        for (x, y), d in dom.items():
            ch = M[y][x]
            if ch not in "~.,F" or (x, y) in hard or (x, y) in EV.get("fixed", {}):
                continue
            nb = {M[y + dy][x + dx] for dx in (-1, 0, 1) for dy in (-1, 0, 1) if 0 <= x + dx < W and 0 <= y + dy < H}
            if "~" in nb and (nb & set(".,")):
                soft[(x, y)] = sorted(set(d) | set(WATER) | set(GRASS) | set(TALL))
        dom.update(soft)
    return dom


MEADOW_IDS = {0x000, 0x001, 0x008, 0x009, 0x004, 0x00D, 0x00B, 0x00C, 0x005, 0x002, 0x00E, 0x00F, 0x016, 0x22A, 0x22B}


def decorate(P, W, H, ids, patches, log):
    """Grow tall-grass patches / flower beds into an already valid tiling. For each cell of a patch rectangle
    (centre first) the cell is forced to the patch id and its surroundings (meadow cells within R) re-solved
    with everything else frozen; the change is kept only if a tiling exists. Only meadow cells ever move, and
    the result still satisfies every window."""
    import bandsolve
    R = 5
    for (x0, y0, x1, y1, want) in patches:
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        cells = sorted(((x, y) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)),
                       key=lambda c: (abs(c[0] - cx) + abs(c[1] - cy), c))
        inside = set(cells)
        got = 0
        # phase 1: re-solve the whole patch (+ring) at once, preferring the patch id inside
        dom = {c: [v] for c, v in ids.items()}
        free = [c for c in ((x, y) for y in range(y0 - R, y1 + R + 1) for x in range(x0 - R, x1 + R + 1))
                if c in ids and ids[c] in MEADOW_IDS]
        for c in free:
            dom[c] = sorted(MEADOW_IDS)
        cur0 = dict(ids)

        def pref0(c, v):
            if c in inside:
                return 5 if v == want else (4 if (want == 0x00D and v in (0x00B, 0x00C)) else 0)
            return 3 if v == cur0[c] else (1 if v in (0x000, 0x001, 0x008, 0x009) else 0)
        try:
            ids = bandsolve.solve(P, W, H, dom, [(free, free)], BORDER, pref=pref0, max_nodes=1500, log=lambda *a: None)
        except T.Fail:
            pass
        for (sx, sy) in cells:
            if ids[(sx, sy)] == want or ids[(sx, sy)] not in MEADOW_IDS:
                got += ids[(sx, sy)] == want
                continue
            dom = {c: [v] for c, v in ids.items()}
            free = []
            for y in range(sy - R, sy + R + 1):
                for x in range(sx - R, sx + R + 1):
                    c = (x, y)
                    if c in ids and ids[c] in MEADOW_IDS and not (c in inside and ids[c] == want):
                        dom[c] = sorted(MEADOW_IDS)
                        free.append(c)
            dom[(sx, sy)] = [want]
            cur = dict(ids)

            def pref(c, v, cur=cur):
                return 3 if v == cur[c] else (1 if v in (0x000, 0x001, 0x008, 0x009) else 0)
            try:
                ids = bandsolve.solve(P, W, H, dom, [(free, free)], BORDER, pref=pref, max_nodes=1500, log=lambda *a: None)
                got += 1
            except T.Fail:
                pass
        log(f"  decor {x0},{y0}-{x1},{y1} {want:03X}: {got}/{len(inside)} cells")
    return ids


def _build(M, EV, seed, log, max_nodes):
    H, W = len(M), len(M[0])
    assert all(len(r) == W for r in M), [len(r) for r in M]
    P = T.Pair(PAIR)
    if TREE_SAFE:
        import tree_check
        tree_check.tree_safe_windows(P)      # no window that would cut a tree in half (rules learned from vanilla)
    dom = domains(M, EV)
    pref_v = {}
    rnd = random.Random(seed)
    for y in range(H):
        for x in range(W):
            ch = M[y][x]
            if ch == "~":
                pref_v[(x, y)] = water_rule(M, x, y)
            elif ch == "." and not (y > 0 and M[y - 1][x] == "~"):
                base = (0x000, 0x001) if rnd.random() < 0.7 else (0x008, 0x009)
                pref_v[(x, y)] = base[x % 2]
            elif ch == ",":
                pref_v[(x, y)] = 0x00D

    def pref(c, v):
        ch = M[c[1]][c[0]]
        if pref_v.get(c) == v:
            return 4
        if ch == "," and v in TALL:
            return 3
        if ch == "." and v in (0x000, 0x001, 0x008, 0x009):
            return 3
        if ch == "." and v in (0x00E, 0x00F, 0x016, 0x004):
            return 2
        if ch == "~" and v in WATER:
            return 2
        if ch == "T" and v in TREE:
            return 3
        if v in (0x12B,):
            return 1
        return 0
    import bandsolve
    regions = []
    for y0 in range(0, H, 3):
        search = [(x, y) for y in range(y0, min(H, y0 + 8)) for x in range(W)]
        commit = [(x, y) for y in range(y0, min(H, y0 + 3)) for x in range(W)]
        regions.append((search, commit))
    ids = bandsolve.solve(P, W, H, dom, regions, BORDER, pref=pref, max_nodes=max_nodes, log=log)
    ids = decorate(P, W, H, ids, EV.get("decor", ()), log)
    blocks = []
    for y in range(H):
        for x in range(W):
            mid = ids[(x, y)]
            if mid in WATER:
                col, el = 0, 1
            elif mid in (0x308, 0x309, 0x310, 0x311, 0x30A, 0x30C, 0x30D, 0x30E, 0x30F, 0x314, 0x315, 0x316, 0x317):
                col, el = 1, 0
            elif mid == 0x0A9:
                col, el = 0, 3
            else:
                _, col, el = P.block(mid)
            blocks.append(lib.raw(mid, col, el))
    return M, EV, W, H, ids, blocks


def write(M, EV, W, H, blocks):
    lid = lib.register_layout(NAME, W, H, *PAIR, blocks, BORDER)
    mp = lib.ROOT / "data/maps" / NAME / "map.json"
    mj = json.loads(mp.read_text())
    mj["map_type"] = "MAP_TYPE_ROUTE"
    mj["requires_flash"] = False
    mj["music"] = EV.get("music", mj["music"])
    mj["weather"] = "WEATHER_NONE"
    o = mj["object_events"][0]
    o["x"], o["y"] = EV["suicune"]
    o["elevation"] = 3
    o["movement_type"] = EV.get("suicune_facing", "MOVEMENT_TYPE_FACE_UP")
    mj["bg_events"] = [{"type": "hidden_item", "x": x, "y": y, "elevation": 3, "item": item, "flag": flag,
                        "quantity": 1, "underfoot": False} for (x, y, item, flag) in EV.get("hidden", ())]
    w = mj["warp_events"][0]
    w["x"], w["y"] = EV["door"]
    w["elevation"] = 0
    mp.write_text(json.dumps(mj, indent=2) + "\n")
    return lid


if __name__ == "__main__":
    dry = "--dry" in sys.argv
    M, EV, W, H, ids, blocks = build(dry=dry)
    for y in range(H):
        print(" ".join(f"{ids[(x, y)]:03X}" for x in range(W)))
    if not dry:
        write(M, EV, W, H, blocks)
        print("written")
