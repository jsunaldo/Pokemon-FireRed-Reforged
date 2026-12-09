#!/usr/bin/env python3
"""Real-mechanics reachability for the Trainer Hill floors: ice (MB_ICE 0x48) and slide arrows (MB_SLIDE_* 0x44-0x47) carry the
player (src/field_player_avatar.c: ForcedMovement_Slip / ForcedMovement_Slide*), south-jump ledges (0x3B) are one-way.
thill_gen.py's own BFS ignores forced movement, so it cannot prove a floor is solvable; this one does.
Usage: slide_solver.py   -> prints per floor whether the up stairs (tile below warp at (12,1)) are reachable from (2,2)."""
import json, struct, sys, collections
from pathlib import Path
WT = Path(__file__).resolve().parent.parent.parent
ATTR = (WT / "data/tilesets/secondary/hns_trainer_hill/metatile_attributes.bin").read_bytes()
LJ = {l["id"]: l for l in json.loads((WT / "data/layouts/layouts.json").read_text())["layouts"] if "id" in l}
REP = json.loads((WT / "tools_hns/thill/thill_floor_report.json").read_text())
D = {(1, 0): "E", (-1, 0): "W", (0, -1): "N", (0, 1): "S"}
SLIDE = {0x44: (1, 0), 0x45: (-1, 0), 0x46: (0, -1), 0x47: (0, 1)}
ICE, LEDGE = 0x48, 0x3B

def load(floor):
    L = LJ["LAYOUT_TRAINER_HILL_%s" % floor.upper()]
    W, H = L["width"], L["height"]
    blk = struct.unpack("<%dH" % (W * H), (WT / L["blockdata_filepath"]).read_bytes())
    def beh(x, y):
        if not (0 <= x < W and 0 <= y < H): return 0
        mid = blk[y * W + x] & 0x3FF
        return struct.unpack_from("<I", ATTR, (mid - 640) * 4)[0] & 0xFF if mid >= 640 else 0
    def solid(x, y): return not (0 <= x < W and 0 <= y < H) or ((blk[y * W + x] >> 10) & 3) != 0
    return W, H, beh, solid

def reach(floor, trainers, start=(2, 2), goals=None):
    W, H, beh, solid = load(floor)
    obs = set(trainers)
    def blocked(x, y, d):          # collision for a step in direction d into (x,y)
        if (x, y) in obs: return True
        if beh(x, y) == LEDGE: return d != (0, 1)
        return solid(x, y)
    def settle(pos, d):
        """after arriving on pos moving in d: apply forced movement until control returns; returns final tile"""
        seen = set()
        while True:
            b = beh(*pos)
            if b in SLIDE: nd = SLIDE[b]
            elif b == ICE: nd = d
            else: return pos
            if (pos, nd) in seen: return pos              # endless loop guard
            seen.add((pos, nd))
            n = (pos[0] + nd[0], pos[1] + nd[1])
            if blocked(n[0], n[1], nd): return pos
            pos, d = n, nd
    def step(pos, d):
        n = (pos[0] + d[0], pos[1] + d[1])
        if beh(*n) == LEDGE:
            if d != (0, 1): return None
            n = (n[0], n[1] + 1)                                  # jump lands two tiles down
            if blocked(n[0], n[1], d): return None
            return settle(n, d)
        if blocked(n[0], n[1], d): return None
        return settle(n, d)
    seen = {start: None}; q = collections.deque([start])
    while q:
        p = q.popleft()
        if goals and p in goals:
            path = []
            while seen[p]: p, d = seen[p]; path.append(d)
            return path[::-1]
        for d in D:
            n = step(p, d)
            if n is not None and n not in seen: seen[n] = (p, d); q.append(n)
    return None if goals else seen

if __name__ == "__main__":
    bad = 0
    for i, f in enumerate(("1F", "2F", "3F", "4F")):
        trs = [(t[0], t[1]) for t in REP[str(i)]["trainers"]]
        r = reach(f, trs)
        ok = (12, 2) in r
        print("%s: stairs tile (12,2) reachable with real slide/ice mechanics: %s  (%d controllable tiles)" % (f, ok, len(r)))
        bad += not ok
    sys.exit(1 if bad else 0)
