#!/usr/bin/env python3
"""Fortree gym rotating-gate puzzle model for the Hoenn reachability job (python 3.9).
Exact port of CheckForRotatingGatePuzzleCollision / RotatingGate_CanRotate / HasArm from src/rotating_gate.c (arrays parsed from the C source),
searched over (player tile, gate orientations): walking into an arm rotates the gate when nothing blocks the sweep, otherwise bumps.
  python3 -B tools_hns/reach/hoenn_gates.py            # leader + every gym trainer reachable from the door?
"""
import os, re, sys, json, struct, collections
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
C = open(ROOT + "/src/rotating_gate.c").read()
N, E, S, W = 0, 1, 2, 3
ACW, CW = 1, 2
GATE = {"GATE_ARM_NORTH": 0, "GATE_ARM_EAST": 1, "GATE_ARM_SOUTH": 2, "GATE_ARM_WEST": 3, "GATE_ROT_NONE": 255}

def parse_rot(name):
    body = re.search(r"%s\[4 \* 4\] =\n\{(.*?)\n\};" % name, C, re.S).group(1)
    out = []
    for m in re.finditer(r"GATE_ROT_(CW|ACW)\((\w+), (\d)\)|GATE_ROT_NONE", body):
        if m.group(0) == "GATE_ROT_NONE": out.append(255)
        else: out.append(((CW if m.group(1) == "CW" else ACW) << 4) | (GATE[m.group(2)] << 1) | int(m.group(3)))
    assert len(out) == 16, name
    return out
ROT = {"N": parse_rot("sRotatingGate_RotationInfoNorth"), "S": parse_rot("sRotatingGate_RotationInfoSouth"),
       "W": parse_rot("sRotatingGate_RotationInfoWest"), "E": parse_rot("sRotatingGate_RotationInfoEast")}
def parse_pos(name):
    body = re.search(r"%s\[\] = \{\n(.*?)\n\};" % name, C, re.S).group(1)
    return [(int(a), int(b)) for a, b in re.findall(r"\{ (-?\d+), (-?\d+) \}", body)]
