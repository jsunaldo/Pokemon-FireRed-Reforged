"""tree_check.py - flag incomplete trees (half trees) in outdoor maps, using rules learned from vanilla.

A tree on the HnS outdoor tilesets is a multi-metatile object: two metatiles wide and three rows tall
(tip row, canopy row, trunk row; in a forest the rows overlap as 01C 01D / 014 015). The lint's 2x2-window
check cannot see a tree that is cut in half, because every single 2x2 window of a cut tree can still occur
somewhere in vanilla (e.g. a forest edge against a cliff). This check works per metatile instead:

  1. Tree parts are LEARNED per primary tileset from the graphics: the forest border block
     (the most common 4-distinct-id layout border on that tileset, 01C 01D / 014 015) gives the tree's
     8x8 tiles; tiles that also occur in the plain ground metatiles are dropped; every metatile that
     contains >= 2 of the remaining tree tiles is a tree part (tips over grass / sand / cliff, canopies,
     trunks, forest fill, lake islets ...).
  2. Partner rules are LEARNED from every vanilla layout (upstream + the v3 HnS ports, see kit.vanilla_layouts)
     in the same pool (all HnS outdoor primaries together, keyed by metatile content since they share their tree
     metatiles; any other primary on its own): for each tree part t and each
     direction d, how often the in-map neighbour is a tree part, and which ids occur there.
  3. A cell is flagged when
       missing : t's neighbour in direction d is NOT a tree part, but in vanilla t has a tree-part neighbour
                 in that direction >= 97% of the time (n >= 4) - a canopy without its other half, a tip
                 without its canopy, a trunk without its canopy ...
       mismatch: the neighbour is a tree part, but that exact pair never occurs in vanilla in that direction
                 (two halves of different trees glued together).
     A neighbour off the map edge is fine when the layout's border block is itself tree (the tree continues
     off-map the way vanilla borders do); otherwise it is flagged as missing too.
  4. A hit on a cell whose tile and neighbour are unchanged from the map's own vanilla layout is original art
     (vanilla draws some rare joins); it is counted but not listed. Bare trunks (022 023), which share no 8x8
     tile with the forest block, are learned as tree parts from vanilla too: blocked >= 95% and directly under
     or over a tree part >= 97% of the time.
  Builders can call tree_safe_windows(P) to drop every 2x2 window with a broken tree pair from the solver.

    python3 tree_check.py MAP [MAP ...]          # report hits
    python3 tree_check.py --johto                # every Johto outdoor town/route map on this branch
    python3 tree_check.py --report OUT.md MAPS.. # also write a markdown report
"""
import json
import struct
import sys
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "lint" / "crown_v2"))
import kit  # noqa: E402
import render_maps as R  # noqa: E402

OUTDOOR_PRIMARIES = ("gTileset_HnsJohtoGeneral", "gTileset_HnsJohtoNorthEast", "gTileset_HnsJohtoNorthWest",
                     "gTileset_HnsJohtoSouth", "gTileset_HnsKantoGeneral")
DIRS = {"N": (0, -1), "S": (0, 1), "W": (-1, 0), "E": (1, 0)}
MUST = 0.97
MIN_N = 4


def _meta(pair, mid):
    try:
        if mid < 640:
            return R.load_tileset(pair[0], True)[1], mid
        return R.load_tileset(pair[1], False)[1], mid - 640
    except (OSError, KeyError):
        return b"", 0


def _meta_tiles(pair, mid):
    meta, i = _meta(pair, mid)
    if (i + 1) * 16 > len(meta):
        return set()
    return {e & 0x3FF for e in struct.unpack("<8H", meta[i * 16:i * 16 + 16]) if e & 0x3FF}


def pool(primary):
    """Rule pool for a primary tileset: the HnS outdoor primaries share their tree art and pool together; any
    other primary (e.g. Kanto's gTileset_General) learns from its own vanilla maps."""
    return "HNS" if primary in OUTDOOR_PRIMARIES else primary


def corpus(primary, exclude=()):
    """vanilla layouts in `primary`'s rule pool, minus `exclude`."""
    g = pool(primary)
    return [l for lid, l in kit.vanilla_layouts().items()
            if pool(l.pair[0]) == g and lid.split(":")[-1] not in exclude and l.W * l.H and l.blocks]


_LOOK = {}


def look(pair, mid):
    """A metatile's identity for the rules: a primary metatile is keyed by its 8 tile entries (the HnS outdoor
    primaries share their tree metatiles, so their evidence pools); a secondary one by (secondary, id)."""
    k = (pair, mid)
    if k not in _LOOK:
        if mid < 640:
            meta, i = _meta(pair, mid)
            _LOOK[k] = ("P", pool(pair[0]), meta[i * 16:i * 16 + 16]) if (i + 1) * 16 <= len(meta) else ("P?", mid)
        else:
            _LOOK[k] = ("S", pair[1], mid)
    return _LOOK[k]


