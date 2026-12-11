#!/usr/bin/env python3
"""Scene framing lint (Python 3.9): scripted scenes whose action happens off the 15x10 GBA view, and trigger scenes whose
speaker never visibly reacts.

CHECK 1 - off-screen movement.  For every map script that runs `applymovement` on an object other than the player, the script is
simulated from every way it can start (coord_event tile, each warp landing tile for ON_FRAME / ON_TRANSITION / ON_LOAD scripts, the
four neighbours of the NPC or sign for talk scripts).  The simulation follows goto / call / goto_if_* / call_if_* / switch cases (both
branches), tracks the player's tile (applymovement on the player), the camera (special SpawnCameraObject / RemoveCameraObject,
applymovement on OBJ_EVENT_ID_CAMERA / LOCALID_CAMERA) and every object's tile (map.json start, setobjectxy[perm], movements), and
expands each movement into the tiles it visits.  The visible window is x-7..x+7, y-4..y+5 around the camera (the player when no camera
object exists).  Findings:
  HIGH   every tile the object visits is outside the window and the object really moves (walk / jump / slide step), from a start
         tile that is certain (coord event, a real warp landing, or all four talk neighbours agree).  A release gate.
  MEDIUM same, but only some of the possible start tiles show it, or the object does not move (turn / hop in place only).
  HIGH   (end-point rule) an object's movement ENDS off screen and the object is then removed (removeobject) while still off
         screen, or a script beat follows (message box / movement of another object) while it is off screen and the walk's last
         tile was visible at the start (the object left the view mid-scene).  Certain start tile required, as above.
  MEDIUM an object's movement ends off screen with more than one tile of its path (the end) off screen, or the end-point beat
         above from an uncertain start tile.
  LOW    the object starts off screen and walks into view (normal for an NPC arriving), or the start tile is a guess.
CHECK 2 - silent speaker.  A trigger script (coord_event, or ON_FRAME / ON_TRANSITION) that shows an NPC line ("NAME: ...") before any
non-player object has done anything visible (applymovement / turnobject on an NPC, an emote, SE_PIN).  HIGH when the script has no
NPC action at all before the line.

Known limits: objects created by other maps' scripts, VAR-dependent targets other than VAR_LAST_TALKED, scenes driven from C
(special functions) and trainer-sight approaches are not simulated; concurrent movements are evaluated one after another; the
player's landing tile after a connection (map edge) is not modelled.

Ignore list: tools_hns/scene_framing_ignore.json  [{"map": "...", "label": "...", "object": "...", "reason": "..."}] ("*" = any).
Exit status 1 on any HIGH finding not on the ignore list.  Writes planning/scene_framing_audit.md (use --no-report to skip).
Usage: check_scene_framing.py [--map NAME ...] [--no-report] [--verbose]"""
import fnmatch, json, re, struct, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WX, WUP, WDOWN = 7, 4, 5          # visible tiles around the camera: x-7..x+7, y-4..y+5
DIRS = {"up": (0, -1), "down": (0, 1), "left": (-1, 0), "right": (1, 0)}
PLAYER_IDS = {"OBJ_EVENT_ID_PLAYER", "LOCALID_PLAYER", "0xFF", "255"}
CAMERA_IDS = {"OBJ_EVENT_ID_CAMERA", "LOCALID_CAMERA", "127"}
IGNORE_PATH = ROOT / "tools_hns" / "scene_framing_ignore.json"
REPORT_PATH = ROOT / "planning" / "scene_framing_audit.md"
MAX_DEPTH = 40


# ----------------------------------------------------------------------------------------------------------- parsing
LABEL_RE = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*)::?\s*$")


