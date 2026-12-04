#!/usr/bin/env python3
"""Trick House solvability model (v3-trick-house).  Python 3.9, no dependencies.
Loads the BUILT puzzle map (map.json + layout + converted tileset behaviours) and searches the real state space of each puzzle with the engine's own rules,
so "each puzzle's scroll and exit are reachable when solved" is a computed fact, not an assumption:
  P1 cut trees (HM obstacles are removable with the Machete)        P2 four door-opening buttons (state: pressed mask)
  P3 four toggle buttons that swap the red/blue doors (state: parity) P4 Sokoban over the 10 Strength boulders (Push Brace)
  P5 five Mechadoll quiz gates (state: per-doll trigger tile)       P6 rotating gates (reuses the Fortree model, hoenn_gates.py logic)
  P7 four colour buttons that shift the objects riding the arrow loops                P8 ice (slide until blocked)
Each solve(n) returns a dict(ok, scroll_keys, exit_keys, ...) with key strings (u/d/l/r, 'A' = interact) that tools_hns/htrick/harness/run_trick.py
executes in the emulator.  Run: python3 -B tools_hns/htrick/model.py [N ...]"""
import json, re, struct, sys, collections
from pathlib import Path
HERE = Path(__file__).resolve().parent
WT = HERE.parent.parent
DIRS = {"u": (0, -1), "d": (0, 1), "l": (-1, 0), "r": (1, 0)}
OPP = {"u": "d", "d": "u", "l": "r", "r": "l"}
SLIP, WALK = 0x48, {0x40: "r", 0x41: "l", 0x42: "u", 0x43: "d"}
SLIDE = {0x44: "r", 0x45: "l", 0x46: "u", 0x47: "d"}


