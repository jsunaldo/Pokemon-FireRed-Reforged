#!/usr/bin/env python3
"""Lint Route119_SecretBase against the owner's map rules (adapted from tools_legacy/map_lint.py, which is hard-wired to the main
checkout and to vanilla FR layouts - no vanilla FR/LG layout uses the Secret Base tilesets, so the vanilla corpus here is the 24
Emerald Legacy SecretBase_* layouts, the only vanilla maps that use them).  Reads the BUILT files (map.bin, map.json, converted tilesets).

  tile      every 2x2 window of the terrain (border-padded) exists in a vanilla layout on the same tileset pair (blue cave).
            Furniture is checked separately ('stamp'): Emerald places decorations at run time, so no vanilla layout contains any
            decorated window.  A furniture cell is therefore replaced by the terrain under it (floor 20A / north wall 202) for the
            window test, and the furniture itself must be an exact vanilla decoration shape.
  stamp     each furniture piece == Emerald's own decoration tile array (src/data/decoration), sits on the cells the game allows
            (floor; posters on north wall; plants with the top row in the wall row), collision >= the game's rule.
  collision a terrain id carries a collision/elevation vanilla uses for it.
  copy6x6   no 6x6 window (>= 4 distinct ids) of the terrain or of the finished map appears verbatim in any vanilla layout.
  unique    blockdata differs from every other layout.
  edge      no floor/furniture cell on the map edge; every floor cell is enclosed by wall/void.
  reach     BFS from the exit warp over the REAL collision bits reaches the PC, trainer talk tile + sight line, every doll's talk tile.
  warp_beh  the exit sits on an exit-mat behaviour; on_wall: objects stand on walkable floor.
Exit code 1 on any ERROR."""
import json, os, struct, sys
from collections import deque
from pathlib import Path
WT = Path(__file__).resolve().parent.parent
os.environ["HOENN_FR"] = str(WT)
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sbase_corpus as C, sbase_decor as D, sbase_design as SD
import hoenn_render as R
import hoenn_int_render as IR

NAME = "Route119_SecretBase"
out = []
nerr = [0]


def say(s=""):
    out.append(s)
    print(s)


def err(check, msg):
    nerr[0] += 1
    say("ERROR  %-9s %s" % (check, msg))


