#!/usr/bin/env python3
"""Art vs collision + seam check.
Usage: check_art_vs_collision.py MapName [MapName ...]      exit 1 if any map has a finding
       check_art_vs_collision.py --tileset [gTileset_HnsJohtoNorthEast]   report-only sweep over every map whose layout uses the tileset
What is checked (per metatile cell of the rendered map, art class taken from the rendered PIXELS, not from the tile id):
  SOLID-LOOKING WALKABLE   art reads rock / tree / water but the cell is walkable (floor, tall grass, door, ice)
  WALKABLE-LOOKING BLOCKED art reads open ground (grass / gravel / sand) but the cell is blocked
  WATER MISMATCH           water art on a non-water cell, or a water cell without water art
  SEAM                     two neighbouring cells whose touching pixel columns/rows put rock directly against open grass or gravel with no
                           outline pixel between them (a cliff face running past its own edge, a face tile with no end cap) AND that
                           neighbour pair never occurs in the original layouts (validate_adjacency corpus).  Seams that the original
                           game's own layouts contain are fine; a new one is a visible break.
Excluded: warp / object / bg-event cells (doors, signs, hidden items), ledge cells, and cells whose art is building / other.
Pixel classes: dgreen (tree foliage), lgreen (grass), brown (rock), sand, water, other (outlines, buildings, roofs)."""
import json, struct, sys
from pathlib import Path
import numpy as np
import crylib as C

WALK = {"floor", "tall", "door", "ice"}
BUILDING_ART = {44, 45, 46, 47, 52, 53, 54, 55, 60, 61, 62, 63, 597, 604, 605, 612}      # primary-tileset building pieces (blue farmhouse roof, Ecruteak gate base): art is not water, collision is a wall
FENCE_LINE = {244, 245}      # the thin vertical fence line tiles: a blocked cell whose art is a 2-px fence line on grass is a fence, not a walkable-looking wall


def pixel_classes(cell):
    """cell: 16x16x3 uint8 -> 16x16 array of class codes: 0 other, 1 dgreen, 2 lgreen, 3 brown, 4 sand, 5 water"""
    c = cell.astype(int); r, g, b = c[..., 0], c[..., 1], c[..., 2]
    out = np.zeros(r.shape, np.int8)
    out[(g > r + 20) & (g < 160)] = 1                                  # tree foliage / dark green
    out[(g > r + 20) & (g >= 160)] = 2                                 # light grass green
    out[(b > r + 40) & (b > g)] = 5
    brown = (r > g) & (g > b) & (r - g >= 22) & (r - g <= 44) & (r - b >= 50) & (r < 215)
    out[brown] = 3
    sand = (r > g) & (g > b) & (r >= 196) & (r - g <= 22) & (g - b >= 40)
    out[sand & ~brown] = 4
    grey = (abs(r - g) < 14) & (abs(g - b) < 14) & (r < 160) & (r > 40)
    out[grey] = 6                                                       # outline pixels (cliff edge lines, building outlines)
    return out


def art_class(pc):
    n = pc.size
    f = lambda k: float((pc == k).sum()) / n
    if f(1) >= 0.30: return "tree"
    if f(5) >= 0.5: return "water"
    if f(3) >= 0.5: return "rock"
    if f(4) >= 0.5: return "sand"
    if f(2) >= 0.5: return "grass"
    return "other"


def seam_score(a, b, horizontal):
    """a is left/top cell, b right/bottom: number of the 16 touching pixel pairs where brown meets lgreen/sand with no outline in between"""
    ea, eb = (a[:, -1], b[:, 0]) if horizontal else (a[-1, :], b[0, :])
    na, nb = (a[:, -2], b[:, 1]) if horizontal else (a[-2, :], b[1, :])      # the next pixel in on each side: an outline there closes the seam
    n = 0
    for p, q, p2, q2 in zip(ea, eb, na, nb):
        if p2 == 6 or q2 == 6 or p == 6 or q == 6: continue
        if (p == 3 and q in (2, 4)) or (q == 3 and p in (2, 4)): n += 1
    return n


def load(name):
    from PIL import Image
    j, l, blocks = C.our_load(name)
    img = C.our_render(name)
    W, H = l["width"], l["height"]
    raw = C.our_steps(name)
    ex = set()
    for k in ("warp_events", "object_events", "bg_events"):
        for e in j.get(k, []): ex.add((e["x"], e["y"]))
    return j, l, blocks, img, W, H, raw, ex