def u16s(p):
    b = Path(p).read_bytes()
    return struct.unpack("<%dH" % (len(b) // 2), b)


def u32s(p):
    b = Path(p).read_bytes()
    return struct.unpack("<%dI" % (len(b) // 4), b)


class Puz:
    def __init__(self, n):
        self.n = n
        self.name = "Route110_TrickHousePuzzle%d" % n
        mj = json.loads((WT / "data/maps" / self.name / "map.json").read_text())
        L = {l["id"]: l for l in json.loads((WT / "data/layouts/layouts.json").read_text())["layouts"] if l.get("id")}
        l = L[mj["layout"]]
        self.W, self.H = l["width"], l["height"]
        blk = u16s(WT / l["blockdata_filepath"])
        prim = u32s(WT / "data/tilesets/primary/hoenn_int_building/metatile_attributes.bin")
        sec = u32s(WT / "data/tilesets/secondary/hoenn_int_trick_house_puzzle_building/metatile_attributes.bin")
        self.id = [[blk[y * self.W + x] & 0x3FF for x in range(self.W)] for y in range(self.H)]
        self.col = [[(blk[y * self.W + x] >> 10) & 3 for x in range(self.W)] for y in range(self.H)]
        self.beh = [[(prim[i] if i < 640 else sec[i - 640]) & 0x1FF for i in self.id[y]] for y in range(self.H)]
        self.objs = mj["object_events"]
        self.warps = {(w["x"], w["y"]): w for w in mj["warp_events"]}
        self.trig = {(c["x"], c["y"]): c["script"] for c in mj["coord_events"]}
        self.signs = {(b["x"], b["y"]): b["script"] for b in mj["bg_events"]}
        self.start = (mj["warp_events"][0]["x"], mj["warp_events"][0]["y"])
        self.exit = next((w["x"], w["y"]) for w in mj["warp_events"] if w["dest_map"].endswith("TRICK_HOUSE_END"))
        self.scroll = next(iter(self.signs))
        self.script = (WT / "data/maps" / self.name / "scripts.inc").read_text()
        self.static = {}
        self.removable = set()
        for o in self.objs:
            g = o["graphics_id"]
            p = (o["x"], o["y"])
            if g == "OBJ_EVENT_GFX_CUT_TREE" or g == "OBJ_EVENT_GFX_ROCK_SMASH_ROCK":
                self.removable.add(p)          # Machete / Pickaxe: a gated HM obstacle, removable once (bag + badge count are guaranteed by the gate)
            elif g == "OBJ_EVENT_GFX_PUSHABLE_BOULDER":
                pass
            elif g == "OBJ_EVENT_GFX_ITEM_BALL":
                self.static[p] = "item"
            else:
                self.static[p] = "npc"

    def setmetatiles(self, label):
        """[(x, y, imp)] of the setmetatile lines of an OnLoad-style script label (collision after the call)"""
        m = re.search(r"^%s::?\n((?:[ \t]+.*\n|\n)*)" % re.escape(label), self.script, re.M)
        return [(int(a), int(b), c == "TRUE") for a, b, c in re.findall(r"setmetatile\s+(\d+),\s*(\d+),\s*\d+,\s*(TRUE|FALSE)", m.group(1))]

    def inb(self, x, y):
        return 0 <= x < self.W and 0 <= y < self.H

    def passable(self, x, y, colov=None):
        if not self.inb(x, y):
            return False
        c = colov.get((x, y), self.col[y][x]) if colov else self.col[y][x]
        return not c

    def stairs_open(self, colov):
        return True


def bfs(start, succ, goal):
    """generic BFS: succ(state) -> [(state2, key)]; goal(state) -> bool; returns (state, keys) or None"""
    par = {start: None}
    q = collections.deque([start])
    while q:
        s = q.popleft()
        if goal(s):
            keys = []
            while par[s]:
                s, k = par[s]
                keys.append(k)
            return keys[::-1]
        for s2, k in succ(s):
            if s2 not in par:
                par[s2] = (s, k)
                q.append(s2)
    return None


def interact_goal(P, tgt):
    """standing next to tgt and facing it: returns the (x, y, dir) list"""
    out = []
    for k, (dx, dy) in DIRS.items():
        out.append((tgt[0] - dx, tgt[1] - dy, k))
    return out


# --------------------------------------------------------------------------------------------------------------------- walking engine
def walk_step(P, x, y, k, colov, blockers, slip=True):
    """one key press from (x, y): returns the new standing tile (after sliding) or None when blocked"""
    dx, dy = DIRS[k]
    nx, ny = x + dx, y + dy
    if not P.passable(nx, ny, colov) or (nx, ny) in blockers:
        return None
    if (nx, ny) in P.warps and (nx, ny) != P.exit:
        return None
    x, y = nx, ny
    seen = 0
    while slip and P.beh[y][x] == SLIP:
        tx, ty = x + dx, y + dy
        if not P.passable(tx, ty, colov) or (tx, ty) in blockers or ((tx, ty) in P.warps and (tx, ty) != P.exit):
            break
        x, y = tx, ty
        seen += 1
        if seen > 60:
            break
    return (x, y)


def blockers_static(P, removed=()):
    b = set(p for p in P.static)
    b |= set(p for p in P.removable if p not in removed)
    return b


def facing_goal(P, tgt):
    goals = {(tx - dx, ty - dy): k for k, (dx, dy) in DIRS.items() for tx, ty in [tgt]}
    return goals


def finish(P, path_to_scroll, path_after):
    return {"ok": path_to_scroll is not None and path_after is not None, "scroll_keys": path_to_scroll, "exit_keys": path_after}


# --------------------------------------------------------------------------------------------------------------------- per-puzzle solvers
def solve_plain(P, extra_removed=True):
    """P1 / P8: no scripted state (cut trees / rocks removable, ice slides)"""
    blk = blockers_static(P, removed=P.removable)
    colov = {}
    start = P.start

    def succ_pos(s):
        x, y = s
        out = []
        for k in "udlr":
            r = walk_step(P, x, y, k, colov, blk)
            if r:
                out.append((r, k))
        return out
    tgts = facing_goal(P, P.scroll)
    # to the scroll: stand on a neighbour tile and then face the scroll with a key that does not move (the wall)
    def goal_s(s):
        return s in tgts

    p1 = bfs(start, succ_pos, goal_s)
    if p1 is None:
        return finish(P, None, None)
    # the key that faces the scroll: stepping into it does not move (scroll tile is a wall) -> key from the neighbour
    s = start
    for k in p1:
        s = walk_step(P, s[0], s[1], k, colov, blk)
    face = tgts[s]
    p1 = p1 + [face, "A"]
    p2 = bfs(s, succ_pos, lambda t: t == (P.exit[0], P.exit[1] + 1))
    return finish(P, p1, (p2 or []) + ["u"] if p2 is not None else None)


def solve_buttons2(P):
    """P2: stepping on button i opens its door (setmetatile ... FALSE)"""
    btn = {}
    for (x, y), sc in P.trig.items():
        i = int(re.search(r"Button(\d)$", sc).group(1))
        btn[(x, y)] = P.setmetatiles("%s_EventScript_PressButton%d" % (P.name, i))
    blk = blockers_static(P)
    base = {}

    def colov_of(mask):
        co = {}
        for bi, ((bx, by), edits) in enumerate(sorted(btn.items())):
            if mask >> bi & 1:
                for x, y, imp in edits:
                    co[(x, y)] = 1 if imp else 0
        return co
    order = sorted(btn)

    def succ(s):
        x, y, mask = s
        co = colov_of(mask)
        out = []
        for k in "udlr":
            r = walk_step(P, x, y, k, co, blk)
            if r:
                m2 = mask
                if r in btn:
                    m2 |= 1 << order.index(r)
                out.append(((r[0], r[1], m2), k))
        return out
    tg = facing_goal(P, P.scroll)
    p1 = bfs((P.start[0], P.start[1], 0), succ, lambda s: (s[0], s[1]) in tg)
    if p1 is None:
        return finish(P, None, None)
    s = (P.start[0], P.start[1], 0)
    for k in p1:
        s = [t for t, kk in succ(s) if kk == k][0]
    p1 = p1 + [tg[(s[0], s[1])], "A"]
    p2 = bfs(s, succ, lambda t: (t[0], t[1]) == (P.exit[0], P.exit[1] + 1))
    return finish(P, p1, p2 + ["u"] if p2 is not None else None)


def solve_toggle3(P):
    """P3: the four buttons toggle the two door sets (state 0 = SetDoorsState0 at load); rocks are Rock Smash (removable)"""
    btn = {(x, y): sc for (x, y), sc in P.trig.items()}
    E0 = P.setmetatiles("%s_EventScript_SetDoorsState0" % P.name)
    E1 = P.setmetatiles("%s_EventScript_SetDoorsState1" % P.name)
    blk = blockers_static(P, removed=P.removable)
    cos = []
    for E in (E0, E1):
        cos.append({(x, y): (1 if imp else 0) for x, y, imp in E})

    def succ(s):
        x, y, par, last = s   # the ROM latches the last button pressed: stepping on it again does nothing
        out = []
        for k in "udlr":
            r = walk_step(P, x, y, k, cos[par], blk)
            if r:
                hit = (r[0], r[1]) in btn
                p2 = par ^ 1 if hit and last != (r[0], r[1]) else par
                out.append(((r[0], r[1], p2, (r[0], r[1]) if hit else last), k))
        return out
    tg = facing_goal(P, P.scroll)
    st = (P.start[0], P.start[1], 0, None)
    p1 = bfs(st, succ, lambda s: (s[0], s[1]) in tg)
    if p1 is None:
        return finish(P, None, None)
    s = st
    for k in p1:
        s = [t for t, kk in succ(s) if kk == k][0]
    p1 = p1 + [tg[(s[0], s[1])], "A"]
    p2 = bfs(s, succ, lambda t: (t[0], t[1]) == (P.exit[0], P.exit[1] + 1))
    return finish(P, p1, p2 + ["u"] if p2 is not None else None)


def solve_sokoban(P, limit=3000000):
    """P4: the 10 Strength boulders are pushed one tile (no pulling, boulders block each other and everything solid); the scroll is wall-mounted"""
    boulders = tuple(sorted((o["x"], o["y"]) for o in P.objs if o["graphics_id"] == "OBJ_EVENT_GFX_PUSHABLE_BOULDER"))
    stat = set(P.static)
    tg = facing_goal(P, P.scroll)
    start = (P.start[0], P.start[1], boulders)

    def free(x, y, bs):
        return P.passable(x, y) and (x, y) not in stat and (x, y) not in bs and not ((x, y) in P.warps and (x, y) != P.exit)

    def succ(s):
        x, y, bs = s
        out = []
        for k in "udlr":
            dx, dy = DIRS[k]
            nx, ny = x + dx, y + dy
            if (nx, ny) in bs:
                bx, by = nx + dx, ny + dy
                if free(bx, by, bs) and not (P.beh[by][bx] in (0x48,)):
                    nb = tuple(sorted([b if b != (nx, ny) else (bx, by) for b in bs]))
                    out.append(((nx, ny, nb), k))
            elif free(nx, ny, bs):
                out.append(((nx, ny, bs), k))
        return out
    # state space can be large: BFS with a cap, goal = standing on a scroll-adjacent tile
    par = {start: None}
    q = collections.deque([start])
    found = None
    while q and len(par) < limit:
        s = q.popleft()
        if (s[0], s[1]) in tg:
            found = s
            break
        for s2, k in succ(s):
            if s2 not in par:
                par[s2] = (s, k)
                q.append(s2)
    if found is None:
        return {"ok": False, "scroll_keys": None, "exit_keys": None, "explored": len(par)}
    keys = []
    s = found
    while par[s]:
        s, k = par[s]
        keys.append(k)
    p1 = keys[::-1] + [tg[(found[0], found[1])], "A"]
    # exit: from here, the stairs are open; search on
    par = {found: None}
    q = collections.deque([found])
    fe = None
    while q and len(par) < limit:
        s = q.popleft()
        if (s[0], s[1]) == (P.exit[0], P.exit[1] + 1):
            fe = s
            break
        for s2, k in succ(s):
            if s2 not in par:
                par[s2] = (s, k)
                q.append(s2)
    p2 = None
    if fe:
        keys = []
        s = fe
        while par[s]:
            s, k = par[s]
            keys.append(k)
        p2 = keys[::-1] + ["u"]
    return {"ok": p2 is not None, "scroll_keys": p1, "exit_keys": p2, "explored": len(par)}


DOLLS = {}


def solve_dolls(P):
    """P5: each doll starts on its tile (blocks it); the first trigger tile the player steps on for that doll makes it walk TEMP_9 tiles toward the player
    (left for dolls 1, 3, 4 and 5; right for doll 2); the quiz is answered correctly.  state = (x, y, offsets of the 5 dolls (-1 = untriggered))"""
    dolls = {}
    for o in P.objs:
        m = re.search(r"Mechadoll(\d)$", o["script"])
        if m:
            dolls[int(m.group(1))] = (o["x"], o["y"], o["movement_type"])
    trigs = {}
    for (x, y), sc in P.trig.items():
        m = re.search(r"Mechadoll(\d)Trigger(\d)$", sc)
        trigs[(x, y)] = (int(m.group(1)), int(m.group(2)))
    dirs = {d: ("l" if mv.endswith("LEFT") else "r") for d, (x, y, mv) in dolls.items()}

    def pos(d, off):
        x, y, mv = dolls[d]
        dx = DIRS[dirs[d]][0]
        return (x + dx * off, y) if off >= 0 else (x, y)

    def succ(s):
        x, y, offs = s
        out = []
        blk = set(pos(d, offs[d - 1]) for d in dolls)
        for k in "udlr":
            r = walk_step(P, x, y, k, None, blk | set(P.static))
            if r:
                o2 = offs
                if r in trigs:
                    d, t = trigs[r]
                    if offs[d - 1] < 0:
                        o2 = tuple(t if i == d - 1 else v for i, v in enumerate(offs))
                out.append(((r[0], r[1], o2), k))
        return out
    tg = facing_goal(P, P.scroll)
    st = (P.start[0], P.start[1], (-1,) * 5)
    p1 = bfs(st, succ, lambda s: (s[0], s[1]) in tg)
    if p1 is None:
        return {"ok": False, "scroll_keys": None, "exit_keys": None}
    s = st
    for k in p1:
        s = [t for t, kk in succ(s) if kk == k][0]
    p1 = p1 + [tg[(s[0], s[1])], "A"]
    p2 = bfs(s, succ, lambda t: (t[0], t[1]) == (P.exit[0], P.exit[1] + 1))
    return {"ok": p2 is not None, "scroll_keys": p1, "exit_keys": p2 + ["u"] if p2 is not None else None}


def solve_gates(P):
    """P6: rotating gates, the exact engine rules (hoenn_gates.py port of CheckForRotatingGatePuzzleCollision) with the Trick House gate table"""
    sys.path.insert(0, str(WT / "tools_hns/reach"))
    import hoenn_gates as HG
    C = open(WT / "src/rotating_gate.c").read()
    body = re.search(r"sRotatingGate_TrickHousePuzzleConfig\[\] =\n\{(.*?)\n\};", C, re.S).group(1)
    HG.CFG = [(int(m.group(1)), int(m.group(2)), HG.SHAPES.index(m.group(3)), int(m.group(4)) // 90)
              for m in re.finditer(r"\{\s*(\d+),\s*(\d+), GATE_SHAPE_(\w+), GATE_ORIENTATION_(\d+)\}", body)]
    coll = lambda x, y: not P.inb(x, y) or P.col[y][x] != 0
    blk = blockers_static(P)
    dn = {"u": "N", "d": "S", "l": "W", "r": "E"}
    o0 = tuple(c[3] for c in HG.CFG)

    def succ(st):
        (x, y), o = st
        out = []
        for k in "udlr":
            dx, dy = DIRS[k]
            nx, ny = x + dx, y + dy
            if coll(nx, ny) or (nx, ny) in blk or ((nx, ny) in P.warps and (nx, ny) != P.exit):
                continue
            blocked, no = HG.step(dn[k], nx, ny, o, coll)
            if blocked:
                continue
            out.append((((nx, ny), no), k))
        return out
    tg = facing_goal(P, P.scroll)
    st = (P.start, o0)
    p1 = bfs(st, succ, lambda s: s[0] in tg)
    if p1 is None:
        return {"ok": False, "scroll_keys": None, "exit_keys": None, "gates": len(HG.CFG)}
    s = st
    for k in p1:
        s = [t for t, kk in succ(s) if kk == k][0]
    p1 = p1 + [tg[s[0]], "A"]
    p2 = bfs(s, succ, lambda t: t[0] == (P.exit[0], P.exit[1] + 1))
    return {"ok": p2 is not None, "scroll_keys": p1, "exit_keys": p2 + ["u"] if p2 is not None else None, "gates": len(HG.CFG)}


def solve_arrows(P):
    """P7: the colour buttons shift every object that stands on that colour's arrow metatile one tile along its arrow (MoveRotatingTileObjects);
    warp pads teleport (pairs from the warp events).  state = (player tile, tuple of object tiles)"""
    ARROW0 = 0x298 + 128           # yellow right; row n (colour) = +8*n, arrow = +0 right, +1 down, +2 left, +3 up
    mv = [(o["x"], o["y"]) for o in P.objs if o["graphics_id"] in ("OBJ_EVENT_GFX_TRICK_HOUSE_STATUE",) or o.get("trainer_type") == "TRAINER_TYPE_NORMAL"]
    mv = tuple(mv)
    items = set(p for p, k in P.static.items() if k == "item")
    fixed = set(p for p, k in P.static.items() if k == "npc") - set(mv)
    colour = {}
    for (x, y), sc in P.trig.items():
        colour[(x, y)] = ["Yellow", "Blue", "Green", "Purple", "Red"].index(re.search(r"EventScript_(\w+)Button$", sc).group(1))
    pair = {}
    wl = list(json.loads((WT / "data/maps" / P.name / "map.json").read_text())["warp_events"])
    for i, w in enumerate(wl):
        if w["dest_map"].endswith("PUZZLE7"):
            d = wl[int(w["dest_warp_id"])]
            pair[(w["x"], w["y"])] = (d["x"], d["y"])
    shift = {0: (1, 0), 1: (0, 1), 2: (-1, 0), 3: (0, -1)}

    def press(objs, c):
        out = []
        for (x, y) in objs:
            m = P.id[y][x]
            row, tn = (m - ARROW0) // 8, (m - ARROW0) % 8
            if m >= ARROW0 and row == c and tn < 4:
                dx, dy = shift[tn]
                out.append((x + dx, y + dy))
            else:
                out.append((x, y))
        return tuple(out)

    def succ(st):
        (x, y), objs = st
        out = []
        occ = set(objs) | fixed | items
        for k in "udlr":
            dx, dy = DIRS[k]
            nx, ny = x + dx, y + dy
            if not P.passable(nx, ny) or (nx, ny) in occ:
                continue
            if (nx, ny) == P.exit:
                continue
            o2 = objs
            if (nx, ny) in colour:
                o2 = press(objs, colour[(nx, ny)])
            pos = pair.get((nx, ny), (nx, ny))
            if (nx, ny) in P.warps and (nx, ny) not in pair and (nx, ny) != P.exit:
                continue
            out.append(((pos, o2), k))
        return out
    tg = facing_goal(P, P.scroll)
    st = (P.start, mv)
    p1 = bfs(st, succ, lambda s: s[0] in tg)
    if p1 is None:
        return {"ok": False, "scroll_keys": None, "exit_keys": None, "objects": len(mv)}
    s = st
    for k in p1:
        s = [t for t, kk in succ(s) if kk == k][0]
    p1 = p1 + [tg[s[0]], "A"]

    def succ2(st):
        r = list(succ(st))
        (x, y), objs = st
        occ = set(objs) | fixed | items
        return r
    p2 = bfs(s, succ2, lambda t: t[0] == (P.exit[0], P.exit[1] + 1))
    return {"ok": p2 is not None, "scroll_keys": p1, "exit_keys": p2 + ["u"] if p2 is not None else None, "objects": len(mv)}



def solve(n):
    P = Puz(n)
    if n in (1, 8):
        return solve_plain(P)
    if n == 2:
        return solve_buttons2(P)
    if n == 3:
        return solve_toggle3(P)
    if n == 4:
        return solve_sokoban(P)
    if n == 5:
        return solve_dolls(P)
    if n == 6:
        return solve_gates(P)
    if n == 7:
        return solve_arrows(P)
    return {"ok": None, "note": "no model yet"}


if __name__ == "__main__":
    for a in (sys.argv[1:] or [str(i) for i in range(1, 9)]):
        r = solve(int(a))
        print("P%s" % a, "OK" if r["ok"] else "UNSOLVED" if r["ok"] is False else "-", (len("".join(r["scroll_keys"] or [])) if r.get("scroll_keys") else None),
              (len("".join(r["exit_keys"] or [])) if r.get("exit_keys") else None), {k: v for k, v in r.items() if k not in ("scroll_keys", "exit_keys", "ok")})