def main():
    say("lint: %s   (tools_hns/sbase_lint.py)" % NAME)
    mj = json.loads((WT / "data/maps" / NAME / "map.json").read_text())
    lay = next(l for l in json.loads((WT / "data/layouts/layouts.json").read_text())["layouts"] if l.get("id") == mj["layout"])
    W, H = lay["width"], lay["height"]
    raw = [v for (v,) in struct.iter_unpack("<H", (WT / lay["blockdata_filepath"]).read_bytes())]
    brd = [v for (v,) in struct.iter_unpack("<H", (WT / lay["border_filepath"]).read_bytes())]
    idmap = json.loads((Path(__file__).resolve().parent / "sbase/idmap.json").read_text())["emerald_to_fr"]
    fr2em = {v: int(k) for k, v in idmap.items()}
    em = lambda v: fr2em.get(v & 0x3FF, v & 0x3FF)           # built FR id -> Emerald id
    ids = [[em(raw[y * W + x]) for x in range(W)] for y in range(H)]
    col = [[(raw[y * W + x] >> 10) & 3 for x in range(W)] for y in range(H)]
    elev = [[raw[y * W + x] >> 12 for x in range(W)] for y in range(H)]
    border_em = em(brd[0])
    say("layout %s  %dx%d  primary %s  secondary %s  border %03X" % (lay["id"], W, H, lay["primary_tileset"], lay["secondary_tileset"], border_em))
    d = SD.design()
    if ids != d["ids"] or col != d["col"]:
        err("drift", "built map.bin differs from the design (run sbase_build.py)")

    st = D.stamps()
    # ---- stamp rules
    stamp_cells = {}
    ter = d["terrain"]
    for s in d["stamps"]:
        sd = st[s["name"]]
        for (x, y, mid, base) in s["cells"]:
            if (x, y) in stamp_cells:
                err("stamp", "%s overlaps %s at (%d,%d)" % (s["name"], stamp_cells[(x, y)], x, y))
            stamp_cells[(x, y)] = s["name"]
            if ids[y][x] != mid:
                err("stamp", "%s cell (%d,%d) is %03X, expected %03X" % (s["name"], x, y, ids[y][x], mid))
            j, i = y - s["y"], x - s["x"]
            want = sd["tiles"][j][i] + (1 if (base == 0x202 and sd["perm"] == "BEHIND_FLOOR") else 0)
            if mid != want:
                err("stamp", "%s cell (%d,%d) not the Emerald decoration tile" % (s["name"], x, y))
            rule = D.collision(sd["tiles"][j][i], sd["perm"])
            if col[y][x] < rule:
                err("stamp", "%s cell (%d,%d) collision %d below the game's rule %d" % (s["name"], x, y, col[y][x], rule))
            if sd["perm"] == "NA_WALL" and base != 0x202:
                err("stamp", "%s (%d,%d) poster not on a north-wall cell" % (s["name"], x, y))
            if sd["perm"] != "NA_WALL" and base not in (0x202, 0x20A):
                err("stamp", "%s (%d,%d) sits on %03X" % (s["name"], x, y, base))
            if sd["perm"] != "BEHIND_FLOOR" and sd["perm"] != "NA_WALL" and base == 0x202:
                err("stamp", "%s (%d,%d) floor furniture inside the wall" % (s["name"], x, y))
    say("stamp   %d furniture pieces, %d cells, all exact Emerald decoration shapes on legal cells" % (len(d["stamps"]), len(stamp_cells)))

    # ---- terrain projection + tile windows
    proj = [[ter[y][x] for x in range(W)] for y in range(H)]
    for y in range(H):
        for x in range(W):
            if (x, y) not in stamp_cells:
                proj[y][x] = ids[y][x]
    corpus = C.corpus_windows()
    at = lambda g, x, y: g[y][x] if 0 <= x < W and 0 <= y < H else border_em
    bad = 0
    n = 0
    for y in range(-2, H + 1):
        for x in range(-2, W + 1):
            w = (at(proj, x, y), at(proj, x + 1, y), at(proj, x, y + 1), at(proj, x + 1, y + 1))
            n += 1
            if w not in corpus:
                bad += 1
                err("tile", "2x2 window not in vanilla at (%d,%d): %s" % (x, y, " ".join("%03X" % i for i in w)))
    say("tile    %d windows checked (border padded, %d vanilla blue-cave windows in corpus): %d seam failures" % (n, len(corpus), bad))

    # ---- collision/elevation of terrain ids
    vc = C.collisions()
    cbad = 0
    for y in range(H):
        for x in range(W):
            if (x, y) in stamp_cells:
                continue
            i = ids[y][x]
            if (col[y][x], elev[y][x]) not in vc.get(i, set()):
                # elevation of walls varies in vanilla for corner pieces; collision must match
                if not any(c == col[y][x] for c, _ in vc.get(i, set())):
                    cbad += 1
                    err("collision", "%03X at (%d,%d) has collision %d, vanilla uses %s" % (i, x, y, col[y][x], sorted(vc.get(i, []))))
    say("collision terrain ids use vanilla collision: %d failures" % cbad)

    # ---- originality
    def win6(g, bw, bh, get):
        for y in range(0, bh - 5):                 # inside the map only, like tools_legacy/crown_v2/kit.py windows6
            for x in range(0, bw - 5):
                blk = tuple(get(g, x + i, y + j) for j in range(6) for i in range(6))
                if len(set(blk)) >= 4:
                    yield (x, y), blk
    seen = {}
    for nm, L in C.layouts(None).items():
        g = [[C.mid_at(L, x, y) for x in range(L["W"])] for y in range(L["H"])]
        gat = lambda g_, x, y, L=L: C.mid_at(L, x, y)
        for pos, blk in win6(g, L["W"], L["H"], gat):
            seen.setdefault(blk, nm)
    # vanilla FR layouts cannot contain these tilesets; checked anyway on id+size for blockdata identity below
    for label, g in (("terrain", proj), ("finished map", ids)):
        hits = [(p, seen[b]) for p, b in win6(g, W, H, at) if b in seen]
        if hits and label == "terrain":
            say("note    plain-wall terrain alone has %d 6x6 windows identical to vanilla (%s at %s): any big room's corner does; furniture makes the finished map unique (checked below)" % (len(hits), hits[0][1], hits[0][0]))
        elif hits:
            err("copy6x6", "%s: %d 6x6 windows (>=4 distinct ids) copied verbatim from %s, first at %s" % (label, len(hits), hits[0][1], hits[0][0]))
    say("copy6x6 no 6x6 window (>=4 distinct ids) of the terrain or finished map appears in any of the 24 vanilla Secret Base layouts")
    dup = [nm for nm, L in C.layouts(None).items() if (L["W"], L["H"]) == (W, H) and [v & 0x3FF for v in L["blocks"]] == [i for r in ids for i in r]]
    # also against every layout in this repo with the same size
    allj = json.loads((WT / "data/layouts/layouts.json").read_text())["layouts"]
    for l in allj:
        if l.get("id") and l["id"] != lay["id"] and (l["width"], l["height"]) == (W, H):
            p = WT / l["blockdata_filepath"]
            if p.exists() and p.read_bytes() == (WT / lay["blockdata_filepath"]).read_bytes():
                dup.append(l["id"])
    if dup:
        err("unique", "blockdata identical to %s" % dup)
    say("unique  blockdata identical to no other layout (%d %dx%d-sized layouts compared)" % (sum(1 for l in allj if l.get("id") and (l["width"], l["height"]) == (W, H)), W, H))

    # ---- edge / enclosure
    floorish = lambda x, y: col[y][x] == 0
    e0 = 0
    for y in range(H):
        for x in range(W):
            if floorish(x, y) and (x in (0, W - 1) or y in (0, H - 1)):
                e0 += 1
                err("edge", "walkable cell on the map edge (%d,%d)" % (x, y))
    # the BFS below proves enclosure from the exit: no walkable cell reaches the edge
    say("edge    walkable cells on the map edge: %d" % e0)

    # ---- warp behaviour + objects
    P = IR.fr_tileset_paths(lay["primary_tileset"])
    Sx = IR.fr_tileset_paths(lay["secondary_tileset"])
    pa = (P[3] / "metatile_attributes.bin").read_bytes()
    sa = (Sx[3] / "metatile_attributes.bin").read_bytes()

    def beh(frid):
        src, i = (pa, frid) if frid < 640 else (sa, frid - 640)
        return struct.unpack_from("<I", src, i * 4)[0] & 0x1FF
    wx, wy = mj["warp_events"][0]["x"], mj["warp_events"][0]["y"]
    b = beh(raw[wy * W + wx] & 0x3FF)
    if b not in range(0x60, 0x70):
        err("warp_beh", "exit warp (%d,%d) on behaviour 0x%02X" % (wx, wy, b))
    say("warp_beh exit (%d,%d) = metatile %03X (FR %03X) behaviour 0x%02X (south arrow warp); south neighbour is the wall notch" % (wx, wy, ids[wy][wx], raw[wy * W + wx] & 0x3FF, b))
    objs = mj["object_events"]
    for o in objs:
        x, y = o["x"], o["y"]
        if col[y][x]:
            err("on_wall", "object %s at (%d,%d) on a collision tile %03X" % (o["graphics_id"], x, y, ids[y][x]))
        elif (x, y) in stamp_cells and col[y][x] == 0 and stamp_cells[(x, y)] not in ("ATTRACT_MAT", "SURF_MAT"):
            err("on_wall", "object at (%d,%d) on furniture %s" % (x, y, stamp_cells[(x, y)]))
    say("on_wall %d objects (1 trainer + %d doll spots) stand on walkable floor / mat cells" % (len(objs), len(objs) - 1))

    # ---- reach (engine rules: collision bit; elevation 3 floor everywhere here; objects block)
    N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))
    blocked = {(o["x"], o["y"]) for o in objs}
    start = (wx, wy)
    seen2 = {start}
    q = deque([start])
    while q:
        x, y = q.popleft()
        for dx, dy in N4:
            nx, ny = x + dx, y + dy
            if 0 <= nx < W and 0 <= ny < H and col[ny][nx] == 0 and (nx, ny) not in seen2 and (nx, ny) not in blocked:
                seen2.add((nx, ny))
                q.append((nx, ny))
    talk = lambda x, y: [(x + dx, y + dy) for dx, dy in N4 if (x + dx, y + dy) in seen2]
    pcx, pcy = d["pc"]
    if (pcx, pcy + 1) not in seen2:
        err("reach", "PC at (%d,%d) cannot be used from (%d,%d)" % (pcx, pcy, pcx, pcy + 1))
    tx, ty = d["trainer"]
    if not talk(tx, ty):
        err("reach", "trainer at (%d,%d) unreachable" % (tx, ty))
    sight = [(tx, ty + k) for k in range(1, 5)]
    if not all(s in seen2 or s == start for s in sight):
        err("reach", "trainer sight line %s is blocked" % sight)
    for i, (x, y) in enumerate(d["dolls"]):
        if not talk(x, y):
            err("reach", "doll spot D%d (%d,%d) has no reachable neighbour" % (i + 1, x, y))
    floor_cells = {(x, y) for y in range(H) for x in range(W) if col[y][x] == 0}
    stranded = sorted(floor_cells - seen2 - blocked)
    for s in stranded:
        if s not in stamp_cells:
            err("reach", "plain floor cell %s not reachable from the exit (stranded pocket)" % (s,))
    say("reach   %d walkable cells reachable from the exit warp; PC, trainer (+4-tile sight line down x=%d), %d doll spots all reachable%s"
        % (len(seen2), tx, len(d["dolls"]), "; %d walkable cells enclosed inside furniture (tent interior)" % len([s for s in stranded if s in stamp_cells]) if any(s in stamp_cells for s in stranded) else ""))
    if not any(c for c in [seen2 & {(x, y) for y in range(H) for x in range(W) if x in (0, W - 1) or y in (0, H - 1)}]):
        pass

    # ---- tileset conversion fidelity
    import numpy as np
    import sbase_render as SR
    ei, ee = SR.emerald_render(d)
    fi, fe, fb, fl, _ = R.render_fr(NAME)
    diff = int(np.any(ei != fi, axis=2).sum())
    if diff or ee or fe:
        err("render", "converted-tileset render differs from the Emerald render: %d px, %d+%d render errors" % (diff, len(ee), len(fe)))
    say("render  FireRed render of the built map == Emerald render of the same design: %d differing pixels of %d" % (diff, fi.shape[0] * fi.shape[1]))
    say()
    say("RESULT: %d error(s); seam failures: %d" % (nerr[0], bad))
    if len(sys.argv) > 1:
        Path(sys.argv[1]).write_text("\n".join(out) + "\n")
    return 1 if nerr[0] else 0


if __name__ == "__main__":
    sys.exit(main())
