#!/usr/bin/env python3
"""Terrain grid helpers (collision, behavior, elevation, reachability).  Python 3.9"""
import sys, collections
from icommon import *
sys.path.insert(0, str(WT / "tools_hns/jcore"))
from jcore_beh import behaviors  # noqa

WALK = {0x00, 0x02, 0x08, 0x0A, 0x0B, 0x0C, 0x21, 0x2B}      # fine to put an item/rock/boulder on
LAND_PASS = WALK | {0x01, 0x23, 0x26, 0x27, 0x22, 0x38, 0x39, 0x3A, 0x3B, 0x40, 0x41, 0x42, 0x43, 0x44, 0x45, 0x46, 0x47, 0x28, 0x2A, 0x20, 0x60, 0x61, 0x62, 0x63, 0x64, 0x65, 0x66, 0x67, 0x68, 0x69, 0x6A, 0x6B, 0x6C, 0x6D, 0x6E, 0x6F}
WATER = {0x10, 0x11, 0x12, 0x15, 0x16, 0x17, 0x19, 0x1A, 0x1B, 0x13}

class Terrain:
    def __init__(self, name):
        self.name = name
        self.mj = load_map(name); self.lay = layout_of(self.mj)
        self.w, self.h = self.lay["width"], self.lay["height"]
        self.beh = behaviors(self.mj["layout"])
        self.occ = {}
        # ignore what this port added earlier, so planning is idempotent
        mine_o = lambda o: o["script"].startswith("JohtoItem_") or o["script"] in ("EventScript_RockSmash", "EventScript_StrengthBoulder")
        mine_b = lambda b: (b["type"] == "hidden_item" and b.get("flag", "").startswith("FLAG_JHID_")) or (b["type"] == "sign" and "_EventScript_BerryTree" in b.get("script", ""))
        self.mj["object_events"] = [o for o in self.mj.get("object_events", []) if not mine_o(o)]
        self.mj["bg_events"] = [b for b in self.mj.get("bg_events", []) if not mine_b(b)]
        for o in self.mj.get("object_events", []): self.occ[(o["x"], o["y"])] = "object " + o["script"]
        for k in ("warp_events", "bg_events", "coord_events"):
            for e in self.mj.get(k, []): self.occ.setdefault((e["x"], e["y"]), k[:-1])
        self._reach = None
    def t(self, x, y): return tile(self.name, x, y)
    def ok_spot(self, x, y):
        t = self.t(x, y)
        return t is not None and t[1] == 0 and self.beh.get((x, y), 0xFF) in WALK and (x, y) not in self.occ
    def _flood(self, seeds, water):
        seen = set(seeds); dq = collections.deque(seeds)
        while dq:
            x, y = dq.popleft()
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                n = (x + dx, y + dy)
                if n in seen or not (0 <= n[0] < self.w and 0 <= n[1] < self.h): continue
                t = self.t(*n); b = self.beh.get(n, 0xFF)
                if t[1] != 0: continue
                if b in WATER:
                    if not water: continue
                elif b not in LAND_PASS: continue
                seen.add(n); dq.append(n)
        return seen
    def reach(self):
        """-> (land_reachable, with_water_reachable); seeds = tiles at/adjacent to warps and passable edge tiles"""
        if self._reach is None:
            seeds = set()
            for wp in self.mj.get("warp_events", []):
                for dx, dy in ((0, 0), (0, 1), (0, -1), (1, 0), (-1, 0)):
                    p = (wp["x"] + dx, wp["y"] + dy)
                    if 0 <= p[0] < self.w and 0 <= p[1] < self.h and self.t(*p)[1] == 0 and self.beh.get(p, 0xFF) not in WATER: seeds.add(p)
            if self.mj.get("connections"):
                for x in range(self.w):
                    for y in (0, self.h - 1):
                        if self.t(x, y)[1] == 0 and self.beh.get((x, y)) not in WATER: seeds.add((x, y))
                for y in range(self.h):
                    for x in (0, self.w - 1):
                        if self.t(x, y)[1] == 0 and self.beh.get((x, y)) not in WATER: seeds.add((x, y))
            land = self._flood(seeds, False)
            self._reach = (land, self._flood(land, True))
        return self._reach
    def nearest(self, x, y, radius, pred):
        best = None
        for r in range(0, radius + 1):
            for dx in range(-r, r + 1):
                for dy in range(-r, r + 1):
                    if max(abs(dx), abs(dy)) != r: continue
                    p = (x + dx, y + dy)
                    if 0 <= p[0] < self.w and 0 <= p[1] < self.h and pred(p): return p
        return None