class Scripts:
    def __init__(self):
        self.blocks = {}      # label -> [(cmd, [args], lineno, file)]
        self.nxt = {}         # label -> next label in the same file (fall through)
        self.texts = {}       # label -> concatenated .string text
        self.where = {}
        for p in sorted((ROOT / "data/maps").glob("*/scripts.inc")) + sorted((ROOT / "data/scripts").glob("*.inc")):
            self._parse(p)

    def _parse(self, p):
        cur, prev = None, None
        for n, raw in enumerate(p.read_text(errors="replace").splitlines(), 1):
            line = raw.rstrip()
            st = line.strip()
            if not st or st.startswith("@"):
                continue
            m = LABEL_RE.match(st)
            if m:
                cur = m.group(1)
                self.blocks[cur] = []
                self.texts[cur] = ""
                self.where[cur] = (p, n)
                if prev:
                    self.nxt[prev] = cur
                prev = cur
                continue
            if cur is None:
                continue
            if st.startswith(".string"):
                mm = re.match(r'\.string\s+"(.*)"\s*$', st)
                if mm:
                    self.texts[cur] += mm.group(1)
                continue
            if st.startswith("."):
                continue
            if "@" in st:
                st = st.split("@", 1)[0].strip()
            parts = st.split(None, 1)
            cmd = parts[0]
            args = [a.strip() for a in parts[1].split(",")] if len(parts) > 1 else []
            self.blocks[cur].append((cmd, args, n, p))


def jload(rel):
    return json.loads((ROOT / rel).read_text())


