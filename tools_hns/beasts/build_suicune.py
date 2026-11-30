"""Suicune's grotto: MtSilver_SuicuneGrotto (behind the new waterfall in MtSilver_1F_WaterfallRoom)."""
import sys; sys.path.insert(0, ".")
import lib, design, tilesolve as T
from lib import kit
PAIR = ("gTileset_HnsJohtoNorthEast", "gTileset_HnsCaveGray")
NAME = "MtSilver_SuicuneGrotto"
W_, H_ = 32, 30
EXC = {0x282, 0x283, 0x2AA, 0x2AB, 0x2B2, 0x2B3, 0x2B5, 0x28E, 0x2C8, 0x2C9, 0x2CA, 0x287, 0x296, 0x297, 0x285, 0x2AF, 0x2BC, 0x2BD, 0x2C1, 0x2B0, 0x2B1}
_P = T.Pair(PAIR)
WALL = [0x288,0x289,0x28A,0x290,0x291,0x292,0x298,0x299,0x29A,0x29B,0x29C,0x2A0,0x2A1,0x2A2,0x2A3,0x2A4,0x2C3,0x2C4,0x2C5,0x2C6,0x2C7,0x2CE,0x2EC,0x2ED,0x2EE,0x2EF,0x2F0,0x2F1,0x2FE,0x2FF,0x313,0x314,0x315,0x319,0x31A,0x31B,0x31E,0x31F,0x334]
WATER = [0x12B, 0x12A, 0x12C, 0x123, 0x120, 0x121, 0x1AE, 0x329, 0x32A, 0x130, 0x131]
CLASSES = {"W": dict(domain=WALL, elev=0, col=1), "F": dict(domain=[0x281, 0x282, 0x283], elev=3, col=0),
           "~": dict(domain=WATER, elev=1, col=0)}
PLAT = [0x2D0, 0x2D1, 0x2D2, 0x2D8, 0x2D9, 0x2DA, 0x2E0, 0x2E1, 0x2E2, 0x2DB, 0x2DC, 0x2D3, 0x284]
CLASSES["P"] = dict(domain=PLAT, elev=3, col=0)
LEG = {"#": "W", ".": "F", "~": "~", "P": "P"}


SPANS = {   # y: [(x0, x1), ...] floor spans (inclusive)
    3: [(11, 21)], 4: [(8, 24)], 5: [(6, 26)], 6: [(5, 27)], 7: [(4, 27)], 8: [(4, 26)], 9: [(4, 26)],
    10: [(4, 27)], 11: [(4, 28)], 12: [(4, 28)], 13: [(4, 27)],
    14: [(22, 27)], 15: [(22, 28)], 16: [(23, 28)],
    17: [(9, 28)], 18: [(8, 28)], 19: [(8, 28)], 20: [(8, 27)],
    21: [(9, 13), (21, 27)], 22: [(9, 13), (22, 28)], 23: [(9, 12), (22, 28)], 24: [(9, 12), (23, 27)],
    25: [(9, 12)],
}
POOL = (4, 9, 12, 13)          # x0, y0, x1, y1 (inclusive)
PILLARS = [(17, 8, 19, 9), (23, 5, 25, 6), (24, 9, 25, 10), (14, 18, 16, 19), (23, 18, 25, 19)]
DAIS = []
CHANNEL = (13, 12, 19, 13)


def mask():
    g = [["#"] * W_ for _ in range(H_)]
    for y, spans in SPANS.items():
        for x0, x1 in spans:
            for x in range(x0, x1 + 1):
                g[y][x] = "."
    x0, y0, x1, y1 = POOL
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            g[y][x] = "~"
    x0, y0, x1, y1 = CHANNEL
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            g[y][x] = "~"
    for (x0, y0, x1, y1) in DAIS:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                g[y][x] = "P"
    for (x0, y0, x1, y1) in PILLARS:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                g[y][x] = "#"
    return ["".join(r) for r in g]


EXIT = (10, 25)
SUICUNE = (8, 8)


