"""gsolve.py - exact-seam solve with a GROWING free region (arc-consistency DFS, tilesolve.solve).
Each cell starts limited to its class domain; when the vanilla windows wipe out, the cells of the wiped window
(radius 1) are widened to the `expand` vocabulary and the solve retried. The rule (every 2x2 window occurs in
vanilla) is never relaxed; only the local picture bends to what the tileset can draw."""
import sys, random
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import lib
from lib import T


def solve(P, W, H, cls_at, classes, expand, fixed, hard, border, prefer=None, rounds=400, seed=0, log=print, max_nodes=6000):
    own = {c: set(classes[cls_at[c]]["domain"]) for c in cls_at}
    extra = {c: set() for c in cls_at}
    expand = set(expand)
    rnd = random.Random(seed)
    for it in range(rounds):
        dom = {c: sorted(own[c] | extra[c]) for c in cls_at}
        for c, (mid, col, el) in fixed.items():
            dom[c] = [mid]
        def pref(c, v):
            if prefer and (c, v) in prefer:
                return 3
            return 1 if v in own[c] else 0
        try:
            ids = T.solve(P, W, H, dom, border=border, pref=pref, seed=0, max_nodes=max_nodes, log=lambda *a: None)
            log(f"gsolve: solved after {it} widenings, {sum(1 for c in extra if extra[c])} cells widened")
            return ids, own, extra
        except T.Fail as e:
            cells = list(e.cells) if e.cells else []
            log(f'  round {it}: wipe at {cells[:1]} widened so far {sum(1 for c in extra if extra[c])}')
            if not cells:
                # search exhausted/limit: widen a random band of boundary cells
                cand = [c for c in cls_at if c not in hard and not expand <= (own[c] | extra[c])
                        and any(cls_at.get((c[0] + a, c[1] + b)) != cls_at[c] for a in (-1, 0, 1) for b in (-1, 0, 1))]
                rnd.shuffle(cand)
                for c in cand[:25]:
                    extra[c] |= expand
                continue
            grew = False
            for rad in (1, 2, 3, 4, 6, 8):
                for (cx, cy) in cells:
                    for a in range(-rad, rad + 1):
                        for b in range(-rad, rad + 1):
                            c = (cx + a, cy + b)
                            if c in extra and c not in fixed and (c not in hard or rad >= 4) and not expand <= (own[c] | extra[c]):
                                extra[c] |= expand; grew = True
                if grew:
                    break
            if not grew:
                log("gsolve: wiped window cannot be widened", cells)
                raise
    raise T.Fail("gsolve: rounds exhausted")
