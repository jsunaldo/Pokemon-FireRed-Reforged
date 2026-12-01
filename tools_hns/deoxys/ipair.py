"""ipair.py - a tilesolve.Pair whose window set only holds windows lying fully INSIDE a vanilla layout
(no border padding). map_lint accepts padded windows too, but a padded window is a vanilla map's edge
against its border, not a drawn seam: e.g. a mountain simply stopping against sea. Solving with interior
windows only means every rock-to-void edge uses a real drawn shoreline/cliff piece. The result still
passes map_lint, whose set is a superset."""
from collections import defaultdict
import tilesolve as T
import kit


def interior_pair(pair, keep_pad_ids=()):
    P = T.Pair(pair)
    S = set()
    cnt = defaultdict(int)
    for l in kit.vanilla_layouts().values():
        if l.primary != pair[0] or not l.W or not l.H:
            continue
        own = l.secondary == pair[1]
        a = l.ids(pad=0)
        for y in range(l.H - 1):
            for x in range(l.W - 1):
                w = (int(a[y, x]), int(a[y, x + 1]), int(a[y + 1, x]), int(a[y + 1, x + 1]))
                if own or max(w) < 640:
                    S.add(w)
                    cnt[w] += 1
    # the all-void window (needed for the open sky around the rock) and any explicitly allowed pad windows
    for v in keep_pad_ids:
        S.add((v, v, v, v))
    P.S = S
    P.idx = [defaultdict(list) for _ in range(4)]
    for t in S:
        for i in range(4):
            P.idx[i][t[i]].append(t)
    P.C.count = cnt
    return P
