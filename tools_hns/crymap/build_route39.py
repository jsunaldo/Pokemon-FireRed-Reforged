#!/usr/bin/env python3
"""Rebuild Route 39 (LAYOUT_ROUTE39) in Crystal's shape: 20x36 steps, Moomoo Farm barn + farmhouse at the top, fenced yard and paddock, the tree
corridor and the two ledge combs; no water.  See crybuild.py for the approach.
Deviations from Crystal's grid:
  buildings: our HnS barn (6 wide) and farmhouse (4 wide) are copied from the pre-rebuild layout; barn doors (2,3)+(3,3), house door (7,3)
             (Crystal: barn (1,3), house (5,3))
  fenced pale pockets that cannot exist with 2x2 tree groups (x16-19 rows 4-7 and 12-21) are tree blocks, like the matching x0-3 blocks on Route 38
  bottom fence row 34 -> row 35, bottom-left tree edge squared to 2 columns (x0-1)
  the berry tree's light patch (4x4, from the old layout) sits in the paddock at x6-9 / y11-14"""
import json, sys
import crybuild as B

W, H = 20, 36


def seg(*parts):
    s = "".join(c * n for c, n in parts)
    assert len(s) == W, (len(s), s)
    return s


ROWS = [
    seg((".", 6), ("F", 6), ("T", 8)),                                                         # 0   barn x0-5 (raw), fence over the house
    seg((".", 11), ("F", 1), ("T", 8)),                                                        # 1   barn + house (raw)
    seg((".", 11), ("F", 1), ("T", 8)),                                                        # 2
    seg((".", 11), ("F", 1), ("T", 8)),                                                        # 3   doors
    seg(("F", 1), (".", 10), ("F", 1), (".", 2), (",", 2), ("T", 4)),                          # 4
    seg(("F", 4), (".", 6), ("F", 2), (".", 2), (",", 2), ("T", 4)),                           # 5   sign (9,5)
    seg(("F", 1), (".", 13), (",", 2), ("T", 4)),                                              # 6
    seg(("F", 1), (".", 13), (",", 2), ("T", 4)),                                              # 7   sign (15,7)
    seg(("F", 4), (".", 4), ("F", 4), (".", 8)),                                               # 8
    seg(("F", 1), (".", 10), ("F", 1), (".", 8)),                                              # 9
] + [seg(("F", 1), (".", 1), (",", 8), (".", 1), ("F", 1), (".", 8))] * 2 + [                # 10-11 paddock
    seg(("F", 1), (".", 1), (",", 8), (".", 1), ("F", 1), (".", 2), (",", 2), ("T", 4)),       # 12-15
] * 4 + [
    seg(("F", 1), (".", 10), ("F", 1), (".", 2), (",", 2), ("T", 4)),                          # 16
    seg((",", 1), ("F", 11), (".", 2), (",", 2), ("T", 4)),                                    # 17  fence over the tree tops
] + [
    seg(("T", 8), (".", 2), (",", 2), (".", 2), (",", 2), ("T", 4)),                           # 18-19
] * 2 + [
    seg(("T", 4), ("^", 2), ("L", 1), (",", 1), (".", 8), ("T", 4)),                           # 20-21
] * 2 + [
    seg(("T", 4), ("^", 2), ("L", 1), (",", 1), (".", 2), (",", 4), ("T", 6)),                 # 22
    seg(("T", 4), ("^", 2), ("L", 2), (".", 2), ("L", 4), ("T", 6)),                           # 23
    seg(("T", 4), ("^", 2), ("L", 1), (",", 1), (".", 2), (",", 4), ("T", 6)),                 # 24
    seg(("T", 4), ("^", 2), ("L", 2), (".", 2), ("L", 4), ("T", 6)),                           # 25
    seg(("T", 4), ("^", 2), ("L", 1), (",", 1), (".", 2), (",", 4), ("T", 6)),                 # 26
    seg(("T", 4), ("^", 2), ("L", 2), (".", 2), ("L", 4), ("T", 6)),                           # 27
] + [
    seg(("T", 2), (",", 6), (".", 2), (",", 2), (".", 2), ("T", 6)),                           # 28-31
] * 4 + [
    seg(("T", 2), (".", 12), ("T", 6)),                                                        # 32-34
] * 3 + [
    seg(("T", 2), ("F", 6), (".", 4), ("F", 2), ("T", 6)),                                     # 35
]
def road(x, y):
    """cells that stay sand: the east exit (rows 8-11), the x12-13 road (rows 4-19), the crossing (rows 20-21) and the south road; everything else Crystal-pale is plain ground"""
    return ((12 <= x <= 13 and 4 <= y <= 19) or (12 <= x <= 19 and 8 <= y <= 11) or (8 <= x <= 15 and 20 <= y <= 21)
            or (8 <= x <= 9 and 18 <= y <= 33) or (8 <= x <= 11 and 32 <= y <= 35))