@lru_cache(None)
def tree_tiles(primary):
    bc = Counter()
    for l in corpus(primary):
        b = tuple(v & 0x3FF for v in l.border)
        if len(b) == 4 and len(set(b)) == 4:
            bc[b] += 1
    if not bc:
        return frozenset(), ()
    seed = bc.most_common(1)[0][0]
    pair = (primary, "")
    t = set()
    for m in seed:
        t |= _meta_tiles(pair, m)
    ground = set()
    for m in (0x000, 0x001, 0x008, 0x009):       # plain ground: their tiles are background, not tree
        ground |= _meta_tiles(pair, m)
    return frozenset(t - ground), seed


def _art_tree(pair, mid, _cache={}):
    k = (pair, mid)
    if k not in _cache:
        tt, _ = tree_tiles(pair[0])
        _cache[k] = len(_meta_tiles(pair, mid) & tt) >= 2
    return _cache[k]


@lru_cache(None)
def trunk_parts(pl):
    """Tree parts the art test misses (a bare trunk over grass, 022 023, shares no 8x8 tile with the forest
    block): metatile looks that in vanilla are blocked >= 95% of the time and sit directly under (or over) an
    art-tree part >= 97% of the time. Iterated to a fixpoint. Rock is never adjacent to trees that reliably."""
    found = set()
    for _ in range(3):
        n, blocked, vert = Counter(), Counter(), Counter()
        for l in corpus(OUTDOOR_PRIMARIES[0] if pl == "HNS" else pl):
            pair = l.pair
            for y in range(l.H):
                for x in range(l.W):
                    a = l.mid(x, y)
                    if _art_tree(pair, a):
                        continue
                    la = look(pair, a)
                    if la in found:
                        continue
                    n[la] += 1
                    blocked[la] += l.col(x, y) != 0
                    up = y > 0 and (_art_tree(pair, l.mid(x, y - 1)) or look(pair, l.mid(x, y - 1)) in found)
                    dn = y + 1 < l.H and (_art_tree(pair, l.mid(x, y + 1)) or look(pair, l.mid(x, y + 1)) in found)
                    vert[la] += bool(up or dn)
        new = {la for la in n if n[la] >= MIN_N and blocked[la] / n[la] >= 0.95 and vert[la] / n[la] >= MUST}
        if new <= found:
            break
        found |= new
    return frozenset(found)


def is_tree(pair, mid, _cache={}):
    k = (pair, mid)
    if k not in _cache:
        _cache[k] = _art_tree(pair, mid) or look(pair, mid) in trunk_parts(pool(pair[0]))
    return _cache[k]


@lru_cache(None)
def rules(g, exclude):
    """(dir_total, dir_tree, dir_pairs): per (tree look, dir) counts over the vanilla corpus (every HnS outdoor
    primary) minus `exclude`; neighbours are recorded by look too."""
    tot, tre, pairs = Counter(), Counter(), defaultdict(set)
    for l in corpus(g if g != "HNS" else OUTDOOR_PRIMARIES[0], exclude):
        pair = l.pair
        for y in range(l.H):
            for x in range(l.W):
                a = l.mid(x, y)
                if not is_tree(pair, a):
                    continue
                la = look(pair, a)
                for d, (dx, dy) in DIRS.items():
                    nx, ny = x + dx, y + dy
                    if not (0 <= nx < l.W and 0 <= ny < l.H):
                        continue
                    b = l.mid(nx, ny)
                    tot[(la, d)] += 1
                    pairs[(la, d)].add(look(pair, b))
                    if is_tree(pair, b):
                        tre[(la, d)] += 1
    return tot, tre, pairs


def check(name):
    mj = kit.map_json(name)
    lay = kit.current_layout(mj["layout"])
    pair = lay.pair
    if not tree_tiles(pair[0])[0]:
        return None                      # no forest border on this tileset: nothing to learn trees from
    tot, tre, pairs = rules(pool(pair[0]), ())
    van = kit.vanilla_layouts()
    vl = van.get("v3:" + mj["layout"]) or van.get(mj["layout"])
    if vl and (vl.W, vl.H) != (lay.W, lay.H):
        vl = None

    def vanilla_cell(x, y):
        return vl is not None and 0 <= x < lay.W and 0 <= y < lay.H and vl.mid(x, y) == lay.mid(x, y)
    border_tree = all(is_tree(pair, v & 0x3FF) for v in lay.border)
    hits = []
    for y in range(lay.H):
        for x in range(lay.W):
            a = lay.mid(x, y)
            if not is_tree(pair, a):
                continue
            la = look(pair, a)
            for d, (dx, dy) in DIRS.items():
                nx, ny = x + dx, y + dy
                n = tot[(la, d)]
                must = n >= MIN_N and tre[(la, d)] / n >= MUST
                if not (0 <= nx < lay.W and 0 <= ny < lay.H):
                    if must and not border_tree:
                        hits.append((x, y, a, d, None, "missing (map edge, non-tree border)", vanilla_cell(x, y)))
                    continue
                orig = vanilla_cell(x, y) and vanilla_cell(nx, ny)
                b = lay.mid(nx, ny)
                if is_tree(pair, b):
                    if n and look(pair, b) not in pairs[(la, d)]:
                        hits.append((x, y, a, d, b, "mismatch", orig))
                elif must:
                    hits.append((x, y, a, d, b, f"missing ({tre[(la, d)]}/{n} vanilla have a tree part {d})", orig))
    return hits


