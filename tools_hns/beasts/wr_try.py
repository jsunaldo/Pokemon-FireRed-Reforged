"""wr_try.py - try second-door placements on Moltres' platform (WaterfallRoom) and count non-vanilla windows."""
import sys; sys.path.insert(0, ".")
import lib, softfit
LID = "LAYOUT_MT_SILVER_1F_WATERFALL_ROOM"
l, base = lib.baseline_blocks(LID)
W = l["width"]
B = lambda x, y: base[y * W + x]


def variant(dx, lo, hi):
    """door at (dx,4); platform floor/face spans lo..hi (existing alcove is 11..15)."""
    stamp = {}
    for k in (-1, 0, 1):
        stamp[(dx + k, 3)] = B(13 + k, 3)
        stamp[(dx + k, 4)] = B(13 + k, 4)
    for x in range(lo, hi + 1):
        stamp[(x, 5)] = B(13, 5)
        stamp[(x, 6)] = B(13, 6)
    stamp[(lo, 5)] = B(11, 5); stamp[(lo, 6)] = B(11, 6)
    stamp[(hi, 5)] = B(15, 5); stamp[(hi, 6)] = B(15, 6)
    return stamp


if __name__ == "__main__":
    cand = sorted({B(x, y) & 0x3FF for y in range(0, 14) for x in range(5, 28)})
    res = []
    for dx in range(7, 22):
        if abs(dx - 13) < 3:
            continue
        for lo in range(min(dx - 1, 11), 12):
            for hi in range(max(dx + 1, 15), max(dx + 1, 15) + 2):
                if lo > 11 or hi < 15:
                    continue
                st = variant(dx, lo, hi)
                reg = (min(lo, dx - 1) - 2, 1, max(hi, dx + 1) + 2, 9)
                l2, out, ch, viol = softfit.softfit(LID, reg, st, cand)
                res.append((len(viol), dx, lo, hi))
    res.sort()
    for r in res[:12]:
        print(r)