def fixed_cells():
    x, y = EXIT
    return {(x, y): (0x287, 0, 3), (x - 1, y + 1): (0x2C8, 1, 0), (x, y + 1): (0x2C9, 1, 0), (x + 1, y + 1): (0x2CA, 1, 0)}


def path_cells(rows, a, b, width=1):
    """Shortest 4-connected path a->b over floor cells of the mask, plus `width` cells either side."""
    from collections import deque
    prev = {a: None}
    q = deque([a])
    while q:
        c = q.popleft()
        if c == b:
            break
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (c[0] + dx, c[1] + dy)
            if n not in prev and 0 <= n[1] < len(rows) and 0 <= n[0] < len(rows[0]) and rows[n[1]][n[0]] in ".":
                prev[n] = c
                q.append(n)
    out, c = set(), b
    while c is not None:
        out.add(c)
        for dx in range(-width, width + 1):
            for dy in range(-width, width + 1):
                n = (c[0] + dx, c[1] + dy)
                if 0 <= n[1] < len(rows) and 0 <= n[0] < len(rows[0]) and rows[n[1]][n[0]] == ".":
                    out.add(n)
        c = prev.get(c)
    return out


def build():
    rows = mask()
    fx = fixed_cells()
    hard = {EXIT, SUICUNE, (SUICUNE[0], SUICUNE[1] + 1), (SUICUNE[0], SUICUNE[1] - 1)}
    hard |= path_cells(rows, EXIT, (SUICUNE[0], SUICUNE[1] - 1))
    decor = {}
    for y, r in enumerate(rows):
        for x, ch in enumerate(r):
            nb = [rows[y + dy][x + dx] for dx in (-2, -1, 0, 1, 2) for dy in (-2, -1, 0, 1, 2) if (dx or dy) and 0 <= y + dy < H_ and 0 <= x + dx < W_]
            if ch == "." and nb.count(".") >= 17 and (x * 7 + y * 13 + (x * y) % 5) % 6 == 0 and abs(x - SUICUNE[0]) + abs(y - SUICUNE[1]) > 2:
                decor[(x, y)] = 0x282 if (x + y) % 2 else 0x283
    blocks, ids = design.build(PAIR, rows, LEG, CLASSES, fixed=fx, hard=hard, decor=decor)
    lid = lib.register_layout(NAME, W_, H_, *PAIR, blocks, (0x291,) * 4)
    obj = {"local_id": "LOCALID_MT_SILVER_SUICUNE_GROTTO_SUICUNE", "graphics_id": "OBJ_EVENT_GFX_SUICUNE",
           "x": SUICUNE[0], "y": SUICUNE[1], "elevation": 3, "movement_type": "MOVEMENT_TYPE_FACE_DOWN",
           "movement_range_x": 0, "movement_range_y": 0, "trainer_type": "TRAINER_TYPE_NONE",
           "trainer_sight_or_berry_tree_id": "0", "script": "MtSilver_SuicuneGrotto_EventScript_Suicune", "flag": "0"}
    warp = {"x": EXIT[0], "y": EXIT[1], "elevation": 0, "dest_map": "MAP_MT_SILVER_1F_WATERFALL_ROOM", "dest_warp_id": "7"}
    lib.write_map_json(NAME, lid, "MUS_SEVII_CAVE", "MAPSEC_MT_SILVER", objects=[obj], warps=[warp])
    d = lib.ROOT / "data/maps" / NAME
    (d / "scripts.inc").write_text(
        f"{NAME}_MapScripts::\n\t.byte 0\n\n"
        "@ TODO (later job): Suicune battle + FLAG_HIDE_* release flag. The object's flag is 0 for now.\n"
        f"{NAME}_EventScript_Suicune::\n\tend\n")
    (d / "text.inc").write_text("@ no text yet\n")
    lib.add_to_group(NAME)
    lib.add_includes([NAME])
    return lid


if __name__ == "__main__":
    print("ok", build())
