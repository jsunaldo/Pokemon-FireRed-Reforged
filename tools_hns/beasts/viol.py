"""viol.py: count / list 2x2 windows not in the corpus for a block array (same rule as map_lint 'tile')."""
import sys; sys.path.insert(0, ".")
import lib, tilesolve as T, kit
def windows(pair, W, H, blocks, border, bw=2, bh=2, region=None):
    P = T.Pair(pair) if not isinstance(pair, T.Pair) else pair
    def mid(x, y):
        if 0 <= x < W and 0 <= y < H: return blocks[y*W+x] & 0x3FF
        return border[(y % bh)*bw + (x % bw)]
    out = []
    for y in range(-2, H+1):
        for x in range(-2, W+1):
            if region and not (region[0]-1 <= x <= region[2] and region[1]-1 <= y <= region[3]): continue
            w = (mid(x,y), mid(x+1,y), mid(x,y+1), mid(x+1,y+1))
            if w not in P.S: out.append((x, y, [f"{v:03X}" for v in w]))
    return out
