"""sb_mask.py - the authored picture for Suicune's basin (class mask + fixed vanilla pieces). See sb.py.

Concept: a hidden forest lake at the foot of Mt Silver's south cliff. The cave mouth opens in the cliff face
between two belts of trees that grow along the cliff foot; straight out of the cave a narrow grassy point runs
south into the lake, and Suicune stands at its tip facing the cave. Meadows with tall grass ring the rest of
the lake (west, south, east); tree walls close the basin.

Classes: T tree (2x2 blocks on the tree grid), . grass, , tall grass, ~ water, R rock plateau, u cliff top
(07C), c cliff face (079), J junction (solver picks rock / tree / grass pieces), F flexible (water / grass /
tree), s sand."""
W, H = 44, 36
g = [["." for _ in range(W)] for _ in range(H)]
FIX = {}


def rect(ch, x0, y0, x1, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            g[y][x] = ch


def trees(x0, y0, x1, y1):
    """tree blocks; on the 2x2 tree grid (even x0/y0, odd x1/y1) so they join the 1C 1D 14 15 border."""
    assert x0 % 2 == 0 and y0 % 2 == 0 and x1 % 2 == 1 and y1 % 2 == 1, (x0, y0, x1, y1)
    rect("T", x0, y0, x1, y1)


def fix(x, y, mid, ch="."):
    FIX[(x, y)] = mid
    g[y][x] = ch


# --- the cliff: Mt Silver's flank, face row 7 ---
rect("R", 0, 0, W - 1, 6)
# (no terrace rims: with tree walls at both map edges a 07C rim can only stop in plain 071, a stub vanilla
#  never draws mid-plateau; the flank stays one plain 071 mass like Route 42's)
rect("c", 0, 7, W - 1, 7)
DOOR = (23, 7)

# --- trees: walls, and two belts along the cliff foot (their 018/019 tops sit on the face, Mt Silver Outside) ---
trees(0, 0, 3, 35)          # west wall (climbs to the top edge beside the cliff)
trees(38, 0, 43, 35)        # east wall
trees(0, 30, 43, 35)        # south wall
trees(14, 8, 21, 9)         # west belt (bottoms 022 025 .. 023 over the west arm's shore)
trees(24, 8, 35, 9)         # east belt
for x in list(range(14, 22)) + list(range(24, 36)):
    g[7][x] = "T"
rect("J", 4, 0, 7, 8)       # where the cliff meets the forest walls: solver picks the vanilla rock/tree joins
rect("J", 34, 0, 37, 8)
rect("F", 10, 8, 13, 13)    # the west belt's end over the west arm's corner: solver picks tree / grass pieces
rect("F", 36, 8, 37, 11)    # the east belt's end beside the north-east corner
# (no lone tree)
#trees(4, 22, 5, 25)
trees(36, 10, 37, 21)        # the east wall runs down the east shore (Lake of Rage 12C | 01A)

# --- the lake: two arms either side of the point, then the open lake. The west shore steps outward going
#     south (122 corners); the east shore runs straight down beside the east meadow (a 12C column that starts
#     at a lip can never end in the 12C 001 / 133 000 corner, so the east side takes no inward steps) ---
LAKE = {}
WEST = {10: 14, 11: 14, 12: 14, 13: 14, 14: 11, 15: 11, 16: 11, 17: 11}
for y in range(10, 25):
    x0 = WEST.get(y, 8)
    LAKE[y] = [(x0, 21), (24, 35)] if y < 15 else [(x0, 35)]
for y, runs in LAKE.items():
    for (a, b) in runs:
        rect("~", a, y, b, y)

# a small tree islet in the open water (Lake of Rage 308 309 / 310 311) and a couple of floating logs (30A)
for (ix, iy) in [(31, 17), (16, 19), (26, 13)]:
    for (dx, dy, m) in [(0, 0, 0x308), (1, 0, 0x309), (0, 1, 0x310), (1, 1, 0x311)]:
        fix(ix + dx, iy + dy, m, "~")

for (lx, ly) in [(32, 19), (16, 21)]:
    fix(lx, ly, 0x30A, "~")

# --- the point: cave mouth over it (079 0A9 / 00D 00D, 0A9 018 / 00D 01A), corners 023 00D / 124 00D and
#     00D 022 / 00D 122, tall grass edges (12C 00D and 00D 12A columns); Suicune at the tip facing the cave ---
fix(21, 10, 0x124, "~"); fix(24, 10, 0x122, "~")
fix(22, 8, 0x00D, ","); fix(23, 8, 0x00D, ","); fix(22, 9, 0x00D, ","); fix(23, 9, 0x00D, ",")
fix(14, 10, 0x122, "~")
rect(",", 23, 10, 23, 14)
fix(21, 15, 0x130, "~"); fix(24, 15, 0x131, "~")
SUICUNE = (22, 14)

USE_FLEX = False
# flexible Lake-of-Rage shoreline along the east and south shores: the solver may bend them with trees
FLEX = set()
for y in range(12, 29):
    for x in range(31, 38):
        FLEX.add((x, y))
for y in range(22, 29):
    for x in range(8, 38):
        FLEX.add((x, y))

# --- tall grass ---
for (x0, y0, x1, y1) in [(5, 10, 9, 14), (4, 21, 7, 25), (14, 27, 20, 28), (27, 27, 33, 28), (36, 13, 37, 20)]:
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if g[y][x] == "." and (x, y) not in FIX:
                g[y][x] = ","

# a tree's top overhang needs plain grass above every tree top
for y in range(1, H):
    for x in range(W):
        if g[y][x] == "T" and g[y - 1][x] == "," and (x, y - 1) not in FIX:
            g[y - 1][x] = "."

MASK = ["".join(r) for r in g]
EVENTS = {"door": DOOR, "suicune": SUICUNE, "fixed": {**FIX, DOOR: 0x0A9}, "flex": sorted(FLEX) if USE_FLEX else [],
          "hard": [SUICUNE, (22, 13), (22, 12), (22, 11), (22, 10)], "suicune_facing": "MOVEMENT_TYPE_FACE_UP",
          # decoration pass: tall grass / flower beds grown into the finished tiling (x0, y0, x1, y1, id)
          "decor": [(4, 15, 7, 23, 0x00D), (5, 10, 8, 13, 0x00D), (13, 27, 18, 28, 0x00D), (27, 27, 32, 28, 0x00D),
                    (33, 27, 37, 28, 0x00D), (36, 20, 37, 22, 0x00D), (22, 26, 24, 27, 0x004), (9, 26, 10, 27, 0x004),
                    (35, 28, 37, 28, 0x004)]}

if __name__ == "__main__":
    print("\n".join(f"{i:2} {r}" for i, r in enumerate(MASK)))
