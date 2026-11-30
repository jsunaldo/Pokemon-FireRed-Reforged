"""sb_mask.py - the authored picture for Suicune's basin (class mask + fixed vanilla pieces). See sb.py.

Concept: a hidden forest lake at the foot of Mt Silver's south cliff. The cave mouth opens in the cliff face;
a belt of trees grows along the cliff foot east of it, and straight out of the cave a short grassy point runs
south into the lake. Across the water, on a grassy rise pushing up from the far (south) shore, Suicune stands
facing back toward the cave. To reach it the player walks round the west shore (open cliff foot, west meadow,
south meadow) or surfs/rafts across. Tree walls close the basin.

Classes: T tree (2x2 blocks on the tree grid), . grass, , tall grass, ~ water, R rock plateau, u cliff top
(07C), c cliff face (079), J junction (solver picks rock / tree / grass pieces), F flexible (water / grass /
tree), s sand."""
W, H = 45, 36     # odd width: the border's 01D column then sits right of the map, as on the left side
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


# --- the cliff: Mt Silver's flank across the whole top of the map, face row 7. The forest walls start at the
#     cliff foot with their 018/019 tops on the face (Mt Silver Outside), so no tree ever meets the bare
#     plateau and every tree is whole ---
rect("R", 0, 0, W - 1, 6)
rect("c", 0, 7, W - 1, 7)
DOOR = (23, 7)
trees(0, 8, 3, 35)          # west wall
rect("T", 38, 8, 44, 35)    # east wall (x 44 is a left half; the border's 01D completes it off-map)
trees(36, 10, 37, 21)       #   ... runs down the lake's east shore (Lake of Rage 12C | 01A), opening to a meadow at the SE corner
rect("T", 0, 30, 44, 35)    # south wall
# the cliff foot is an open grassy shore the whole way: from the cave mouth the path runs west along it
for x in list(range(0, 4)) + list(range(38, 45)):
    g[7][x] = "T"

# --- the lake: one sheet of water below the cliff-foot shore, split from the south by Suicune's grassy spit,
#     which runs up from the south meadow to the middle of the lake (tip at row 18), straight across from the
#     cave mouth; north of the tip the two arms join into one open lake. Arriving, the player looks across that channel at Suicune on the spit's tip ---
WEST = {10: 12, 11: 12, 12: 12, 13: 12, 14: 12, 15: 12, 16: 12, 17: 12}
for y in range(10, 25):
    rect("~", WEST.get(y, 8), y, 35, y)
SPIT = (20, 18, 27, 24)     # x0, y0, x1, y1: land
rect(".", *SPIT)
# the spit's flanks are wooded: vanilla only closes a 12C / 12A shore column against a spit through tree pieces
# (12C 00B / 12C 01A ... 022 001 / 133 000 on the west, 133 12A / 00F 12A ... 01B 12A / 023 133 on the east),
# so the solver may put whole trees (K: tree / grass) down both flanks
rect("K", 20, 19, 21, 25)
rect("K", 26, 19, 27, 25)   # (an unbroken tree line to the shore would have to run on through the meadow to the
                            #  south wall, cutting the SE meadow off; vanilla ends it 023 / 005 as Mt Silver Outside does)
# the tip row over each flank may be a tree lip (2E3 2E4) so a flank tree can start right at the tip
for _x in (20, 21, 26, 27):
    g[SPIT[1]][_x] = "L"

# small tree islets in the open water (Lake of Rage 308 309 / 310 311) with a log washed up under two of them
for (ix, iy) in [(31, 18), (14, 19), (32, 11)]:
    for (dx, dy, m) in [(0, 0, 0x308), (1, 0, 0x309), (0, 1, 0x310), (1, 1, 0x311)]:
        fix(ix + dx, iy + dy, m, "~")
for (lx, ly) in [(32, 20), (14, 21)]:
    fix(lx, ly, 0x30A, "~")

SUICUNE = (23, 18)          # tip of the (shortened) spit, facing north across the open lake to the cave mouth (23, 7)

USE_FLEX = False
FLEX = set()

# --- tall grass ---
for (x0, y0, x1, y1) in [(5, 11, 9, 15), (4, 21, 7, 25), (14, 27, 18, 28), (28, 27, 33, 28), (36, 23, 37, 26)]:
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
          "hard": [SUICUNE], "suicune_facing": "MOVEMENT_TYPE_FACE_UP",
          # hidden items (x, y, item, flag)
          "hidden": [(24, 21, "ITEM_MYSTIC_WATER", "FLAG_JHID_MTSILVER_SUICUNEGROTTO_01"),
                     (35, 28, "ITEM_BIG_PEARL", "FLAG_JHID_MTSILVER_SUICUNEGROTTO_02")],
          # decoration pass: tall grass / flower beds grown into the finished tiling (x0, y0, x1, y1, id)
          "decor": [(4, 15, 7, 23, 0x00D), (5, 11, 8, 14, 0x00D), (13, 27, 18, 28, 0x00D), (28, 27, 33, 28, 0x00D),
                    (22, 22, 23, 22, 0x004), (24, 23, 25, 23, 0x004), (9, 26, 10, 27, 0x004),
                    (33, 26, 34, 26, 0x004)]}

if __name__ == "__main__":
    print("\n".join(f"{i:2} {r}" for i, r in enumerate(MASK)))