POS = {CW: parse_pos("sRotatingGate_ArmPositionsClockwiseRotation"), ACW: parse_pos("sRotatingGate_ArmPositionsAntiClockwiseRotation")}
LAYOUT = [[int(v) for v in re.findall(r"\d", blk)] for blk in re.findall(r"\{\n((?:\s+\d, \d,\n){4})\s+\},", re.search(r"sRotatingGate_ArmLayout\[\]\[4 \* 2\] =\n\{(.*?)\n\};", C, re.S).group(1))]
SHAPES = ["L1", "L2", "L3", "L4", "T1", "T2", "T3", "T4"]
CFG = []
for m in re.finditer(r"\{\s*(\d+),\s*(\d+), GATE_SHAPE_(\w+), GATE_ORIENTATION_(\d+)\}", re.search(r"sRotatingGate_FortreePuzzleConfig\[\] =\n\{(.*?)\n\};", C, re.S).group(1)):
    CFG.append((int(m.group(1)), int(m.group(2)), SHAPES.index(m.group(3)), int(m.group(4)) // 90))

def can_rotate(gi, rot, orient, coll):
    x, y, shape, _ = CFG[gi]
    o = orient[gi]
    for i in range(4):
        for j in range(2):
            if LAYOUT[shape][2 * i + j]:
                ap = POS[rot][2 * ((o + i) % 4) + j]
                if coll(x + ap[0], y + ap[1]): return False
    return True

def has_arm(gi, arm_info, orient):
    arm, long_ = arm_info // 2, arm_info % 2
    return LAYOUT[CFG[gi][2]][((arm - orient[gi] + 4) % 4) * 2 + long_]

def step(direction, x, y, orient, coll):
    """CheckForRotatingGatePuzzleCollision: -> (blocked, new_orient)"""
    for i, (gx, gy, shape, _) in enumerate(CFG):
        if gx - 2 <= x <= gx + 1 and gy - 2 <= y <= gy + 1:
            info = ROT[direction][(y - gy + 2) * 4 + (x - gx + 2)]
            if info != 255:
                rot, arm = info >> 4, info & 15
                if has_arm(i, arm, orient):
                    if can_rotate(i, rot, orient, coll):
                        o = list(orient); o[i] = (o[i] - 1) % 4 if rot == ACW else (o[i] + 1) % 4
                        return False, tuple(o)
                    return True, orient
    return False, orient

def load(name="FortreeCity_Gym"):
    d = json.load(open("%s/data/maps/%s/map.json" % (ROOT, name)))
    L = {l["id"]: l for l in json.load(open(ROOT + "/data/layouts/layouts.json"))["layouts"] if l.get("id")}[d["layout"]]
    w, h = L["width"], L["height"]
    b = struct.unpack("<%dH" % (w * h), open(ROOT + "/" + L["blockdata_filepath"], "rb").read())
    return d, w, h, b

def solve(extra_block=(), verbose=True):
    d, w, h, b = load()
    coll = lambda x, y: not (0 <= x < w and 0 <= y < h) or ((b[y * w + x] >> 10) & 3) != 0
    npc = {(o["x"], o["y"]) for o in d["object_events"]}
    warps = {(wv["x"], wv["y"]) for wv in d["warp_events"]}
    start = (15, 23)
    o0 = tuple(c[3] for c in CFG)
    DIRS = {"N": (0, -1), "S": (0, 1), "W": (-1, 0), "E": (1, 0)}
    seen = {(start, o0): None}; q = collections.deque([(start, o0)])
    tiles = collections.defaultdict(set)    # tile -> set of orientations it was reached with
    while q:
        (p, o) = q.popleft()
        tiles[p].add(o)
        for dn, (dx, dy) in DIRS.items():
            nx, ny = p[0] + dx, p[1] + dy
            if coll(nx, ny) or (nx, ny) in npc or (nx, ny) in warps: continue
            blocked, no = step(dn, nx, ny, o, coll)
            if blocked: continue
            st = ((nx, ny), no)
            if st not in seen:
                seen[st] = (p, o); q.append(st)
    return d, tiles, seen, o0

def plan(start, orient, goals, npc, name="FortreeCity_Gym"):
    """shortest list of key directions ('N','S','E','W') from tile `start` with gate orientations `orient` (tuple) to any tile in `goals`; npc = blocked tiles"""
    d, w, h, b = load(name)
    coll = lambda x, y: not (0 <= x < w and 0 <= y < h) or ((b[y * w + x] >> 10) & 3) != 0
    warps = {(wv["x"], wv["y"]) for wv in d["warp_events"]}
    DIRS = {"N": (0, -1), "S": (0, 1), "W": (-1, 0), "E": (1, 0)}
    st0 = (tuple(start), tuple(orient)); par = {st0: None}; q = collections.deque([st0])
    while q:
        cur = q.popleft(); (p_, o) = cur
        if p_ in goals:
            out = []
            while par[cur] is not None:
                prev, dn = par[cur]; out.append(dn); cur = prev
            return out[::-1]
        for dn, (dx, dy) in DIRS.items():
            nx, ny = p_[0] + dx, p_[1] + dy
            if coll(nx, ny) or (nx, ny) in npc or (nx, ny) in warps: continue
            blocked, no = step(dn, nx, ny, o, coll)
            if blocked: continue
            st = ((nx, ny), no)
            if st not in par: par[st] = (cur, dn); q.append(st)
    return None

if __name__ == "__main__":
    d, tiles, seen, o0 = solve()
    print("gates", len(CFG), "initial orientations", o0, "reachable states", len(seen), "tiles", len(tiles))
    ok = True
    for o in d["object_events"]:
        if o["graphics_id"] in ("OBJ_EVENT_GFX_ITEM_BALL",): continue
        t = (o["x"], o["y"]); nb = [(t[0] + dx, t[1] + dy) for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0))]
        r = any(n in tiles for n in nb)
        ok &= r
        print("%-40s %-8s %s" % (o["script"].split("EventScript_")[-1], t, "REACHABLE" if r else "UNREACHABLE"))
    print("ALL REACHABLE" if ok else "SOME UNREACHABLE")
    sys.exit(0 if ok else 1)
