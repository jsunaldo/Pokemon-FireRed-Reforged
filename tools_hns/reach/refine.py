"""refine.py - choose, for each cell this port opened, the existing block (any raw block of the map's own baseline layout) whose 2x2 windows
all have precedent (baseline windows of this map + every other layout on the same tileset pair).  Coordinate descent over the edited cells."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lint_tiles as LT
kit = LT.kit
from reachlib import read_blocks, write_blocks, load_map

def refine(mapname, cells, ref, floor_beh=None, passes=4, log=print):
    l, blocks = read_blocks(mapname)
    W = l["width"]
    mj = load_map(mapname); lid = mj["layout"]
    cur = kit.current_layout(lid); base = LT.baseline_layout(mapname, ref)
    prec = set(LT.windows(base))
    for k, lay in kit.vanilla_layouts().items():
        if lay.pair == cur.pair and not k.endswith(lid) and lay.W:
            prec |= LT.windows(lay)
    pair = cur.pair
    def beh(raw): return kit.behavior(pair, raw & 0x3FF) or 0
    cands = sorted({r for r in base.blocks if not ((r >> 10) & 3) and beh(r) in (0,) and (r >> 12) in (3,)})
    def get(x, y):
        if 0 <= x < cur.W and 0 <= y < cur.H: return blocks[y * W + x] & 0x3FF
        return cur.mid(x, y)
    def bad_at(x, y):
        n = 0
        for wy in (y - 1, y):
            for wx in (x - 1, x):
                if (get(wx, wy), get(wx + 1, wy), get(wx, wy + 1), get(wx + 1, wy + 1)) not in prec: n += 1
        return n
    for p in range(passes):
        changed = False
        for (x, y) in cells:
            best = None
            keep = blocks[y * W + x]
            for c in cands:
                blocks[y * W + x] = c
                score = bad_at(x, y) + sum(bad_at(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))) * 0 
                # windows touching neighbours that are also edited cells matter too:
                score = sum(bad_at(x + dx, y + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1))
                if best is None or score < best[0]: best = (score, c)
            blocks[y * W + x] = best[1]
            if best[1] != keep: changed = True
        if not changed: break
    write_blocks(l, blocks)
    left = 0
    for (x, y) in cells: left += bad_at(x, y)
    log("  %s: refined %d cells, %d windows without precedent remain around them" % (mapname, len(cells), left))
