"""softfit.py - greedy window-violation minimiser for small edits when the exact solver has no solution.
Used ONLY for the Mt Silver entrance edit; leftovers are reported as allowlist requests."""
import sys; sys.path.insert(0, ".")
import lib, tilesolve as T


def softfit(layout_id, region, stamp, cand_ids, rounds=6):
    l, base = lib.baseline_blocks(layout_id)
    W, H = l["width"], l["height"]
    pair = (l["primary_tileset"], l["secondary_tileset"])
    P = T.Pair(pair)
    border = lib.read_border(l)
    ids = {(i % W, i // W): base[i] & 0x3FF for i in range(len(base))}
    attrs = {(i % W, i // W): ((base[i] >> 10) & 3, base[i] >> 12) for i in range(len(base))}
    for (x, y), r in stamp.items():
        ids[(x, y)] = r & 0x3FF
        attrs[(x, y)] = ((r >> 10) & 3, r >> 12)
    def mid(x, y):
        if (x, y) in ids:
            return ids[(x, y)]
        return border[(y % 2) * 2 + (x % 2)]
    def bad(x, y):
        w = (mid(x, y), mid(x + 1, y), mid(x, y + 1), mid(x + 1, y + 1))
        return 0 if w in P.S else 1
    def local(x, y):
        return sum(bad(x + dx, y + dy) for dx in (-1, 0) for dy in (-1, 0))
    x0, y0, x1, y1 = region
    free = [(x, y) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) if (x, y) not in stamp]
    for _ in range(rounds):
        improved = False
        for (x, y) in free:
            cur = ids[(x, y)]
            best, bs = cur, local(x, y)
            for c in cand_ids:
                if c == cur:
                    continue
                ids[(x, y)] = c
                s = local(x, y)
                if s < bs:
                    best, bs = c, s
            ids[(x, y)] = best
            if best != cur:
                improved = True
        if not improved:
            break
    out = list(base)
    changed = []
    for (x, y) in list(stamp) + free:
        i = y * W + x
        if (x, y) in stamp:
            out[i] = stamp[(x, y)]
        elif ids[(x, y)] != (base[i] & 0x3FF):
            mid_ = ids[(x, y)]
            # attrs: same-id cell elsewhere in the map, else most common vanilla
            col_el = None
            for b in base:
                if b & 0x3FF == mid_:
                    col_el = ((b >> 10) & 3, b >> 12); break
            col_el = col_el or P.block(mid_)[1:]
            out[i] = lib.raw(mid_, *col_el)
        if out[i] != base[i]:
            changed.append((x, y))
    viol = [(x, y) for y in range(y0 - 1, y1 + 2) for x in range(x0 - 1, x1 + 2) if bad(x, y)]
    return l, out, changed, viol
