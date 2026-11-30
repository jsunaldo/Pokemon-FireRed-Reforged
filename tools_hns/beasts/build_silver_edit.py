"""Edit MtSilver_1F_WaterfallRoom: widen Moltres' door platform (behind the pool-1 waterfall, Ascender-only)
east to a second cave mouth that leads to Suicune's grotto; the right-hand bay under it is filled in."""
import sys; sys.path.insert(0, ".")
import lib
from lib import kit
LID = "LAYOUT_MT_SILVER_1F_WATERFALL_ROOM"
REGION = (13, 2, 26, 10)
DOOR = (19, 4)
l, base = lib.baseline_blocks(LID)
W = l["width"]
B = lambda x, y: base[y * W + x]
R = lib.raw
stamp = {}
# cave mouth (copy of Moltres' mouth: 28B 28C 28D / 293 294 295)
for dx in (-1, 0, 1):
    stamp[(DOOR[0] + dx, DOOR[1] - 1)] = B(12 + 1 + dx, 3)
    stamp[(DOOR[0] + dx, DOOR[1])] = B(13 + dx, 4)
# platform widened: floor row y5 x15..21, right edge 2DA at x22; face row y6 x15..21 2E1, 2E2 at x22
for x in range(15, 22):
    stamp[(x, 5)] = B(13, 5)           # 281 platform floor
    stamp[(x, 6)] = B(13, 6)           # 2E1 platform face
stamp[(22, 5)] = B(15, 5)              # 2DA
stamp[(22, 6)] = B(15, 6)              # 2E2
if __name__ == "__main__":
    extra = {B(x, y) & 0x3FF for y in range(1, 10) for x in range(8, 19)}
    l2, out = lib.edit_region(LID, REGION, stamp, extra_ids=extra)
    lib.write_blocks(l2, out)
    diff = [(i % W, i // W) for i in range(len(out)) if out[i] != base[i]]
    print("changed cells:", len(diff))
    xs = [d[0] for d in diff]; ys = [d[1] for d in diff]
    print("bbox", min(xs), min(ys), max(xs), max(ys))