def check(name, seam_threshold=6, with_seams=True):
    j, l, blocks, img, W, H, raw, ex = load(name)
    pcs = [[pixel_classes(img[y * 16:y * 16 + 16, x * 16:x * 16 + 16]) for x in range(W)] for y in range(H)]
    arts = [[art_class(pcs[y][x]) for x in range(W)] for y in range(H)]
    out = []
    for y in range(H):
        for x in range(W):
            if (x, y) in ex: continue
            c, a = raw[y][x], arts[y][x]
            if c in ("door", "ledge"): continue
            if (blocks[y * W + x] & 0x3FF) in BUILDING_ART: continue                       # blue roofs / gate base tiles read as water pixels
            if c == "tall" and a == "tree": continue                     # tall grass foliage is dark green: only rock / water art is wrong on a tall-grass cell
            if a in ("rock", "tree") and c in WALK: out.append((x, y, "SOLID-LOOKING WALKABLE", "art %s, collision %s, tile %d" % (a, c, blocks[y * W + x] & 0x3FF)))
            elif a in ("grass", "sand") and c == "wall" and (blocks[y * W + x] & 0x3FF) not in FENCE_LINE: out.append((x, y, "WALKABLE-LOOKING BLOCKED", "art %s, collision wall, tile %d" % (a, blocks[y * W + x] & 0x3FF)))
            elif a == "water" and c != "water": out.append((x, y, "WATER MISMATCH", "water art on %s cell, tile %d" % (c, blocks[y * W + x] & 0x3FF)))
            elif c == "water" and a != "water": out.append((x, y, "WATER MISMATCH", "water cell without water art (art %s), tile %d" % (a, blocks[y * W + x] & 0x3FF)))
    out += [f + () for f in tree_fragments([v & 0x3FF for v in blocks], W, H)] if with_seams else []
    if with_seams:
        import corpus as K
        L = next(x for x in K.layouts() if x["id"] == l["id"])
        right, down = K.learn(l["id"], L["primary_tileset"], L["secondary_tileset"], _extra(l["id"]))
        ids = [v & 0x3FF for v in blocks]
        out += tree_tops(ids, W, H, down)
        for y in range(H):
            for x in range(W):
                for dx, dy, tab in ((1, 0, right), (0, 1, down)):
                    if x + dx >= W or y + dy >= H: continue
                    a, b = ids[y * W + x], ids[(y + dy) * W + x + dx]
                    if (a, b) in tab: continue
                    if raw[y][x] == "water" or raw[y + dy][x + dx] == "water": continue        # pond rims are brown by design
                    s = seam_score(pcs[y][x], pcs[y + dy][x + dx], dx == 1)
                    if s >= seam_threshold: out.append((x, y, "SEAM", "%s pair %d -> %d never occurs in the original layouts and puts rock against open ground along %d of 16 pixels" % ("right" if dx else "down", a, b, s)))
    return out


LEFT_T = {18, 20, 26, 28, 30, 34, 36}
RIGHT_T = {19, 21, 27, 29, 31, 35, 37}
BODY_T = LEFT_T | RIGHT_T


def tree_fragments(ids, W, H):
    """HnS pine trees are 2 wide and an even number of cells high: left/right halves must pair up, every vertical run must start with a
    top row (26/27) and end with a bottom row (34..37), and the run length must be even.  Returns [(x, y, why)] for broken trees."""
    out = []
    for y in range(H):
        for x in range(W):
            t = ids[y * W + x]
            if t not in BODY_T: continue
            if t in LEFT_T and not (x + 1 < W and ids[y * W + x + 1] in RIGHT_T): out.append((x, y, "TREE FRAGMENT", "left half %d has no right half" % t))
            if t in RIGHT_T and not (x > 0 and ids[y * W + x - 1] in LEFT_T): out.append((x, y, "TREE FRAGMENT", "right half %d has no left half" % t))
            if (y == 0 or ids[(y - 1) * W + x] not in BODY_T):          # run start
                y2 = y
                while y2 < H and ids[y2 * W + x] in BODY_T: y2 += 1
                run = y2 - y
                if t not in (26, 27, 31): out.append((x, y, "TREE FRAGMENT", "tree starts with %d, not a top row" % t))
                if ids[(y2 - 1) * W + x] not in (34, 35, 36, 37): out.append((x, y2 - 1, "TREE FRAGMENT", "tree ends with %d, not a bottom row" % ids[(y2 - 1) * W + x]))
                if run % 2: out.append((x, y, "TREE FRAGMENT", "tree is %d cells high (must be even)" % run))
    return out


