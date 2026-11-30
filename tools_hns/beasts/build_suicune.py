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


SPANS = {   # y: [(x0, x1), ...] floor spans (inclusive); '~' = pool, '#' = pillar carve-outs below
    3: [(10, 21)], 4: [(8, 23)], 5: [(6, 25)], 6: [(5, 26)], 7: [(4, 26)], 8: [(4, 26)], 9: [(4, 26)],
    10: [(4, 26)], 11: [(4, 26)], 12: [(4, 26)], 13: [(4, 26)],
    14: [(22, 26)], 15: [(22, 26)], 16: [(22, 26)],
    17: [(9, 26)], 18: [(9, 26)], 19: [(9, 26)],
    20: [(9, 12), (21, 26)], 21: [(9, 12), (21, 26)], 22: [(9, 12), (21, 26)], 23: [(9, 12), (22, 25)],
    24: [(9, 12)], 25: [(9, 12)],
}
POOL = (4, 9, 12, 13)          # x0, y0, x1, y1 (inclusive)
PILLARS = [(17, 8, 19, 9), (22, 11, 23, 12), (14, 18, 15, 18)]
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


if __name__ == "__main__":
    rows = mask()
    fx = fixed_cells()
    hard = set()
    for (x, y) in [EXIT, SUICUNE, (SUICUNE[0], SUICUNE[1] + 1), (SUICUNE[0], SUICUNE[1] - 1)]:
        hard.add((x, y))
    blocks, ids = design.build(PAIR, rows, LEG, CLASSES, fixed=fx, hard=hard)
    lid = lib.register_layout(NAME, W_, H_, *PAIR, blocks, (0x291,) * 4)
    lib.write_map_json(NAME, lid, "MUS_SEVII_CAVE", "MAPSEC_MT_SILVER")
    lib.add_to_group(NAME)
    print("ok", lid)
