#!/usr/bin/env python3
"""Seal the open, unconnected edge tiles that check_map_edges.py reports (Python 3.9).
For each hit tile: if its metatile is one the map's tileset pair already uses as a blocker (collision 1 somewhere), only the collision bit is set
(a tree/rock that looked solid but was walkable).  Otherwise the tile is swapped for a blocker metatile taken from the map's own border tile
(so the edge reads like the scenery beyond it), falling back to the most common blocker already on that edge.  Tiles carrying any event are
left alone and listed.  Connectivity guard: every warp / object / bg / coord tile reachable before must still be reachable after.
Usage: seal_map_edges.py [--write] [--map NAME ...]"""
import collections, json, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_map_edges as C

def main():
    write = "--write" in sys.argv
    only = [sys.argv[i + 1] for i, a in enumerate(sys.argv) if a == "--map"]
    ctx = C.Ctx()
    blockers = collections.defaultdict(collections.Counter)   # (primary, secondary) -> {metatile id: [count, elev counter]}
    elevs = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
    for n, m in ctx.maps.items():
        l = ctx.layouts.get(m.get("layout"))
        if not l or l.get("primary_tileset") in C.VANILLA_PRIMARY:
            continue
        for v in ctx.blocks(n):
            if (v >> 10) & 3:
                key = (l["primary_tileset"], l["secondary_tileset"])
                blockers[key][v & 0x3FF] += 1; elevs[key][v & 0x3FF][v >> 12] += 1
    changed = 0
    for name in sorted(ctx.maps):
        if (only and name not in only) or not ctx.is_target(name):
            continue
        hits, _, reach0, _ = C.analyze(ctx, name)
        hits = [h for h in hits if (name, h[0]) not in C.PENDING_PORT]
        if not hits:
            continue
        m, l = ctx.maps[name], ctx.layout(name)
        W, H = ctx.size(name)
        key = (l["primary_tileset"], l["secondary_tileset"])
        evs = {(e["x"], e["y"]) for k in ("warp_events", "object_events", "bg_events", "coord_events") for e in (m.get(k) or [])}
        blocks = list(ctx.blocks(name))
        braw = (C.ROOT / l["border_filepath"]).read_bytes()
        bb = struct.unpack("<%dH" % (len(braw) // 2), braw)
        bw, bh = l.get("border_width", 2), l.get("border_height", 2)
        side_common = collections.defaultdict(collections.Counter)
        for side, x, y, kind in hits:
            pass
        edgeblk = {"up": [(x, 0) for x in range(W)], "down": [(x, H - 1) for x in range(W)], "left": [(0, y) for y in range(H)], "right": [(W - 1, y) for y in range(H)]}
        for side, tl in edgeblk.items():
            for x, y in tl:
                v = blocks[y * W + x]
                if (v >> 10) & 3:
                    side_common[side][v] += 1
        manual = []
        for side, x, y, kind in hits:
            if (x, y) in evs:
                manual.append((side, x, y)); continue
            v = blocks[y * W + x]; mid = v & 0x3FF
            if blockers[key][mid] >= 3:
                blocks[y * W + x] = v | (1 << 10)
                continue
            ox, oy = {"up": (x, -1), "down": (x, H), "left": (-1, y), "right": (W, y)}[side]
            bv = bb[(ox % bw) + (oy % bh) * bw] & 0x3FF
            if blockers[key][bv] >= 3:
                el = elevs[key][bv].most_common(1)[0][0]
                blocks[y * W + x] = bv | (1 << 10) | (el << 12)
            elif side_common[side]:
                blocks[y * W + x] = side_common[side].most_common(1)[0][0]
            else:
                bid = blockers[key].most_common(1)[0][0]
                blocks[y * W + x] = bid | (1 << 10) | (elevs[key][bid].most_common(1)[0][0] << 12)
        path = C.ROOT / l["blockdata_filepath"]
        old = path.read_bytes()
        path.write_bytes(struct.pack("<%dH" % len(blocks), *blocks))
        h2, _, reach1, _ = C.analyze(ctx, name) if False else (None, None, None, None)
        ctx2 = C.Ctx()
        h2, _, reach1, _ = C.analyze(ctx2, name)
        lost = [e for e in evs if e in reach0 and e not in reach1]
        left = [h for h in h2 if (name, h[0]) not in C.PENDING_PORT and (h[1], h[2]) not in evs]
        print("%-32s hits %3d -> %3d  manual(event on tile) %s  lost-events %s" % (name, len(hits), len(left), manual, lost))
        if not write or lost:
            path.write_bytes(old)
            if lost:
                print("   REVERTED (connectivity guard)")
        else:
            changed += 1
    print("maps changed:", changed)

main()
