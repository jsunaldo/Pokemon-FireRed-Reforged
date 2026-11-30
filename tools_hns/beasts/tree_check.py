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
     on any HnS outdoor primary, metatiles keyed by their rendered look so identical art pools across tilesets, leaving the checked layout itself out: for each tree part t and each
     direction d, how often the in-map neighbour is a tree part, and which ids occur there.
  3. A cell is flagged when
       missing : t's neighbour in direction d is NOT a tree part, but in vanilla t has a tree-part neighbour
                 in that direction >= 97% of the time (n >= 4) - a canopy without its other half, a tip
                 without its canopy, a trunk without its canopy ...
       mismatch: the neighbour is a tree part, but that exact pair never occurs in vanilla in that direction
                 (two halves of different trees glued together).
     A neighbour off the map edge is fine when the layout's border block is itself tree (the tree continues
     off-map the way vanilla borders do); otherwise it is flagged as missing too.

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


def corpus(primary, exclude=()):
    """vanilla layouts on `primary` (None = every HnS outdoor primary), minus `exclude`."""
    return [l for lid, l in kit.vanilla_layouts().items()
            if (l.pair[0] == primary if primary else l.pair[0] in OUTDOOR_PRIMARIES)
            and lid.split(":")[-1] not in exclude and l.W * l.H and l.blocks]


_LOOK = {}


def look(pair, mid):
    """A metatile's identity for the rules: a primary metatile is keyed by its 8 tile entries (the HnS outdoor
    primaries share their tree metatiles, so their evidence pools); a secondary one by (secondary, id)."""
    k = (pair, mid)
    if k not in _LOOK:
        if mid < 640:
            meta, i = _meta(pair, mid)
            _LOOK[k] = ("P", meta[i * 16:i * 16 + 16]) if (i + 1) * 16 <= len(meta) else ("P?", mid)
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


def is_tree(pair, mid, _cache={}):
    k = (pair, mid)
    if k not in _cache:
        tt, _ = tree_tiles(pair[0])
        _cache[k] = len(_meta_tiles(pair, mid) & tt) >= 2
    return _cache[k]


@lru_cache(None)
def rules(exclude):
    """(dir_total, dir_tree, dir_pairs): per (tree look, dir) counts over the vanilla corpus (every HnS outdoor
    primary) minus `exclude`; neighbours are recorded by look too."""
    tot, tre, pairs = Counter(), Counter(), defaultdict(set)
    for l in corpus(None, exclude):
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
    if pair[0] not in OUTDOOR_PRIMARIES:
        return None
    tot, tre, pairs = rules(())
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
            print(f"{n}: not an HnS outdoor tileset, skipped")
            continue
        g = group(h)
        nv = len({(x, y) for (x, y, a, d, b, why, orig) in h if orig})
        print(f"{n}: {len(g)} incomplete-tree cells" + (f" (+{nv} in unchanged vanilla art, not counted)" if nv else ""))
        lines.append((n, g, nv))
        for (x, y, a), why in sorted(g.items(), key=lambda k: (k[0][1], k[0][0])):
            print(f"   ({x},{y}) {a:03X}  " + "; ".join(why))
    if rep:
        out = ["# Tree check report", "",
               "Generated by `tools_hns/beasts/tree_check.py` (rules learned from vanilla maps on the same primary "
               "tileset, the checked map left out). Each hit is a tree metatile whose required partner is missing "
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