PLAN = ["".join(("," if (c == "." and not road(x, y)) else c) for x, c in enumerate(r)) for y, r in enumerate(ROWS)]
assert len(PLAN) == H, len(PLAN)

RAW = {}
B.old_copy(39, 13, 12, 6, 4, 0, 0, RAW)          # barn  (old x13-18 / y12-15)  -> x0-5 / y0-3, doors at (2,3) (3,3)
B.old_copy(39, 20, 13, 4, 3, 6, 1, RAW)          # farmhouse (old x20-23 / y13-15) -> x6-9 / y1-3, door at (7,3)
B.old_copy(38, 20, 23, 4, 4, 6, 11, RAW)         # berry-tree light patch (old Route 38 x20-23 / y23-26), tree 479 at (7,12)
SIGN_FARM, SIGN_ROUTE, SIGN_TIPS = (9, 5), (15, 7), (5, 31)
BERRY = (7, 12)
FIXED = {SIGN_FARM: (2, (1, 0)), SIGN_ROUTE: (2, (1, 0)), SIGN_TIPS: (2, (1, 0))}
# ledge combs.  Left: vertical wall x6 y20-27 with three one-cell-deep teeth (131 over 141 + 177 cap, the old Route 39 comb); right: 176 135 135 177 x3
HAND = {(6, 20): 131, (6, 21): 133, (6, 22): 133, (6, 23): 141, (7, 23): 177, (6, 24): 131, (6, 25): 141, (7, 25): 177, (6, 26): 131, (6, 27): 141, (7, 27): 177}
for y in (23, 25, 27):
    HAND.update({(10, y): 176, (11, y): 135, (12, y): 135, (13, y): 177})
CFG = dict(name="Route39", lid="LAYOUT_ROUTE39", W=W, H=H, plan=PLAN, raw=RAW, fixed=FIXED, hand=HAND, seed=39)

MOVES = {
    "obj": {"Route39_EventScript_Norman": (13, 7), "Route39_EventScript_Ruth": (11, 19), "Route39_EventScript_Derek": (10, 22),
            "Route39_EventScript_Eugene": (13, 29), "Route39_EventScript_Jamie": (4, 22), "Route39_EventScript_Woman": (4, 29),
            "JohtoItem_Find_Tm31": (13, 6), "JohtoItem_Find_Nugget": (13, 31)},
    "bg": {"hidden_item": (5, 13), "Route39_EventScript_BerryTree1": BERRY, "Route39_EventScript_Sign3": SIGN_TIPS,
           "Route39_EventScript_Sign1": SIGN_ROUTE, "Route39_EventScript_Sign2": SIGN_FARM},
    "warp": [(7, 3), (2, 3), (3, 3)],
}


def apply_events():
    p = B.ROOT / "data/maps/Route39/map.json"
    j = json.loads(p.read_text())
    log = []
    for e in j["object_events"]:
        n = MOVES["obj"][e["script"]]
        log.append("obj %s (%d,%d) -> (%d,%d)" % (e["script"], e["x"], e["y"], n[0], n[1])); e["x"], e["y"] = n
    for e in j["bg_events"]:
        n = MOVES["bg"][e.get("script") or e["type"]]
        log.append("bg %s (%d,%d) -> (%d,%d)" % (e.get("script") or e["type"], e["x"], e["y"], n[0], n[1])); e["x"], e["y"] = n
    for e, n in zip(j["warp_events"], MOVES["warp"]):
        log.append("warp -> %s (%d,%d) -> (%d,%d)" % (e["dest_map"], e["x"], e["y"], n[0], n[1])); e["x"], e["y"] = n
    for c in j["connections"]:
        if c["direction"] == "down": log.append("conn down offset %s -> -10" % c["offset"]); c["offset"] = -10
    p.write_text(json.dumps(j, indent=2) + "\n")
    q = B.ROOT / "data/maps/OlivineCity/map.json"
    o = json.loads(q.read_text())
    for c in o["connections"]:
        if c["map"] == "MAP_ROUTE39": log.append("Olivine up offset %s -> 10" % c["offset"]); c["offset"] = 10
    q.write_text(json.dumps(o, indent=2) + "\n")
    return log


if __name__ == "__main__":
    out, left = B.run(CFG)
    fl = B.write(CFG, out)
    print("wrote %dx%d, leftover single trees %s, unseen pairs %d" % (W, H, left, len(fl)))
    for f in fl[:80]: print(" flag", f)
    if "--events" in sys.argv:
        for l in apply_events(): print(l)
