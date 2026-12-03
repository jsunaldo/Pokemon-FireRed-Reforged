#!/usr/bin/env python3
"""Wall solver: given a floor mask, assign wall/void metatile ids so that EVERY 2x2 window (border padded) exists in the vanilla
Secret Base corpus (sbase_corpus).  Exact match only - no closest-fit.  Fixed cells: '.'=floor 20A, 'X'=exit mat 204, 'P'=PC 220,
'T'=trainer spot 20E, 's'=scenery 214; '_' = solver chooses (wall / void).  Decorations are NOT placed here (they sit on floor)."""
import sys, random
from collections import defaultdict
sys.setrecursionlimit(10000)
import sbase_corpus as C

FIXED = {".": 0x20A, "X": 0x204, "P": 0x220, "T": 0x20E, "s": 0x214}
OUT = 0x210


def solve(mask, sec="gTileset_SecretBaseBlueCave", seed=0, limit=2000000):
    W, H = len(mask[0]), len(mask)
    wins = C.corpus_windows(sec)
    nxt = defaultdict(set)      # (TL,TR,BL) -> {BR}
    for tl, tr, bl, br in wins:
        nxt[(tl, tr, bl)].add(br)
    ids = sorted({i for w in wins for i in w})
    fixedvals = set(FIXED.values())
    dom = [i for i in ids if i not in fixedvals]
    P = C.PAD
    G = {}
    for y in range(-P, H + P):
        for x in range(-P, W + P):
            if 0 <= x < W and 0 <= y < H:
                ch = mask[y][x]
                G[(x, y)] = FIXED.get(ch)       # None = variable
            else:
                G[(x, y)] = OUT
    order = [(x, y) for y in range(-P, H + P) for x in range(-P, W + P)]
    rnd = random.Random(seed)
    cnt = [0]
    best = [(-1, None)]

    def ok_at(x, y):
        # window with BR at (x,y)
        a, b, c, d = G.get((x - 1, y - 1)), G.get((x, y - 1)), G.get((x - 1, y)), G.get((x, y))
        if None in (a, b, c, d):
            return True
        return d in nxt.get((a, b, c), ())

    def rec(k):
        if k == len(order):
            return True
        cnt[0] += 1
        if cnt[0] > limit:
            return False
        x, y = order[k]
        if G[(x, y)] is not None:
            if not ok_at(x, y):
                return False
            return rec(k + 1)
        a, b, c = G.get((x - 1, y - 1)), G.get((x, y - 1)), G.get((x - 1, y))
        cand = list(nxt.get((a, b, c), ())) if None not in (a, b, c) else list(dom)
        cand = [v for v in cand if v in dom]
        rnd.shuffle(cand)
        if k > best[0][0]:
            best[0] = (k, (x, y))
        for v in cand:
            G[(x, y)] = v
            if ok_at(x, y) and rec(k + 1):
                return True
        G[(x, y)] = None
        return False

    # forward check of windows touching fixed cells to the right/below is implicit in ok_at once all four are known
    if rec(0):
        return [[G[(x, y)] for x in range(W)] for y in range(H)]
    return None, best[0], cnt[0]


if __name__ == "__main__":
    m = [l.rstrip("\n") for l in open(sys.argv[1])]
    r = solve(m)
    if isinstance(r, list):
        for row in r:
            print(" ".join("%03X" % v for v in row))
    else:
        print("FAIL", r)