OPP = {"N": "S", "S": "N", "W": "E", "E": "W"}


def bad_pair(pair, a, d, b):
    """True if metatile b directly `d` of tree-or-not metatile a breaks a learned tree rule (either way round).
    Used by builders to drop such 2x2 windows from the solver, so trees come out whole by construction."""
    tot, tre, pairs = rules(pool(pair[0]), ())
    for (u, dd, v) in ((a, d, b), (b, OPP[d], a)):
        if not is_tree(pair, u):
            continue
        lu = look(pair, u)
        n = tot[(lu, dd)]
        if is_tree(pair, v):
            if n and look(pair, v) not in pairs[(lu, dd)]:
                return True
        elif n >= MIN_N and tre[(lu, dd)] / n >= MUST:
            return True
    return False


def tree_safe_windows(P):
    """Filter a tilesolve.Pair's 2x2 window set (TL, TR, BL, BR) to windows without a broken tree pair."""
    pair = P.pair
    keep = set()
    memo = {}

    def bad(a, d, b):
        k = (a, d, b)
        if k not in memo:
            memo[k] = bad_pair(pair, a, d, b)
        return memo[k]
    for t in P.S:
        a, b, c, e = t
        if not (bad(a, "E", b) or bad(c, "E", e) or bad(a, "S", c) or bad(b, "S", e)):
            keep.add(t)
    # windows that reach off the map keep the full vanilla set: the border block's trees meet the map's first
    # row the way vanilla's do, and the tree rules only judge cells inside the map (bandsolve uses idx_edge there)
    P.S_edge, P.idx_edge = P.S, P.idx
    P.S = keep
    P.idx = [defaultdict(list) for _ in range(4)]
    for t in keep:
        for i in range(4):
            P.idx[i][t[i]].append(t)
    return P


def johto_outdoor_maps():
    out = []
    lay = {l["id"]: l for l in kit.layouts_json()["layouts"] if l}
    for p in sorted((kit.FR / "data/maps").iterdir()):
        f = p / "map.json"
        if not f.exists():
            continue
        mj = json.loads(f.read_text())
        l = lay.get(mj.get("layout"))
        if l and l["primary_tileset"] in OUTDOOR_PRIMARIES and \
                mj.get("map_type") in ("MAP_TYPE_TOWN", "MAP_TYPE_CITY", "MAP_TYPE_ROUTE"):
            out.append(p.name)
    return out


def group(hits):
    """one line per tree cell (several directions of one cell merged)."""
    by = defaultdict(list)
    for (x, y, a, d, b, why, orig) in hits:
        if not orig:
            by[(x, y, a)].append(f"{d}:{'edge' if b is None else '%03X' % b} {why.split(' (')[0]}")
    return by


def main(argv):
    rep = None
    if "--report" in argv:
        i = argv.index("--report")
        rep = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
    names = []
    for a in argv:
        names += johto_outdoor_maps() if a == "--johto" else [a]
    seen = []
    lines = []
    for n in names:
        if n in seen:
            continue
        seen.append(n)
        h = check(n)
        if h is None:
            print(f"{n}: no forest-border tileset (no trees to learn), skipped")
            continue
        g = group(h)
        nv = len({(x, y) for (x, y, a, d, b, why, orig) in h if orig})
        print(f"{n}: {len(g)} incomplete-tree cells" + (f" (+{nv} in unchanged vanilla art, not counted)" if nv else ""))
        lines.append((n, g, nv))
        for (x, y, a), why in sorted(g.items(), key=lambda k: (k[0][1], k[0][0])):
            print(f"   ({x},{y}) {a:03X}  " + "; ".join(why))
    if rep:
        out = ["# Tree check report", "",
               "Generated by `tools_hns/beasts/tree_check.py` (tree parts and partner rules learned from the vanilla "
               "maps: upstream FRLG + the v3 base HnS ports; the HnS outdoor primaries pool their evidence). Each hit is a tree metatile whose required partner is missing "
               "(`missing`: half a canopy, a tip without its canopy, a trunk without its canopy) or is a piece of a "
               "different tree (`mismatch`). `N:071` = the neighbour to the north is metatile 071. Cells whose tile and "
               "neighbour are unchanged from the map's vanilla layout (upstream / v3 base) are original art and only "
               "counted, not listed.", ""]
        out.append("| Map | Hits | Same pattern in unchanged vanilla cells (not a bug: original HnS art) |")
        out.append("|---|---|---|")
        for n, g, nv in lines:
            out.append(f"| {n} | {len(g)} | {nv} |")
        for n, g, nv in lines:
            if not g:
                continue
            out += ["", f"## {n}", "", "| x | y | id | problem |", "|---|---|---|---|"]
            for (x, y, a), why in sorted(g.items(), key=lambda k: (k[0][1], k[0][0])):
                out.append(f"| {x} | {y} | {a:03X} | {'; '.join(why)} |")
        Path(rep).write_text("\n".join(out) + "\n")
        print("wrote", rep)


if __name__ == "__main__":
    main(sys.argv[1:])
