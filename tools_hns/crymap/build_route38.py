#!/usr/bin/env python3
"""Rebuild Route 38 (LAYOUT_ROUTE38) in Crystal's shape: 40x18 steps, same path / trees / fences / ledges / grass; see crybuild.py for the approach.
Deviations from Crystal's grid (our trees are 2x2 groups, and a pale pocket enclosed by fence + trees cannot exist):
  left ring: the fenced tree pockets at x0-3 become plain 4-wide tree blocks (rows 0-7 and 12-17), no col-3 fence
  tree parity: row 2 x16-25 is ground (Crystal trees there), rows 4-5 x26-33 and x24-29 row 13 follow the 2x2 tree groups
  gate: the Ecruteak gate building is our own 6-wide HnS gate (copied from the pre-rebuild layout), door at (33,8) instead of Crystal's (35,8)"""
import json, sys
from pathlib import Path
import crybuild as B

W, H = 40, 18
def seg(*parts):
    s = "".join(c * n for c, n in parts)
    assert len(s) == W, (len(s), s)
    return s


PLAN = [
    seg(("T", 4), ("F", 12), ("T", 24)),                                                               # 0
    seg(("T", 4), (".", 12), ("T", 24)),                                                               # 1
    seg(("T", 4), (".", 2), ("T", 8), (",", 12), ("T", 14)),                                           # 2
    seg(("T", 4), (".", 2), ("T", 8), (",", 12), ("T", 14)),                                           # 3
    seg(("T", 4), (".", 2), ("^", 8), (",", 4), ("T", 6), (",", 2), ("T", 6), (",", 8)),               # 4
    seg(("T", 4), (".", 2), ("^", 8), (",", 4), ("T", 6), (",", 2), ("T", 6), (",", 1), (".", 7)),               # 5  x33-39 = building roof (raw)
    seg(("T", 4), (".", 2), ("T", 2), ("^", 2), ("T", 6), ("^", 14), (",", 3), (".", 7)),              # 6
    seg(("T", 4), (".", 2), ("T", 2), ("^", 2), ("T", 6), ("^", 14), (".", 3), (".", 7)),              # 7
    seg((".", 6), ("T", 2), ("^", 2), ("L", 1), (",", 4), ("F", 15), (".", 3), (".", 7)),              # 8  door (33,8) raw
    seg((".", 6), ("T", 2), ("^", 2), ("L", 1), (",", 4), ("F", 1), (".", 17), (".", 7)),              # 9
    seg((".", 7), ("L", 1), ("^", 2), ("L", 1), (",", 4), ("F", 1), (".", 17), (",", 1), ("T", 6)),              # 10
    seg((".", 7), ("L", 1), ("^", 2), ("L", 1), (",", 4), ("F", 1), (".", 2), ("F", 10), (".", 2), ("F", 4), ("T", 6)),   # 11
    seg(("T", 4), (".", 3), ("L", 1), ("^", 2), ("L", 1), (",", 10), ("L", 1), (".", 2), (",", 6), ("T", 10)),           # 12
    seg(("T", 4), (".", 1), (",", 1), (".", 1), ("L", 1), ("^", 2), ("L", 12), (".", 2), (",", 6), ("T", 10)),           # 13  (5,13) sign
    seg(("T", 4), (".", 3), ("L", 1), (",", 4), (".", 12), ("T", 16)),                                 # 14
    seg(("T", 4), ("L", 4), (",", 4), (".", 2), ("F", 10), ("T", 16)),                                 # 15
    seg(("T", 4), (".", 10), ("T", 26)),                                                               # 16
    seg(("T", 4), ("F", 10), ("T", 26)),                                                               # 17
]
assert len(PLAN) == H

# pre-rebuild Route 38 gate: old x43..49 / y13..17 -> new x33..39 / y5..9 (door tile 840 at old (43,16) -> (33,8))
RAW = {}
B.old_copy(38, 43, 13, 7, 5, 33, 5, RAW)
RAW[(33, 5)] = 9 | (0 << 10) | (3 << 12)               # old (43,13) was the bottom-right tree half; plain ground here
SIGN_GATE = (31, 6)
SIGN_TIPS = (5, 13)
BERRY = (12, 10)
B.old_copy(38, 20, 23, 4, 4, 11, 9, RAW)             # the old berry-tree light patch (4x4, tree 479 at old (21,24)) -> x11-14 / y9-12
FIXED = {SIGN_GATE: (2, (1, 0)), SIGN_TIPS: (2, (1, 0)), BERRY: (479, (1, 0))}
CFG = dict(name="Route38", lid="LAYOUT_ROUTE38", W=W, H=H, plan=PLAN, raw=RAW, fixed=FIXED, seed=38)

# events: old -> new (Crystal coordinates; Crystal's own x,y for the same object)
MOVES = {
    "obj": {"Route38_EventScript_Chad": (4, 1), "Route38_EventScript_Dana": (15, 3), "Route38_EventScript_Toby": (12, 15),
            "Route38_EventScript_Valerie": (19, 9), "Route38_EventScript_Harry": (24, 5), "Route38_EventScript_Olivia": (5, 8),
            "JohtoItem_Find_LaxIncense": (9, 15)},
    "bg": {"Route38_EventScript_BerryTree1": BERRY, "Route38_EventScript_Sign1": SIGN_GATE, "Route38_EventScript_Sign2": SIGN_TIPS},
    "warp": [(33, 8)],
}


def apply_events():
    p = B.ROOT / "data/maps/Route38/map.json"
    j = json.loads(p.read_text())
    log = []
    for e in j["object_events"]:
        n = MOVES["obj"][e["script"]]
        log.append("obj %s (%d,%d) -> (%d,%d)" % (e["script"], e["x"], e["y"], n[0], n[1])); e["x"], e["y"] = n
    for e in j["bg_events"]:
        n = MOVES["bg"][e["script"]]
        log.append("bg %s (%d,%d) -> (%d,%d)" % (e["script"], e["x"], e["y"], n[0], n[1])); e["x"], e["y"] = n
    for e, n in zip(j["warp_events"], MOVES["warp"]):
        log.append("warp -> %s (%d,%d) -> (%d,%d)" % (e["dest_map"], e["x"], e["y"], n[0], n[1])); e["x"], e["y"] = n
    p.write_text(json.dumps(j, indent=2) + "\n")
    return log


if __name__ == "__main__":
    out, left = B.run(CFG)
    fl = B.write(CFG, out)
    print("wrote %dx%d, leftover single trees %s, unseen pairs %d" % (W, H, left, len(fl)))
    for f in fl[:60]: print(" flag", f)
    if "--events" in sys.argv:
        for l in apply_events(): print(l)