class MapInfo:
    def __init__(self, name):
        self.name = name
        self.j = jload("data/maps/%s/map.json" % name)
        self.objs = {}
        for i, o in enumerate(self.j.get("object_events", []), 1):
            o = dict(o)
            o["idx"] = i
            self.objs[str(i)] = o
            if o.get("local_id"):
                self.objs[o["local_id"]] = o
        self.warps = self.j.get("warp_events", [])
        self.coords = self.j.get("coord_events", [])
        self.bgs = self.j.get("bg_events", [])
        self.layout = LAYOUTS.get(self.j.get("layout"))
        self._grid = None

    def blocked(self, x, y):
        L = self.layout
        if not L:
            return False
        if self._grid is None:
            try:
                d = (ROOT / L["blockdata_filepath"]).read_bytes()
                self._grid = struct.unpack("<%dH" % (len(d) // 2), d)
            except Exception:
                self._grid = ()
        w, h = L["width"], L["height"]
        if x < 0 or y < 0 or x >= w or y >= h:
            return True
        if not self._grid:
            return False
        return ((self._grid[y * w + x] >> 10) & 3) != 0


LAYOUTS = {}
MAPS = {}


def load_maps():
    for l in jload("data/layouts/layouts.json")["layouts"]:
        if "id" in l:
            LAYOUTS[l["id"]] = l
    for d in sorted((ROOT / "data/maps").iterdir()):
        if (d / "map.json").exists():
            try:
                MAPS[d.name] = MapInfo(d.name)
            except Exception:
                pass


# ----------------------------------------------------------------------------------------------------------- movement
def move_delta(op):
    """tiles moved by one movement macro: (dx, dy, moves?)"""
    if op in ("step_end",):
        return None
    if op.startswith("delay") or "in_place" in op or op.startswith("face") or op.startswith("emote") or op.startswith("lock") \
            or op.startswith("unlock") or op.startswith("set_") or op.startswith("clear_") or op.startswith("disable") \
            or op.startswith("enable") or op.startswith("restore") or op.startswith("acro_") and "hop" not in op and "jump" not in op \
            or op in ("nurse_joy_bow", "reveal_trainer", "rock_smash_break", "cut_tree", "init_affine_anim", "raise_hand_and_stop"):
        return (0, 0, False)
    m = re.search(r"_(up|down|left|right|lefft)$", op)
    if not m:
        return (0, 0, False)
    d = DIRS[m.group(1).replace("lefft", "left")]
    n = 1
    if op.startswith("jump_2_") or op.startswith("jump_special"):
        n = 2
    return (d[0] * n, d[1] * n, True)


def path_tiles(scripts, label, start, seen=None):
    """expand a movement label into the list of visited tiles (incl. start) and whether anything actually moves"""
    x, y = start
    tiles = [(x, y)]
    moves = False
    anim = False
    react = False
    lab = label
    guard = 0
    while lab in scripts.blocks and guard < 400:
        guard += 1
        stop = False
        for cmd, args, _, _ in scripts.blocks[lab]:
            r = move_delta(cmd)
            if r is None:
                stop = True
                break
            if cmd.startswith("delay"):
                continue
            react = True
            dx, dy, mv = r
            if mv:
                moves = True
                # a 2-tile jump passes through the middle tile
                sx, sy = (dx > 0) - (dx < 0), (dy > 0) - (dy < 0)
                for _ in range(max(abs(dx), abs(dy))):
                    x += sx
                    y += sy
                    tiles.append((x, y))
            elif "in_place" in cmd or cmd.startswith("emote"):
                anim = True
        if stop:
            break
        nl = scripts.nxt.get(lab)
        if not nl or nl in ("_",):
            break
        lab = nl
    path_tiles.react = react
    return tiles, moves, anim


# ----------------------------------------------------------------------------------------------------------- simulation
class State:
    __slots__ = ("player", "camera", "objs", "acted", "talked", "cons", "last_cmp", "vars", "pend")

    def __init__(self, player, objs, talked=None):
        self.player = player
        self.camera = None
        self.objs = dict(objs)
        self.acted = False         # a non-player object has visibly done something
        self.talked = talked
        self.cons = {}             # known truths: ("flag", NAME) -> bool, ("rel", var, arg, rel) -> bool
        self.last_cmp = None
        self.vars = {}
        self.pend = {}             # object -> (label, movement, end tile, line) whose last walk ended off screen

    def copy(self):
        s = State(self.player, self.objs, self.talked)
        s.camera = self.camera
        s.acted = self.acted
        s.cons = dict(self.cons)
        s.last_cmp = self.last_cmp
        s.vars = dict(self.vars)
        s.pend = dict(self.pend)
        return s

    def key(self):
        return (self.player, self.camera, tuple(sorted(self.objs.items())), self.acted, tuple(sorted(self.cons.items())), self.last_cmp, tuple(sorted(self.vars.items())), tuple(sorted(self.pend)))


def outside(tile, centre):
    """tiles beyond the window (Chebyshev distance past the edge); 0 or less = visible"""
    dx = max(centre[0] - WX - tile[0], tile[0] - (centre[0] + WX))
    dy = max(centre[1] - WUP - tile[1], tile[1] - (centre[1] + WDOWN))
    return max(dx, dy)


class Finding:
    def __init__(self, **kw):
        self.__dict__.update(kw)


COMPL = {"eq": "ne", "ne": "eq", "lt": "ge", "ge": "lt", "gt": "le", "le": "gt"}


class Sim:
    def __init__(self, scripts, mi, entry_kind, entry_label, start, talked=None, verbose=False):
        self.sc, self.mi, self.kind, self.entry = scripts, mi, entry_kind, entry_label
        self.start = start
        self.talked = talked
        self.moves = []      # (label, object id, movement label, tiles, centre, moves, anim, line)
        self.speech = []     # (label, text name, acted_before, line)
        self.endoff = []     # (rule, label, object, movement, tiles, centre, line) end-point findings
        self.seen = set()
        self.steps = 0
        objs = {}
        for k, o in mi.objs.items():
            if not k.isdigit():
                objs[k] = (o["x"], o["y"])
        for k, o in mi.objs.items():            # numeric ids for objects without a LOCALID name
            if k.isdigit() and not o.get("local_id"):
                objs[k] = (o["x"], o["y"])
        self.state0 = State(start, objs, talked)

    def obj_key(self, a):
        a = a.strip()
        if a in PLAYER_IDS:
            return "player"
        if a in CAMERA_IDS:
            return "camera"
        if a == "VAR_LAST_TALKED":
            return self.talked
        if a in self.mi.objs:
            o = self.mi.objs[a]
            return o.get("local_id") or str(o["idx"])
        return None

    def run(self):
        self.exec(self.entry, 0, self.state0, ())

    # branch decision: returns True / False when the condition is already decided on this path, else None
    def decide(self, cmd, args, st):
        m = re.match(r"(?:goto|call)_if_(\w+)$", cmd)
        if not m:
            return None, None
        rel = m.group(1)
        if rel in ("set", "unset") and args:
            key = ("flag", args[0])
            known = st.cons.get(key)
            want = rel == "set"
            return key, (None if known is None else known == want), want
        if rel in COMPL and st.last_cmp:
            v, a = st.last_cmp
            if v in st.vars:
                try:
                    lhs, rhs = st.vars[v], int(a, 0)
                    res = {"eq": lhs == rhs, "ne": lhs != rhs, "lt": lhs < rhs, "ge": lhs >= rhs, "gt": lhs > rhs, "le": lhs <= rhs}[rel]
                    return ("rel", v, a, rel), res, True
                except (ValueError, TypeError):
                    pass
            key = ("rel",) + st.last_cmp
            for r2, v2 in ((rel, True), (COMPL[rel], False)):
                k2 = key + (r2,)
                if k2 in st.cons:
                    known = st.cons[k2] if r2 == rel else (not st.cons[k2])
                    return key + (rel,), known, True
            return key + (rel,), None, True
        return None, None, True

    def fork_cond(self, cmd, args, st):
        """-> list of (takeBranch, state) possibilities"""
        r = self.decide(cmd, args, st)
        if r[0] is None:
            return [(True, st.copy()), (False, st)]
        key, known, want = r
        out = []
        for take in (True, False):
            if known is not None and take != known:
                continue
            c = st.copy() if take else st
            if cmd.startswith(("goto_if_set", "call_if_set", "goto_if_unset", "call_if_unset")):
                c.cons[key] = (want if take else not want)
            else:
                c.cons[key[:-1] + (key[-1],)] = take
                c.cons.pop(key[:-1] + (COMPL[key[-1]],), None)
            out.append((take, c))
        return out

    def exec(self, lab, idx, st, stack, depth=0):
        if len(stack) > MAX_DEPTH or depth > 60:
            return
        while True:
            self.steps += 1
            if self.steps > 60000:
                return
            if lab not in self.sc.blocks:
                return
            body = self.sc.blocks[lab]
            if idx >= len(body):
                nl = self.sc.nxt.get(lab)
                if not nl:
                    return
                lab, idx = nl, 0
                continue
            k = (lab, idx, st.key(), stack)
            if idx == 0 and k in self.seen:
                return
            if idx == 0:
                self.seen.add(k)
            cmd, args, ln, f = body[idx]
            idx += 1
            if cmd in ("end", "release", "releaseall", "killscript", "endtrainer") or cmd.startswith("warp") or cmd == "fadescreen_warp":
                return
            if cmd == "return":
                if not stack:
                    return
                (lab, idx), stack = stack[-1], stack[:-1]
                continue
            if cmd in ("goto", "vgoto") and args:
                lab, idx = args[-1], 0
                continue
            if cmd == "call" and args:
                stack = stack + ((lab, idx),)
                lab, idx = args[0], 0
                continue
            if (cmd.startswith("goto_if") or cmd.startswith("call_if")) and args:
                target = args[-1]
                if len(args) == 3 and re.match(r"(?:goto|call)_if_(eq|ne|lt|ge|gt|le)$", cmd):
                    st.last_cmp = (args[0], args[1])        # 3-operand macro form: compare + branch
                nt = None
                for take, c in self.fork_cond(cmd, args, st):
                    if not take:
                        nt = c
                        continue
                    if cmd.startswith("goto"):
                        self.exec(target, 0, c, stack, depth + 1)
                    else:
                        self.exec(target, 0, c, stack + ((lab, idx),), depth + 1)
                if nt is None:
                    return
                st = nt
                continue
            if cmd == "case" and len(args) >= 2:
                self.exec(args[-1], 0, st.copy(), stack, depth + 1)
                continue
            if cmd == "compare" and len(args) == 2:
                st.last_cmp = (args[0], args[1])
                continue
            if cmd == "getplayerxy" and len(args) == 2:
                st.vars[args[0]], st.vars[args[1]] = st.player
                continue
            if cmd == "setvar" and args:
                try:
                    st.vars[args[0]] = int(args[1], 0)
                except (ValueError, IndexError):
                    st.vars.pop(args[0], None)
                st.cons = {k2: v for k2, v in st.cons.items() if not (k2[0] == "rel" and k2[1] == args[0])}
                continue
            if cmd in ("setflag", "clearflag") and args:
                st.cons[("flag", args[0])] = cmd == "setflag"
                continue
            self.step(lab, cmd, args, ln, st)

    def step(self, lab, cmd, args, ln, st):
        sc = self.sc
        if cmd == "special" and args:
            if args[0] == "SpawnCameraObject":
                st.camera = st.player
            elif args[0] == "RemoveCameraObject":
                st.camera = None
            return
        if cmd in ("setobjectxy", "setobjectxyperm") and len(args) >= 3:
            ok = self.obj_key(args[0])
            try:
                xy = (int(args[1], 0), int(args[2], 0))
            except ValueError:
                return
            if ok == "player":
                st.player = xy
            elif ok and ok not in ("camera",):
                st.objs[ok] = xy
            return
        if cmd == "turnobject" and args:
            if args[0].strip() not in PLAYER_IDS | CAMERA_IDS:
                st.acted = True
            return
        if cmd in ("faceplayer", "emote"):
            st.acted = True
            return
        if cmd == "playse" and args and args[0] == "SE_PIN":
            st.acted = True
            return
        if cmd in ("msgbox", "message") and args and self.kind is not None:
            centre = st.camera or st.player
            for ok2, (l2, mv2, tl, ln2, c2) in list(st.pend.items()):
                if outside(tl, centre) > 0:
                    self.endoff.append(("beat", l2, ok2, mv2, tl, centre, ln, c2))
                    st.pend.pop(ok2)
        if cmd in ("msgbox", "message") and args:
            t = sc.texts.get(args[0], "")
            m = re.match(r"([A-Z][A-Z0-9 .&'\-]{1,14}): ", t)
            if m and self.kind != "talk":
                self.speech.append((lab, m.group(1), st.acted, ln))
            return
        if cmd in ("removeobject", "removeobject_at") and args:
            ok = self.obj_key(args[0])
            if ok in st.pend:
                l2, mv2, tl, ln2, c2 = st.pend.pop(ok)
                centre = st.camera or st.player
                if outside(tl, centre) > 0:
                    self.endoff.append(("remove", l2, ok, mv2, tl, centre, ln, c2))
            return
        if cmd == "applymovement" and len(args) >= 2:
            ok = self.obj_key(args[0])
            mv = args[1]
            if ok is None:
                return
            if ok == "camera":
                if st.camera is None:
                    return
                tiles, _, _ = path_tiles(sc, mv, st.camera)
                st.camera = tiles[-1]
                return
            if ok == "player":
                tiles, _, _ = path_tiles(sc, mv, st.player)
                st.player = tiles[-1]
                return
            if ok not in st.objs:
                return
            tiles, moves, anim = path_tiles(sc, mv, st.objs[ok])
            if moves or anim or path_tiles.react:
                st.acted = True
            centre = st.camera or st.player
            self.moves.append((lab, ok, mv, tiles, centre, moves, anim, ln))
            if moves:
                offs = [outside(t, centre) > 0 for t in tiles]
                if offs[-1]:
                    st.pend[ok] = (lab, mv, tiles[-1], ln, centre)
                    tail = 0
                    for o in reversed(offs):
                        if not o:
                            break
                        tail += 1
                    if tail > 1:
                        self.endoff.append(("tail", lab, ok, mv, tiles[-1], centre, ln, centre))
                else:
                    st.pend.pop(ok, None)
            st.objs[ok] = tiles[-1]
            return


# ----------------------------------------------------------------------------------------------------------- entries
def landing_tiles(mname):
    """tiles the player can arrive on in this map: its warps that some other warp targets"""
    mi = MAPS[mname]
    res = []
    target = "MAP_" + re.sub(r"(?<!^)(?=[A-Z])", "_", mname).upper()
    ids = set()
    for o in MAPS.values():
        for w in o.warps:
            if w.get("dest_map") == mi.j["id"]:
                try:
                    ids.add(int(w["dest_warp_id"]))
                except (ValueError, KeyError):
                    pass
    for i in sorted(ids):
        if 0 <= i < len(mi.warps):
            w = mi.warps[i]
            res.append((w["x"], w["y"]))
    return res


def neighbours(mi, x, y):
    out = []
    for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        t = (x + dx, y + dy)
        if not mi.blocked(*t):
            out.append(t)
    return out


def map_script_labels(sc, mi):
    """(kind, label, var-gated) for the frame / transition / load tables of a map"""
    out = []
    ms = "%s_MapScripts" % mi.name
    for cmd, args, ln, f in sc.blocks.get(ms, []):
        if cmd == "map_script" and len(args) == 2:
            kind = args[0]
            if kind in ("MAP_SCRIPT_ON_FRAME_TABLE", "MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE"):
                for c2, a2, l2, f2 in sc.blocks.get(args[1], []):
                    if c2 == "map_script_2" and len(a2) == 3:
                        out.append(("frame", a2[2]))
            elif kind in ("MAP_SCRIPT_ON_TRANSITION", "MAP_SCRIPT_ON_LOAD", "MAP_SCRIPT_ON_RESUME"):
                out.append(("transition", args[1]))
    return out


def gather(sc, only=None):
    """yield (map, kind, label, [(start tile, certain?)], talked object key)"""
    for name, mi in MAPS.items():
        if only and name not in only:
            continue
        for ce in mi.coords:
            lab = ce.get("script")
            if lab and lab not in ("0x0", "0") and lab in sc.blocks:
                yield name, "coord", lab, [((ce["x"], ce["y"]), True)], None
        land = landing_tiles(name)
        for kind, lab in map_script_labels(sc, mi):
            if lab in sc.blocks:
                if land:
                    yield name, kind, lab, [(t, True) for t in land], None
                elif mi.warps:           # arrival only by connection: guess the map's own warp tiles (uncertain)
                    yield name, kind, lab, [((w["x"], w["y"]), False) for w in mi.warps], None
        for k, o in mi.objs.items():
            if k.isdigit() and o.get("script") not in (None, "0x0", "0") and o["script"] in sc.blocks:
                if o.get("trainer_type") not in (None, "TRAINER_TYPE_NONE"):
                    continue
                key = o.get("local_id") or str(o["idx"])
                ns = neighbours(mi, o["x"], o["y"])
                yield name, "talk", o["script"], [(t, False) for t in ns], key
        for b in mi.bgs:
            lab = b.get("script")
            if lab and lab in sc.blocks:
                ns = neighbours(mi, b["x"], b["y"])
                yield name, "talk", lab, [(t, False) for t in ns], None


def analyse(only=None):
    sc = Scripts()
    load_maps()
    findings, speech = {}, []
    for name, kind, lab, starts, talked in gather(sc, only):
        mi = MAPS[name]
        per_obj = {}
        ends = {}
        for st, certain in starts:
            sim = Sim(sc, mi, kind, lab, st, talked)
            sim.run()
            for e in sim.endoff:
                ends.setdefault((e[0], e[1], e[2], e[3]), []).append((st, certain, e))
            for (l2, ok, mv, tiles, centre, moves, anim, ln) in sim.moves:
                if not (moves or anim):
                    continue
                d = [outside(t, centre) for t in tiles]
                key = (l2, ok, mv)
                per_obj.setdefault(key, []).append(dict(start=st, certain=certain, centre=centre, tiles=tiles, d=d,
                                                       moves=moves, line=ln))
            for (l2, who, acted, ln) in sim.speech:
                if not acted:
                    speech.append(dict(map=name, kind=kind, entry=lab, label=l2, who=who, line=ln, start=st))
        for (rule, l2, ok, mv), hits in ends.items():
            allsure = all(c for _, c, _ in hits) and kind != "talk"
            full = len({h[0] for h in hits}) == len(starts)
            conf = "HIGH" if (rule in ("remove", "beat") and allsure and full) else "MEDIUM"
            e = hits[0][2]
            findings.setdefault((name, kind, lab, l2, ok, mv, rule), dict(
                map=name, kind=kind, entry=lab, label=l2, obj=ok, movement=mv, conf=conf, rule=rule,
                start=[h[0] for h in hits], centre=e[5], obj_start=e[4], obj_end=e[4],
                off=outside(e[4], e[5]), line=e[6], of=len(starts)))
        for (l2, ok, mv), runs in per_obj.items():
            nall = len(starts)
            off = [r for r in runs if min(r["d"]) > 0]            # every visited tile outside the window
            if off:
                allsure = all(r["certain"] for r in off)
                moving = any(r["moves"] for r in off)
                conf = "HIGH" if (allsure and moving and kind != "talk") else "MEDIUM"
                if kind == "talk" and len(off) == nall and moving:
                    conf = "HIGH"
                if len(off) < len(runs) and conf == "HIGH" and kind != "coord":
                    conf = "HIGH" if allsure else "MEDIUM"
                rr = off[0]
                findings.setdefault((name, kind, lab, l2, ok, mv), dict(
                    map=name, kind=kind, entry=lab, label=l2, obj=ok, movement=mv, conf=conf,
                    start=[r["start"] for r in off], centre=rr["centre"], obj_start=rr["tiles"][0], obj_end=rr["tiles"][-1],
                    off=min(rr["d"]), line=rr["line"], of=len(starts)))
            else:
                far = [r for r in runs if r["d"][0] > 0]          # starts off screen but walks in: normal arrival
                if far and len(far) == len(runs):
                    r = far[0]
                    findings.setdefault((name, kind, lab, l2, ok, mv), dict(
                        map=name, kind=kind, entry=lab, label=l2, obj=ok, movement=mv, conf="LOW",
                        start=[x["start"] for x in far], centre=r["centre"], obj_start=r["tiles"][0], obj_end=r["tiles"][-1],
                        off=r["d"][0], line=r["line"], of=len(starts)))
    return list(findings.values()), speech


_MAP_ADDED = {}
_ORIGIN = {}


def git(*a):
    try:
        return subprocess.run(["git", "-C", str(ROOT)] + list(a), capture_output=True, text=True, timeout=60).stdout
    except Exception:
        return ""


def map_added_year(name):
    """year the map directory first appeared in the repo (pret's maps are 2019, ours 2026)"""
    if not _MAP_ADDED:
        cur = None
        for line in git("log", "--diff-filter=A", "--name-only", "--format=@@%ad", "--date=format:%Y", "--", "data/maps/*/map.json").splitlines():
            if line.startswith("@@"):
                cur = int(line[2:])
            elif line.endswith("map.json") and cur:
                _MAP_ADDED[line.split("/")[2]] = cur
    return _MAP_ADDED.get(name, 2026)


def ours(name, label):
    """True when the scene is ours (v3 work): its map is new, or the script label was introduced in 2026+"""
    if map_added_year(name) >= 2026:
        return True
    if label not in _ORIGIN:
        out = git("log", "--reverse", "-S" + label + "::", "--format=%ad", "--date=format:%Y", "--", "data/maps/%s/scripts.inc" % name, "data/scripts").split()
        _ORIGIN[label] = (int(out[0]) >= 2026) if out else True
    return _ORIGIN[label]


def load_ignore():
    if IGNORE_PATH.exists():
        return json.loads(IGNORE_PATH.read_text())
    return []


def ignored(ign, f, label_key="label"):
    for e in ign:
        if fnmatch.fnmatch(f["map"], e.get("map", "")) and e.get("label") in (f.get(label_key), f.get("entry"), "*") \
                and fnmatch.fnmatch(str(f.get("obj", "*")), e.get("object", "*")):
            return e.get("reason", "ignored")
    return None


def main(argv):
    only = None
    if "--map" in argv:
        only = set()
        i = argv.index("--map") + 1
        while i < len(argv) and not argv[i].startswith("--"):
            only.add(argv[i])
            i += 1
    findings, speech = analyse(only)
    ign = load_ignore()
    order = {"HIGH": 0, "MEDIUM": 1, "LOW": 2}
    findings.sort(key=lambda f: (order[f["conf"]], f["map"], f["entry"], f["label"]))
    for f in findings:
        f["ign"] = ignored(ign, f)
        f["ours"] = ours(f["map"], f["entry"]) if f["conf"] != "LOW" else True
        if not f["ours"] and not f["ign"]:
            f["ign"] = "original FRLG scene (script unchanged since pret): not gated"
    seen = set()
    speech2 = []
    for s in speech:
        k = (s["map"], s["entry"], s["label"], s["who"])
        if k in seen:
            continue
        seen.add(k)
        s["ign"] = ignored(ign, dict(s, obj="*"))
        if not s["ign"] and not ours(s["map"], s["entry"]):
            s["ign"] = "original FRLG/RSE scene: not gated"
        speech2.append(s)
    hi = [f for f in findings if f["conf"] == "HIGH" and not f["ign"]]
    shi = [s for s in speech2 if not s["ign"]]
    if "--no-report" not in argv:
        write_report(findings, speech2)
    print("scene framing: %d off-screen findings (%d HIGH, %d MEDIUM, %d LOW), %d silent-speaker triggers"
          % (len(findings), sum(f["conf"] == "HIGH" for f in findings), sum(f["conf"] == "MEDIUM" for f in findings),
             sum(f["conf"] == "LOW" for f in findings), len(speech2)))
    for f in hi:
        print("HIGH%s %s %s (%s) %s: %s %s -> %s, camera %s, %d tiles off" % ("/" + f["rule"] if f.get("rule") else "", f["map"], f["entry"], f["kind"], f["label"], f["obj"],
              f["obj_start"], f["obj_end"], f["centre"], f["off"]))
    for s in shi:
        print("SPEAKER %s %s (%s): %s: line shown with no NPC reaction first" % (s["map"], s["entry"], s["kind"], s["who"]))
    return 1 if (hi or shi) else 0


def write_report(findings, speech):
    REPORT_PATH.parent.mkdir(exist_ok=True)
    L = ["# Scene framing audit", "",
         "Generated by `tools_hns/check_scene_framing.py` (see its docstring for the method; window = x-7..x+7, y-4..y+5 around the camera).", ""]
    L += ["## Triage (2026-12-10, branch v3-camera)", "",
          "- Confirmed in mGBA and fixed: Burned Tower B1F beasts scene (camera pans onto the beasts from either landing tile, back afterwards; Eusine now walks in on screen) - frame strips in the session scratchpad.",
          "- Confirmed and fixed (medium): Mahogany Shop Lance scene, Ariana appears 1 row above the view when the player stands on the bottom row; camera nudged up for her and Lance's return.",
          "- 2026-12-10 (v3-mahshop) end-point rule added: an object whose walk ENDS off screen and is then removed / followed by a message box = HIGH; walk end with more than one tile off screen = MEDIUM. It would have caught the Mahogany Shop Lance walk to the stairs (camera now raised before Lance walks). Only HIGH ignores: Burned Tower beasts/Eusine run out of the panned view on purpose. MEDIUMs below are open (listed, not gated).",
          "- Silent speaker fixed: Littleroot Birch's Lab, 'need two Pokemon' line (Birch now turns and shows an exclamation first). TinTower_1F gate sages: fixed on v3 (ea2414141), ignore-listed here.",
          "- False positives dropped: vanilla Trainer Tower knock-out dummies (ignore list), original pret/RSE scenes (not gated automatically: script label first appears before 2026), Pallet/Route 22/Cerulean rival and Oak walk-ins and Deoxys/Birch-rescue arrivals (LOW: objects walking in from off screen).",
          "", "## Off-screen movement", "", "| conf | map | entry | script | object | object tiles | camera on | tiles off | start tiles | status |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for f in findings:
        L.append("| %s | %s | %s (%s) | %s | %s | %s -> %s | %s | %d | %s | %s |" % (
            f["conf"] + ("/" + f["rule"] if f.get("rule") else ""), f["map"], f["entry"], f["kind"], f["label"], f["obj"], f["obj_start"], f["obj_end"], f["centre"], f["off"],
            ", ".join("%d,%d" % t for t in f["start"][:4]), ("IGNORED: " + f["ign"]) if f["ign"] else "open"))
    L += ["", "## Silent speakers (NPC line in a trigger script before any NPC reaction)", "",
          "| map | entry | kind | speaker | status |", "|---|---|---|---|---|"]
    for s in speech:
        L.append("| %s | %s | %s | %s | %s |" % (s["map"], s["entry"], s["kind"], s["who"], ("IGNORED: " + s["ign"]) if s["ign"] else "open"))
    REPORT_PATH.write_text("\n".join(L) + "\n")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