# (tile above, tree top tile) pairs that read as TREE TOP CUT but whose tree is complete: these HnS tree tops carry their own crown tip inside the
# top row (sand, cliff face, fence posts, building trim or the map frame sits above them).  Verified at 4x zoom in the Johto routes pass (v3-jroutes):
# each pair was rendered with its neighbours and the crown tip is intact.  Scoped to the exact pair, so a tree top under any OTHER tile still flags.
CROWN_OK_PAIRS = set([
    (40, 19), (40, 35), (41, 18), (41, 20), (41, 34), (120, 27), (180, 26), (181, 27), (419, 30), (420, 31), (477, 27), (477, 31), (485, 30), (493, 31), (496, 31), (504, 30), (516, 30), (517, 27), (558, 27), (572, 26), (573, 27), (589, 27), (625, 27), (629, 31), (741, 27), (768, 20), (769, 21), (770, 20), (771, 21), (772, 20), (773, 19), (782, 26), (782, 30), (783, 27), (783, 31), (832, 28), (833, 29), (834, 28), (835, 29), (838, 30), (959, 27), (959, 29), (1020, 26),  # routes 26-37 batch
    (113, 19), (113, 20), (113, 21), (122, 21), (124, 20), (383, 27), (486, 26), (518, 26), (541, 27), (561, 26), (574, 34), (574, 36), (575, 35), (575, 37), (584, 18), (585, 19), (597, 27), (604, 26), (605, 27), (612, 26), (624, 27), (687, 26), (764, 26), (765, 27), (767, 27), (841, 26), (848, 27),  # routes 38-48 + remaining (4x contact sheets pairsB_*.png)
    # CROWN_OK_PAIRS_END
])


def tree_tops(ids, W, H, down):
    """Crown rule.  The crown tip of an HnS pine is drawn in the cell ABOVE its top row (14/15 over ground, 24/25 over rock, 11/12 ...), so a tree top row
    whose upper neighbour is not such a crown tile reads as a tree sliced flat.  CROWN = every non-tree tile that sits directly above a tree top row
    (26/27/28/29/30/31/20/21) somewhere in the original layouts (validate_adjacency corpus).  Every tree column whose upper neighbour is not a tree tile
    must have a CROWN tile there (map row 0 is exempt)."""
    tops = {20, 21, 26, 27, 28, 29, 30, 31}
    crown = {a for (a, b) in down if b in tops and a not in BODY_T}
    # 715/716: gTileset_HnsCherrygroveCity cherry-tree trunk tiles that carry the forest tree's crown tip in their lower rows
    # (verified at 4x zoom on CherrygroveCity (33..45,21): the pine tip is complete).  Not a cut.
    crown |= {715, 716}
    out = []
    for y in range(1, H):
        for x in range(W):
            t = ids[y * W + x]
            if t not in BODY_T: continue
            a = ids[(y - 1) * W + x]
            if a in BODY_T or a in crown or (a, t) in CROWN_OK_PAIRS: continue
            out.append((x, y, "TREE TOP CUT", "tree top tile %d has tile %d above it; a crown tile (%s ...) is required there" % (t, a, ", ".join(str(c) for c in sorted(crown)[:6]))))
    return out


def _extra(lid):
    if lid != "LAYOUT_ROUTE28": return []
    import validate_adjacency as V
    if not V.OLD28.exists(): return []
    return [(67, 36, [v & 0x3FF for (v,) in struct.iter_unpack("<H", V.OLD28.read_bytes())])]


def main():
    a = sys.argv[1:]
    if a and a[0] == "--tileset":
        ts = a[1] if len(a) > 1 else "gTileset_HnsJohtoNorthEast"
        lay = {x["id"]: x for x in json.loads((C.FR / "data/layouts/layouts.json").read_text())["layouts"] if x.get("id")}
        seen, total = set(), 0
        from collections import Counter
        bykind, bytile, bymap = Counter(), Counter(), {}
        for p in sorted((C.FR / "data/maps").glob("*/map.json")):
            try: m = json.loads(p.read_text())
            except Exception: continue
            lid = m.get("layout")
            if lid not in lay or lay[lid]["primary_tileset"] != ts or lid in seen: continue
            seen.add(lid)
            try: f = check(p.parent.name, with_seams=False)
            except Exception as e: print("%s: skipped (%s)" % (p.parent.name, e)); continue
            total += len(f)
            for x, y, k, d in f:
                bykind[k] += 1; bytile[(k, d.split("tile ")[-1].split(" ")[0], d.split(",")[0])] += 1
            bymap[p.parent.name] = Counter(k for x, y, k, d in f)
            print("%-34s %3d findings" % (p.parent.name, len(f)))
            for x, y, k, d in f[:12]: print("    (%d,%d) %s: %s" % (x, y, k, d))
            if len(f) > 12: print("    ... %d more" % (len(f) - 12))
        print("layouts %d, findings %d (report only)" % (len(seen), total))
        print("by kind: %s" % dict(bykind))
        print("most common (kind, tile id, art/collision):")
        for (k, t, ac), n in bytile.most_common(25): print("  %5d  %-24s tile %-4s %s" % (n, k, t, ac))
        return 0
    bad = 0
    for name in a:
        f = check(name)
        for x, y, k, d in f: print("%s (%d,%d) %s: %s" % (name, x, y, k, d))
        print("%s: %d finding(s)" % (name, len(f)))
        bad += len(f)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
