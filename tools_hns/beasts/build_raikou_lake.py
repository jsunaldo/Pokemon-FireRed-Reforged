"""Raikou move: cave mouth on Lake of Rage's north shore (replaces two trees of the shore strip) + Route 43 mound removal.
Run from tools_hns/beasts. Idempotent: re-derives from the git HEAD blobs of the two layouts."""
import sys; sys.path.insert(0, ".")
import json, struct, subprocess
import lib, tilesolve as T
R = lib.raw
ROOT = lib.ROOT
LAKE_DOOR = (40, 1)       # cave mouth, Lake of Rage north shore strip (x 36-43, y 0-2)


def head_blocks(layout_id):
    lj = json.loads((ROOT / "data/layouts/layouts.json").read_text())
    l = [x for x in lj["layouts"] if x and x["id"] == layout_id][0]
    b = subprocess.check_output(["git", "-C", str(ROOT), "show", "HEAD:" + l["blockdata_filepath"]])
    n = l["width"] * l["height"]
    return l, list(struct.unpack(f"<{n}H", b[:n * 2]))


def bad_windows(l, blocks, box):
    P = T.Pair((l["primary_tileset"], l["secondary_tileset"]))
    W, H = l["width"], l["height"]
    bd = lib.read_border(l)
    g = lambda x, y: (blocks[y * W + x] & 0x3FF) if 0 <= x < W and 0 <= y < H else bd[(y % 2) * 2 + (x % 2)]
    x0, y0, x1, y1 = box
    return [(x, y, [hex(g(x + dx, y + dy)) for dy in (0, 1) for dx in (0, 1)]) for y in range(y0 - 1, y1 + 1) for x in range(x0 - 1, x1 + 1)
            if tuple(g(x + dx, y + dy) for dy in (0, 1) for dx in (0, 1)) not in P.S]


def lake():
    l, b = head_blocks("LAYOUT_LAKE_OF_RAGE")
    W = l["width"]
    # Silver-Mountain-side style mound (068 069 069 06a / 078 079 0a9 07a) replacing two trees of the tree row; the 008/009 ground row below is untouched
    top = [0x68, 0x69, 0x69, 0x6A]
    bot = [0x78, 0x79, 0x0A9, 0x7A]
    for i in range(4):
        b[0 * W + 38 + i] = R(top[i], 1, 0)
        b[1 * W + 38 + i] = R(bot[i], 1, 0) if bot[i] != 0xA9 else R(0xA9, 0, 3)
    for (x, y) in ((38, 44), (39, 44), (43, 3), (43, 4)):       # right halves of 2-wide trees that were walkable (check_world check 18)
        v = b[y * W + x]
        b[y * W + x] = (v & ~0xC00) | (1 << 10)
    return l, b


def route43():
    l, b = head_blocks("LAYOUT_ROUTE43")
    W = l["width"]
    for y in (38, 39):                    # the old mound (x 5-9, y 38-39) back to plain ground (same 000/001 + 008/009 rows as around it)
        for x in range(5, 10):
            b[y * W + x] = R((0x000 if y % 2 == 0 else 0x008) + (x % 2), 0, 3)
    # seam repair so every 2x2 window stays a vanilla window (found by exhaustive search over ground/shrub variants)
    for (x, y), v in zip(((4, 39), (5, 39), (5, 38), (6, 38), (4, 38), (5, 37), (6, 39), (6, 37)), (5, 5, 1, 8, 0, 9, 8, 8)):
        b[y * W + x] = R(v, 1, 0) if v == 5 else R(v, 0, 3)
    return l, b


if __name__ == "__main__":
    l, b = lake()
    print("lake bad windows:", bad_windows(l, b, (35, 0, 45, 3)))
    lib.write_blocks(l, b)
    l, b = head_blocks("LAYOUT_LAKE_OF_RAGE_LOW_TIDE")        # unused variant map (nothing warps/connects to it); same tree-half fixes
    for (x, y) in ((38, 44), (39, 44)):
        b[y * l["width"] + x] = (b[y * l["width"] + x] & ~0xC00) | (1 << 10)
    lib.write_blocks(l, b)
    l, b = route43()
    print("route43 bad windows:", bad_windows(l, b, (2, 36, 12, 42)))
    lib.write_blocks(l, b)
