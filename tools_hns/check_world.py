#!/usr/bin/env python3
"""World audit for the Johto / Hoenn ports (Python 3.9, read-only).

Nine checks, one per playtest bug class (see planning/world_audit_2026-12-10.md):
  1 dead signs / NPCs      2 seams / connections    3 wrong map names     4 warps
  5 wild tables            6 object placement       7 map aces            8 static animated things
  9 text that lies
Findings are heuristic: every row carries a confidence (REAL / MAYBE / FP?) and a "likely visible" rank.
Usage: check_world.py [--md OUT.md] [--tsv NAMES.tsv] [--check N ...]
Exit status is always 0 (this is an audit, not a gate)."""
import json, re, sys
from collections import defaultdict, Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import check_map_edges as cme  # noqa: E402

OUTDOOR = {"MAP_TYPE_ROUTE", "MAP_TYPE_TOWN", "MAP_TYPE_CITY", "MAP_TYPE_OCEAN_ROUTE"}
OPP = {"up": "down", "down": "up", "left": "right", "right": "left"}
SIGN_BEHAVIORS = {0x84: "SIGNPOST", 0x87: "POKEMON_CENTER_SIGN", 0x88: "POKEMART_SIGN", 0x91: "INDIGO_SIGN_1", 0x92: "INDIGO_SIGN_2"}
SURF = {0x10, 0x11, 0x12, 0x13, 0x15, 0x1A, 0x1B, 0x72, 0x73}
HOENN_GROUPS = {"gMapGroup_Hoenn", "gMapGroup_HoennInterior1", "gMapGroup_HoennInterior2", "gMapGroup_HoennInterior3"}
JOHTO_GROUPS = {"gMapGroup_JohtoHnS", "gMapGroup_JohtoHnSInterior", "gMapGroup_JohtoHnSInterior2", "gMapGroup_JohtoSafari", "gMapGroup_JohtoTrainerHill"}

F = {i: [] for i in range(1, 10)}   # check -> rows (dict: rank, conf, map, where, detail)
F7_ROWS = []


def add(check, rank, conf, mp, where, detail):
    F[check].append({"rank": rank, "conf": conf, "map": mp, "where": where, "detail": detail})


def rd(p):
    return Path(p).read_text(errors="replace")


ACE_SRC = (ROOT / "src/event_object_movement.c").read_text(errors="replace")


# ---------------------------------------------------------------- context
class World:
    def __init__(self):
        self.ctx = cme.Ctx()
        self.maps = self.ctx.maps
        self.by_id = self.ctx.by_id
        groups = json.loads(rd(ROOT / "data/maps/map_groups.json"))
        self.group_of = {}
        for g in groups["group_order"]:
            for n in groups[g]:
                self.group_of[n] = g
        self.region = {}
        for n, m in self.maps.items():
            g = self.group_of.get(n)
            r = "H" if g in HOENN_GROUPS else "J" if g in JOHTO_GROUPS else None
            if r is None:
                l = self.ctx.layouts.get(m.get("layout"), {})
                ts = "%s %s" % (l.get("primary_tileset"), l.get("secondary_tileset"))
                r = "H" if "Hoenn" in ts else "J" if "Hns" in ts else "K"
            self.region[n] = r
        self.hj = [n for n in sorted(self.maps) if self.region[n] in ("H", "J")]
        self._blocks = {}
        self._ok = {}

    def blocks(self, n):
        if n not in self._blocks:
            self._blocks[n] = self.ctx.blocks(n)
        return self._blocks[n]

    def tile(self, n, x, y):
        """-> (collision, elevation, behavior, terrain, encounter, metatile id) or None if off-map"""
        Wd, Ht = self.ctx.size(n)
        if not (0 <= x < Wd and 0 <= y < Ht):
            return None
        v = self.blocks(n)[y * Wd + x]
        l = self.ctx.layout(n)
        mid = v & 0x3FF
        try:
            at = self.ctx.attrs.get(l, mid)
        except Exception:
            at = 0
        return ((v >> 10) & 3, v >> 12, at & 0x1FF, (at >> 9) & 0x1F, (at >> 24) & 7, mid)

    def has_layout(self, n):
        if n not in self._ok:
            l = self.ctx.layouts.get(self.maps[n].get("layout"))
            ok = bool(l) and l.get("primary_tileset") in self.ctx.attrs.paths and l.get("secondary_tileset") in self.ctx.attrs.paths
            if ok:
                try:
                    ok = (ROOT / l["blockdata_filepath"]).exists()
                except Exception:
                    ok = False
            self._ok[n] = ok
        return self._ok[n]


W = World()

# ---------------------------------------------------------------- script label index
LABEL_RE = re.compile(r"^([A-Za-z_]\w*)::?(?:\s|$)")


def load_labels():
    labels = {}
    files = list((ROOT / "data").rglob("*.inc")) + list((ROOT / "data").rglob("*.s")) + list((ROOT / "src").rglob("*.s"))
    for f in files:
        try:
            lines = rd(f).splitlines()
        except Exception:
            continue
        for i, ln in enumerate(lines):
            m = LABEL_RE.match(ln)
            if m:
                labels.setdefault(m.group(1), (f, i, lines))
    return labels


LABELS = load_labels()
NOOP = {"end", "release", "releaseall", "lock", "lockall", "faceplayer", "return", "nop", "nop1", "closemessage", "waitstate"}


def cmds_from(label):
    """-> list of (cmd, args) from label until the first unconditional terminator."""
    f, i, lines = LABELS[label]
    out = []
    for ln in lines[i + 1:i + 400]:
        s = ln.split("@")[0].strip()
        if not s:
            continue
        m = LABEL_RE.match(s)
        if m:
            rest = s[m.end():].strip()
            if out and not rest:
                break
            if not rest:
                continue
            s = rest
        if s.startswith("."):
            if out or s.startswith(".string"):
                break
            continue
        parts = s.split(None, 1)
        cmd, args = parts[0], (parts[1] if len(parts) > 1 else "")
        out.append((cmd, args))
        if cmd in ("end", "return", "goto"):
            break
    return out


def script_alive(label, seen=None, depth=0):
    """-> (does something observable, [missing labels])"""
    seen = seen if seen is not None else set()
    miss = []
    if label in seen or depth > 12:
        return False, miss
    seen.add(label)
    if label not in LABELS:
        return False, [label]
    alive = False
    for cmd, args in cmds_from(label):
        a = [x.strip() for x in args.split(",")] if args else []
        if cmd in NOOP:
            continue
        if cmd == "goto" or cmd == "call" or cmd.startswith("goto_if") or cmd.startswith("call_if"):
            tgt = a[-1] if a else ""
            if re.match(r"^[A-Za-z_]\w*$", tgt):
                al, ms = script_alive(tgt, seen, depth + 1)
                alive = alive or al
                miss += ms
            continue
        if cmd in ("msgbox", "message") and a and re.match(r"^[A-Za-z_]\w*$", a[0]) and re.search(r"[a-z]", a[0]) and a[0] not in LABELS:
            miss.append(a[0])
        alive = True
    return alive, miss


# ---------------------------------------------------------------- check 1
def nullish(s):
    return s is None or str(s).strip() in ("", "0", "0x0", "NULL", "None")


FIXED_GFX = ("ITEM_BALL", "BOULDER", "CUT_TREE", "ROCK_SMASH", "WHIRLPOOL", "BERRY_TREE", "TRUCK", "INVISIBLE", "FOLLOWER")


def short(g):
    return str(g).replace("OBJ_EVENT_GFX_", "")


def check1():
    for n in W.hj:
        m = W.maps[n]
        for b in m.get("bg_events") or []:
            t = b.get("type")
            where = "(%s,%s)" % (b["x"], b["y"])
            if t == "sign":
                s = b.get("script")
                if nullish(s):
                    add(1, 1, "REAL", n, where, "sign bg_event has no script (engine shows the debug TEST SIGNPOST message)")
                    continue
                if s not in LABELS:
                    add(1, 1, "REAL", n, where, "sign script label `%s` does not exist" % s)
                    continue
                al, ms = script_alive(s)
                if not al and not ms:
                    add(1, 1, "REAL", n, where, "sign script `%s` does nothing (no message)" % s)
                for x in set(ms):
                    add(1, 2, "REAL", n, where, "sign script `%s` references missing label `%s`" % (s, x))
                e = int(b.get("elevation", 0) or 0)
                if e and W.has_layout(n):
                    ok = any((tl and tl[1] == e and tl[0] == 0) for tl in (W.tile(n, b["x"] + dx, b["y"] + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))))
                    if not ok:
                        add(1, 1, "MAYBE", n, where, "sign elevation %d but no walkable neighbour tile has that elevation; the engine's elevation test may never match" % e)
            elif t not in ("hidden_item", "secret_base") and not nullish(b.get("script")) and b["script"] not in LABELS:
                add(1, 2, "REAL", n, where, "bg_event(%s) script label `%s` does not exist" % (t, b["script"]))
        for o in m.get("object_events") or []:
            where = "(%s,%s)" % (o["x"], o["y"])
            gfx = short(o.get("graphics_id"))
            s = o.get("script")
            exempt = any(k in gfx for k in FIXED_GFX)
            is_trainer = o.get("trainer_type") not in (None, "TRAINER_TYPE_NONE")
            if nullish(s):
                if not exempt:
                    decor = gfx in ("EEVEE", "TRICK_HOUSE_STATUE") or gfx.startswith("HRP_") or "DOLL" in gfx or gfx == "NP2_BRINEY_BOAT"
                    add(1, 4 if decor else 2, "FP?" if decor else "MAYBE", n, where, "object %s has no script (cannot be talked to)%s%s" %
                        (gfx, "; it is a TRAINER" if is_trainer else "", "; decor / ace placeholder, by design" if decor else ""))
                continue
            if s not in LABELS:
                add(1, 1, "REAL", n, where, "object %s script label `%s` does not exist" % (gfx, s))
                continue
            if is_trainer:
                continue
            al, ms = script_alive(s)
            if not al and not ms and not exempt:
                add(1, 2, "MAYBE", n, where, "NPC %s script `%s` does nothing (no message)" % (gfx, s))
            for x in set(ms):
                add(1, 2, "REAL", n, where, "NPC script `%s` references missing label `%s`" % (s, x))
            if W.has_layout(n) and not exempt:
                tl = W.tile(n, o["x"], o["y"])
                e = int(o.get("elevation", 0) or 0)
                if tl and e and tl[1] and e != tl[1] and tl[1] != 15:
                    add(1, 3, "MAYBE", n, where, "NPC %s elevation %d but tile elevation %d (engine only lets players of matching elevation interact)" % (gfx, e, tl[1]))
    # Sign-looking metatiles with no bg_event.  The ported tilesets give signs behaviour 0 (not MB_SIGNPOST), so the sign metatiles are
    # learned from the data: a (tileset, metatile) pair is "sign-like" when >= 2 sign bg_events sit on it and >= 40% of all its uses are signs.
    def owner(n, mid):
        l = W.ctx.layout(n)
        return (l["primary_tileset"], mid) if mid < 640 else (l["secondary_tileset"], mid - 640)

    signc, tot, free = Counter(), Counter(), defaultdict(list)
    for n in W.hj:
        if not W.has_layout(n):
            continue
        m = W.maps[n]
        Wd, Ht = W.ctx.size(n)
        sg = {(b["x"], b["y"]) for b in (m.get("bg_events") or []) if b.get("type") == "sign"}
        bg = {(b["x"], b["y"]) for b in (m.get("bg_events") or [])}
        obj = {(o["x"], o["y"]) for o in (m.get("object_events") or [])}
        for y in range(Ht):
            for x in range(Wd):
                tl = W.tile(n, x, y)
                o = owner(n, tl[5])
                tot[o] += 1
                if (x, y) in sg:
                    signc[o] += 1
                elif (x, y) not in bg:
                    free[o].append((n, x, y, tl, (x, y) in obj))
                if tl[2] in SIGN_BEHAVIORS and (x, y) not in bg:
                    add(1, 1, "REAL", n, "(%d,%d)" % (x, y), "%s metatile with NO bg_event at that tile" % SIGN_BEHAVIORS[tl[2]])
    for o, c in signc.items():
        if c >= 2 and c / float(tot[o]) >= 0.4:
            for n, x, y, tl, hasobj in free[o]:
                near = [(b["x"], b["y"]) for b in (W.maps[n].get("bg_events") or []) if b.get("type") == "sign" and abs(b["x"] - x) + abs(b["y"] - y) <= 3]
                add(1, 1, "MAYBE" if (hasobj or tl[0] == 0 or any(abs(a - x) + abs(b - y) <= 2 for a, b in near)) else "REAL", n, "(%d,%d)" % (x, y),
                    "sign-like metatile %s #%d (%d of %d uses elsewhere are signs) has NO bg_event%s%s" %
                    (o[0].replace("gTileset_", ""), o[1], c, tot[o], "; a sign bg_event sits at %s (misplaced?)" % near if near else "", "; an object stands on it" if hasobj else ""))


# ---------------------------------------------------------------- check 2
def passable(tl):
    return tl is not None and tl[0] == 0


def check2():
    ctx = W.ctx
    pairs = set()
    for n in W.hj:
        m = W.maps[n]
        if m.get("map_type") not in OUTDOOR or not W.has_layout(n):
            continue
        Wd, Ht = ctx.size(n)
        seen_c = Counter((c["direction"], c["map"], int(c["offset"])) for c in (m.get("connections") or []))
        for (d_, tid_, off_), k_ in seen_c.items():
            if k_ > 1:
                add(2, 3, "MAYBE", n, d_, "connection to %s (offset %d) is listed %d times in map.json (duplicate entry; probably harmless, wastes a connection slot)" % (tid_, off_, k_))
        for c in m.get("connections") or []:
            d, off, tid = c["direction"], int(c["offset"]), c["map"]
            if d not in OPP:
                continue
            t = W.by_id.get(tid)
            if t is None:
                add(2, 1, "REAL", n, d, "connection to missing map %s" % tid)
                continue
            pairs.add(frozenset((n, t)))
            back = [x for x in (W.maps[t].get("connections") or []) if x["direction"] == OPP[d] and x["map"] == m["id"]]
            if not back:
                add(2, 1, "REAL", n, d, "connects to %s but %s has no %s connection back (one-way seam)" % (t, t, OPP[d]))
            elif int(back[0]["offset"]) != -off:
                add(2, 1, "REAL", n, d, "offset %d but %s's back offset is %d (should be %d): edges do not line up" % (off, t, int(back[0]["offset"]), -off))
            if not W.has_layout(t):
                continue
            tw, th = ctx.size(t)
            span = range(max(0, off), min(Wd, off + tw)) if d in ("up", "down") else range(max(0, off), min(Ht, off + th))
            both = one = 0
            for k in span:
                j = k - off
                ax, ay = {"up": (k, 0), "down": (k, Ht - 1), "left": (0, k), "right": (Wd - 1, k)}[d]
                bx, by = {"up": (j, th - 1), "down": (j, 0), "left": (tw - 1, j), "right": (0, j)}[d]
                A, B = W.tile(n, ax, ay), W.tile(t, bx, by)
                pa, pb = passable(A), passable(B)
                wa = A[2] in SURF or A[3] == 2
                wb = B[2] in SURF or B[3] == 2
                if pa and pb and wa == wb:
                    both += 1
                elif pa or pb:
                    one += 1
            if len(span) == 0:
                add(2, 1, "REAL", n, d, "connection to %s has zero overlapping tiles (offset %d)" % (t, off))
            elif both == 0 and one:
                add(2, 2, "MAYBE", n, d, "seam to %s: no tile is walkable (same land/water kind) on both sides; %d one-sided tiles" % (t, one))
    for n in W.hj:
        m = W.maps[n]
        if m.get("map_type") not in OUTDOOR or not W.has_layout(n):
            continue
        Wd, Ht = ctx.size(n)
        for i, w in enumerate(m.get("warp_events") or []):
            t = W.by_id.get(w["dest_map"])
            if t is None or W.maps[t].get("map_type") not in OUTDOOR or t == n or frozenset((n, t)) in pairs:
                continue
            on_edge = w["x"] in (0, Wd - 1) or w["y"] in (0, Ht - 1)
            tedge = False
            try:
                dw = int(str(w["dest_warp_id"]), 0)
            except ValueError:
                dw = -1
            tws = W.maps[t].get("warp_events") or []
            if 0 <= dw < len(tws) and W.has_layout(t):
                tw_, th_ = ctx.size(t)
                tedge = tws[dw]["x"] in (0, tw_ - 1) or tws[dw]["y"] in (0, th_ - 1)
            where = "warp#%d (%s,%s)" % (i, w["x"], w["y"])
            if on_edge or tedge:
                add(2, 1, "REAL" if on_edge and tedge else "MAYBE", n, where,
                    "edge warp to outdoor map %s with NO connection between the maps (screen reloads instead of scrolling)%s" % (t, "" if on_edge and tedge else "; only one end is on an edge"))
            else:
                add(2, 4, "FP?", n, where, "warp to outdoor map %s, no connection (probably a deliberate cave/ledge/ferry warp)" % t)


# ---------------------------------------------------------------- check 3
MAPSEC = {}
for s in json.loads(rd(ROOT / "src/data/region_map/region_map_sections.json"))["map_sections"]:
    if s.get("name"):
        MAPSEC[s["id"]] = s["name"]
_rm = ROOT / "src/data/region_map"
_strs = {}
for _f in (_rm / "region_map_entry_strings.h", _rm / "region_map_hoenn.h"):
    for _m in re.finditer(r'static const u8 (s\w+Name_\w+)\[\]\s*=\s*_\("([^"]*)"\)', rd(_f)):
        _strs[_m.group(1)] = _m.group(2)
for _m in re.finditer(r"\{(MAPSEC_\w+),\s*\d+,\s*\d+,\s*\d+,\s*\d+,\s*(\w+)\}", rd(_rm / "region_map_hoenn.h")):
    if _m.group(2) in _strs:
        MAPSEC.setdefault(_m.group(1), _strs[_m.group(2)])
for _m in re.finditer(r"\[(MAPSEC_\w+)\s*-\s*\w+\]\s*=\s*(sMapsecName_\w+)", rd(_rm / "region_map_entries.h")):
    if _m.group(2) in _strs:
        MAPSEC.setdefault(_m.group(1), _strs[_m.group(2)])
STOP = {"GATE", "HOUSE", "GYM", "MART", "POKEMONCENTER", "POKEMON", "CENTER", "1F", "2F", "3F", "4F", "5F", "B1F", "B2F", "B3F", "B4F", "ENTRANCE", "INSIDE", "ROOM", "EAST", "WEST", "NORTH", "SOUTH", "AND", "THE", "OF", "CITY", "TOWN", "PATH", "ROUTE", "CAVE", "RUINS", "TOWER", "ISLAND", "FOREST", "LAKE", "MT", "MOUNT"}


def camel_tokens(name):
    return re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", name.replace("_", " ")).upper().split()


def check3(tsv=None):
    rows = []
    for n in W.hj:
        m = W.maps[n]
        sec = m.get("region_map_section", "")
        nm = MAPSEC.get(sec)
        rows.append((W.region[n], n, sec, nm or "?"))
        if not nm:
            if sec == "MAPSEC_NONE":
                add(3, 4, "FP?", n, sec, "MAPSEC_NONE (out-of-region stub map; popup is blank, fine)")
            else:
                shown = m.get("show_map_name", True) not in (False, "false", "FALSE")
                add(3, 1 if m.get("map_type") in OUTDOOR else 2, "REAL" if shown else "FP?", n, sec, "region_map_section %s has NO display name in any region-map table: the map-name popup shows a BLANK name here%s" % (sec, "" if shown else " (show_map_name is off)"))
            continue
        toks = camel_tokens(n)
        full = "".join(toks)
        up = nm.upper()
        secn = re.sub(r"[^A-Z0-9]", "", up)
        flags = []
        rm = re.search(r"Route(\d+)", n)
        sm = re.search(r"ROUTE (\d+)", up)
        if rm and sm and rm.group(1) != sm.group(1) and ("Route%s" % sm.group(1)) not in n:
            flags.append("map is Route %s but section says %s" % (rm.group(1), nm))
        elif rm and not sm:
            flags.append("map is Route %s but section is %s" % (rm.group(1), nm))
        for word in ("TOWER", "RUINS", "ISLAND", "SAFARI", "TUNNEL", "CAVERN", "LIGHTHOUSE"):
            if word in secn and word not in full:
                flags.append("section has %s, map name does not" % word)
        if m.get("map_type") in OUTDOOR:
            for word in ("TOWER", "RUINS", "TUNNEL", "CAVERN", "LIGHTHOUSE"):
                if word in full and word not in secn and not sm:
                    flags.append("map name has %s, section does not" % word)
        if not rm:
            sig = [t for t in toks if t not in STOP and not t.isdigit() and len(t) > 2]
            sigsec = [t for t in re.findall(r"[A-Z0-9]+", up) if t not in STOP]
            if sig and sigsec and not (set(sig) & set(sigsec)) and not any(s in full for s in sigsec) and not any(t in secn for t in sig):
                flags.append("no shared place word (%s vs %s)" % (" ".join(sig[:3]), nm))
        if flags:
            subarea = bool(sm) and not rm        # a cave / gate / building filed under a route's section
            add(3, 1 if m.get("map_type") in OUTDOOR else 2, "FP?" if subarea else "MAYBE", n, sec, "section '%s': %s" % (nm, "; ".join(sorted(set(flags)))))
    if tsv:
        Path(tsv).write_text("region\tmap\tregion_map_section\tsection_name\n" + "\n".join("\t".join(r) for r in rows) + "\n")


# ---------------------------------------------------------------- check 4
def check4():
    ctx = W.ctx
    for n in W.hj:
        m = W.maps[n]
        ws = m.get("warp_events") or []
        has = W.has_layout(n)
        Wd, Ht = ctx.size(n) if has else (0, 0)
        for i, w in enumerate(ws):
            where = "warp#%d (%s,%s)" % (i, w["x"], w["y"])
            dm, wid = w["dest_map"], str(w["dest_warp_id"])
            fall = False
            if has:
                if not (0 <= w["x"] < Wd and 0 <= w["y"] < Ht):
                    add(4, 1, "REAL", n, where, "warp outside the map (%dx%d)" % (Wd, Ht))
                else:
                    tl = W.tile(n, w["x"], w["y"])
                    fall = tl[2] == 0x66
                    if tl[0] != 0 and tl[2] != 0x69:     # 0x69 = door: collision 1 is the normal door set-up (195 in vanilla Kanto)
                        add(4, 4 if tl[2] == 0 else 2, "FP?" if tl[2] == 0 else "MAYBE", n, where, "warp tile is impassable (collision %d, behavior 0x%02X, metatile 0x%03X)%s" % (tl[0], tl[2], tl[5], "; behavior 0 = plain building-entrance metatile, normal" if tl[2] == 0 else ""))
            if dm in ("MAP_DYNAMIC", "MAP_NONE") or wid in ("WARP_ID_DYNAMIC", "255"):
                add(4, 2, "MAYBE", n, where, "dynamic/placeholder destination %s id %s (fine if a script sets it)" % (dm, wid))
                continue
            t = W.by_id.get(dm)
            if t is None:
                add(4, 1, "REAL", n, where, "dest_map %s does not exist" % dm)
                continue
            try:
                j = int(wid, 0)
            except ValueError:
                add(4, 1, "REAL", n, where, "bad dest_warp_id %r" % wid)
                continue
            tws = W.maps[t].get("warp_events") or []
            if j >= len(tws):
                add(4, 1, "REAL", n, where, "-> %s warp %d out of range (it has %d warps)" % (t, j, len(tws)))
                continue
            back = tws[j]
            if back["dest_map"] != m["id"]:
                bt = W.by_id.get(back["dest_map"], back["dest_map"])
                benign = fall or any(k in n + t for k in ("TrickHouse", "DepartmentStoreElevator", "OutOfRegionStub")) or bt == "MAP_DYNAMIC"
                semi = "NationalPark_BugContest" in n + t
                add(4, 4 if benign else 1 if m.get("map_type") in OUTDOOR else 2, "FP?" if benign else "MAYBE" if semi else "REAL", n, where,
                    "-> %s warp %d, whose return warp leads to %s (not back to %s)%s" %
                    (t, j, bt, n, " [fall warp / elevator / Trick House / stub / Bug Contest: scripted or one-way by design]" if benign or semi else ""))
            else:
                try:
                    bi = int(str(back["dest_warp_id"]), 0)
                except ValueError:
                    bi = -1
                if bi != i:
                    bw = ws[bi] if 0 <= bi < len(ws) else None
                    if bw is None or abs(bw["x"] - w["x"]) + abs(bw["y"] - w["y"]) > 3:
                        add(4, 3, "MAYBE", n, where, "-> %s warp %d, which returns to warp %d (%s) rather than this one (asymmetric pair; fine if both lead to the same door)" %
                            (t, j, bi, ("%s,%s" % (bw["x"], bw["y"])) if bw else "out of range"))


# ---------------------------------------------------------------- check 5
SPECIES = {}
for mm in re.finditer(r"#define (SPECIES_\w+)\s+(\d+)", rd(ROOT / "include/constants/species.h")):
    SPECIES[mm.group(1)] = int(mm.group(2))


def sname(sp):
    return sp.replace("SPECIES_", "")


def sregion(sp):
    v = SPECIES.get(sp, 0)
    return "K" if 1 <= v <= 151 else "J" if 152 <= v <= 251 else "H" if 277 <= v <= 411 else "?"


def check5():
    wild = json.loads(rd(ROOT / "src/data/wild_encounters.json"))["wild_encounter_groups"][0]["encounters"]
    cnt = Counter(e["map"] for e in wild)
    byid = {}
    for e in wild:
        byid.setdefault(e["map"], e)
    for mid, c in cnt.items():
        if c > 1 and W.region.get(W.by_id.get(mid), "K") != "K":
            add(5, 1, "REAL", W.by_id.get(mid, mid), "-", "%d wild headers for the same map (only the first is used)" % c)
    for e in wild:
        n = W.by_id.get(e["map"])
        if n is None:
            add(5, 3, "MAYBE", e["map"], "-", "wild header for a map that does not exist")
            continue
        reg = W.region[n]
        if reg not in ("J", "H"):
            continue
        safari = W.group_of.get(n) == "gMapGroup_JohtoSafari"
        per = []
        for k in ("land_mons", "water_mons", "rock_smash_mons", "fishing_mons"):
            if k not in e:
                continue
            sp = sorted({x["species"] for x in e[k]["mons"]})
            invalid = [s for s in sp if sregion(s) == "?"]
            if invalid:
                add(5, 3, "MAYBE", n, k, "table contains invalid / placeholder species: %s (harmless only if the table can never trigger, see below)" % ", ".join(sname(s) for s in invalid))
            bad = [s for s in sp if sregion(s) not in (reg, "?")]
            if bad:
                per.append("%s: %s" % (k.replace("_mons", ""), ", ".join(sname(s).title() + ("(K)" if sregion(s) == "K" else "(J)" if sregion(s) == "J" else "") for s in bad)))
        if per:
            add(5, 1 if safari else (2 if reg == "J" else 3), "REAL" if safari else "MAYBE", n, "non-Johto" if reg == "J" else "non-Hoenn",
                ("SAFARI MUST BE 100% JOHTO. " if safari else "") + "; ".join(per))
    for n in W.hj:
        if not W.has_layout(n):
            continue
        Wd, Ht = W.ctx.size(n)
        enc, surf = Counter(), 0
        for y in range(Ht):
            for x in range(Wd):
                tl = W.tile(n, x, y)
                if tl[4]:
                    enc[tl[4]] += 1
                if tl[2] in SURF or tl[3] == 2:
                    surf += 1
        e = byid.get(W.maps[n]["id"]) or {}
        rocks = sum(1 for o in W.maps[n].get("object_events") or [] if "ROCK_SMASH" in str(o.get("graphics_id")))
        if "land_mons" in e and not enc[1]:
            add(5, 2, "REAL", n, "land_mons", "land table but NO encounter tiles (grass / cave floor) in the map: can never trigger")
        if "water_mons" in e and not enc[2]:
            add(5, 2, "REAL", n, "water_mons", "surf table but NO water-encounter tiles in the map: can never trigger")
        if "fishing_mons" in e and not surf:
            add(5, 2, "REAL", n, "fishing_mons", "fishing table but no water in the map: can never trigger")
        if "rock_smash_mons" in e and not rocks:
            add(5, 3, "MAYBE", n, "rock_smash_mons", "rock-smash table but no Rock Smash rock objects on the map")
        if enc[1] and "land_mons" not in e:
            mt = W.maps[n].get("map_type")
            add(5, 2 if mt in OUTDOOR else 3, "REAL" if mt in OUTDOOR else ("FP?" if mt == "MAP_TYPE_INDOOR" else "MAYBE"), n, "land",
                "%d land-encounter tiles but no land table (walking there does nothing)%s" % (enc[1], "; indoor tileset flag, harmless" if mt == "MAP_TYPE_INDOOR" else ""))
        if enc[2] and "water_mons" not in e:
            add(5, 3, "MAYBE", n, "water", "%d water-encounter tiles but no surf table" % enc[2])


# ---------------------------------------------------------------- check 6
def check6():
    for n in W.hj:
        m = W.maps[n]
        objs = m.get("object_events") or []
        warps = {(w["x"], w["y"]) for w in (m.get("warp_events") or [])}
        at = defaultdict(list)
        for o in objs:
            at[(o["x"], o["y"])].append(o)
        for pos, lst in at.items():
            for a in range(len(lst)):
                for b in range(a + 1, len(lst)):
                    A, B = lst[a], lst[b]
                    ea, eb = int(A.get("elevation", 0) or 0), int(B.get("elevation", 0) or 0)
                    if ea and eb and ea != eb:
                        continue
                    fa, fb = str(A.get("flag", "0")), str(B.get("flag", "0"))
                    excl = fa not in ("0", "") and fb not in ("0", "") and fa != fb
                    add(6, 1, "MAYBE" if excl else "REAL", n, "(%d,%d)" % pos, "%s [flag %s] and %s [flag %s] share a tile%s" %
                        (short(A.get("graphics_id")), fa, short(B.get("graphics_id")), fb, "; flags differ, may be mutually exclusive" if excl else ""))
        if not W.has_layout(n):
            continue
        for o in objs:
            pos = (o["x"], o["y"])
            gfx = short(o.get("graphics_id"))
            tl = W.tile(n, o["x"], o["y"])
            if tl is None:
                add(6, 1, "REAL", n, "(%d,%d)" % pos, "%s is outside the map" % gfx)
                continue
            if pos in warps:
                fl = str(o.get("flag", "0"))
                add(6, 2, "MAYBE" if fl not in ("0", "") else "REAL", n, "(%d,%d)" % pos, "%s stands on a warp tile%s" % (gfx, "; has hide flag %s so it may start hidden" % fl if fl not in ("0", "") else ""))
            if tl[0] != 0 and "WATER" not in gfx:
                hard = any(k in gfx for k in ("ITEM_BALL", "BOULDER", "CUT_TREE", "ROCK_SMASH", "WHIRL"))
                if "BERRY_TREE" in gfx:
                    continue     # berry patches are collision tiles by design
                add(6, 2 if hard else 4, "REAL" if hard else "FP?", n, "(%d,%d)" % pos,
                    "%s on impassable metatile 0x%03X (collision %d, behavior 0x%02X)%s" % (gfx, tl[5], tl[0], tl[2], "" if hard else "; NPC behind a counter / on a pedestal, normally fine"))
        # Strength boulders: anything standing in a boulder's straight push lane (until the first wall) can wedge or block the puzzle
        aces = [(int(a), int(b)) for mp, a, b in re.findall(r"\{(MAP_\w+),\s*(\d+),\s*(\d+),\s*ACE_", ACE_SRC) if W.by_id.get(mp) == n]
        for o in objs:
            g = str(o.get("graphics_id"))
            if not g.endswith("PUSHABLE_BOULDER"):
                continue
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                x, y = o["x"], o["y"]
                for dist in range(1, 12):
                    x, y = x + dx, y + dy
                    tl = W.tile(n, x, y)
                    if tl is None or tl[0] != 0:
                        break
                    for p in at.get((x, y), []):
                        pg = str(p.get("graphics_id"))
                        if "BOULDER" in pg:
                            continue
                        add(6, 2, "MAYBE", n, "(%d,%d)" % (o["x"], o["y"]), "%s at (%d,%d) is %d tile(s) %s of a pushable boulder, in its push lane (flag %s)" %
                            (short(pg), p["x"], p["y"], dist, {(1, 0): "east", (-1, 0): "west", (0, 1): "south", (0, -1): "north"}[(dx, dy)], p.get("flag")))
                    if (x, y) in aces:
                        add(6, 2, "MAYBE", n, "(%d,%d)" % (o["x"], o["y"]), "the map-ace tile (%d,%d) is %d tile(s) %s of this pushable boulder, in its push lane" % (x, y, dist, {(1, 0): "east", (-1, 0): "west", (0, 1): "south", (0, -1): "north"}[(dx, dy)]))


# ---------------------------------------------------------------- check 7
def parse_parties():
    parties = {}
    for f in (ROOT / "src/data").glob("trainer_parties*.h"):
        txt = rd(f)
        for mm in re.finditer(r"static const struct \w+ (\w+)\[\]\s*=\s*\{", txt):
            i, depth = mm.end(), 1
            while i < len(txt) and depth:
                depth += (txt[i] == "{") - (txt[i] == "}")
                i += 1
            body = txt[mm.end():i]
            mons = []
            for ln in body.split("\n"):
                if ".species" in ln:
                    sp = re.search(r"\.species\s*=\s*(SPECIES_\w+)", ln)
                    lv = re.search(r"\.lvl\s*=\s*(\d+)", ln)
                    if sp:
                        mons.append((sp.group(1), int(lv.group(1)) if lv else 0))
            parties[mm.group(1)] = mons
    return parties


def parse_trainers():
    tr = {}
    for f in (ROOT / "src/data").glob("trainers*.h"):
        for mm in re.finditer(r"\[(TRAINER_\w+)\]\s*=\s*\{(.*?)\n    \},", rd(f), re.S):
            p = re.search(r"\.party\s*=\s*\w+\((\w+)\)", mm.group(2))
            nm = re.search(r'\.trainerName\s*=\s*_\("([^"]*)"\)', mm.group(2))
            dbl = re.search(r"\.doubleBattle\s*=\s*(\w+)", mm.group(2))
            tr[mm.group(1)] = (p.group(1) if p else None, nm.group(1) if nm else "?", dbl.group(1) if dbl else "?")
    return tr


def check7():
    src = rd(ROOT / "src/event_object_movement.c")
    block = src[src.index("static const struct MapAce sMapAces[]"):]
    block = block[:block.index("};")]
    parties, trainers = parse_parties(), parse_trainers()
    for mm in re.finditer(r"\{(MAP_\w+),\s*(\d+),\s*(\d+),\s*(\w+),\s*(\w+),\s*(\w+),\s*(\d+)\}", block):
        mapid, x, y, mode, tr, slot, pal = mm.groups()
        x, y = int(x), int(y)
        n = W.by_id.get(mapid)
        if n is None:
            add(7, 1, "REAL", mapid, "(%d,%d)" % (x, y), "MapAce references a map that does not exist")
            continue
        objs = [o for o in W.maps[n].get("object_events") or [] if o["x"] == x and o["y"] == y]
        gl = ", ".join(short(o.get("graphics_id")) for o in objs) or "NONE"
        if mode == "ACE_CHAMPION":
            F7_ROWS.append((n, "(%d,%d)" % (x, y), mode, "rival / Lance by era", "-", "-", gl))
            continue
        t = trainers.get(tr)
        if t is None or t[0] not in parties or not parties[t[0]]:
            add(7, 1, "REAL", n, "(%d,%d)" % (x, y), "trainer %s or its party array not found / empty" % tr)
            continue
        party = parties[t[0]]
        idx = len(party) - 1 if slot == "0xFF" else int(slot)
        if idx >= len(party):
            add(7, 1, "REAL", n, "(%d,%d)" % (x, y), "slot %s past party size %d" % (slot, len(party)))
            continue
        sp, lv = party[idx]
        maxlv = max(l for _, l in party)
        F7_ROWS.append((n, "(%d,%d)" % (x, y), mode, "%s (%s)" % (t[1], tr.replace("TRAINER_", "")), "%s L%d (slot %d of %d)" % (sname(sp), lv, idx, len(party)),
                        " ".join("%s L%d" % (sname(s), l) for s, l in party), gl))
        note, conf = [], "MAYBE"
        if t[2] == "TRUE" and slot == "0xFF":
            note.append("double-battle trainer on last slot: no single ace")
        if lv < maxlv:
            note.append("chosen mon is L%d, party max is L%d" % (lv, maxlv))
        if not objs:
            note.append("NO object at (%d,%d): the ace sprite can never show" % (x, y))
            conf = "REAL"
        elif len(objs) > 1:
            note.append("several objects on the ace tile: %s" % gl)
        if note:
            add(7, 1 if conf == "REAL" else 2, conf, n, "(%d,%d)" % (x, y), "%s -> %s L%d: %s" % (t[1], sname(sp), lv, "; ".join(note)))


# ---------------------------------------------------------------- check 8
def tileset_callbacks():
    out = {}
    for f in (ROOT / "src/data/tilesets").glob("*headers.h"):
        for sym, body in re.findall(r"const struct Tileset (gTileset_\w+)\s*=\s*\{(.*?)\};", rd(f), re.S):
            cb = re.search(r"\.callback\s*=\s*(\w+)", body)
            out[sym] = cb.group(1) if cb and cb.group(1) != "NULL" else None
    return out


def parse_gfx():
    ptr = {}
    for mm in re.finditer(r"\[(OBJ_EVENT_GFX_\w+)\]\s*=\s*&(gObjectEventGraphicsInfo_\w+)", rd(ROOT / "src/data/object_events/object_event_graphics_info_pointers.h")):
        ptr[mm.group(1)] = mm.group(2)
    info = {}
    for mm in re.finditer(r"const struct ObjectEventGraphicsInfo (gObjectEventGraphicsInfo_\w+)\s*=\s*\{(.*?)\n\};", rd(ROOT / "src/data/object_events/object_event_graphics_info.h"), re.S):
        a = re.search(r"\.anims\s*=\s*(\w+)", mm.group(2))
        im = re.search(r"\.images\s*=\s*(\w+)", mm.group(2))
        info[mm.group(1)] = (a.group(1) if a else None, im.group(1) if im else None)
    anims = rd(ROOT / "src/data/object_events/object_event_anims.h")
    frames = {}
    for mm in re.finditer(r"static const union AnimCmd (\w+)\[\]\s*=\s*\{(.*?)\};", anims, re.S):
        frames[mm.group(1)] = len(re.findall(r"ANIMCMD_FRAME", mm.group(2)))
    tables = {}
    for mm in re.finditer(r"static const union AnimCmd \*const (\w+)\[\]\s*=\s*\{(.*?)\};", anims, re.S):
        tables[mm.group(1)] = {e.group(1): e.group(2) for e in re.finditer(r"\[(\w+)\]\s*=\s*(\w+)", mm.group(2))}
    pics = {}
    for mm in re.finditer(r"static const struct SpriteFrameImage (\w+)\[\]\s*=\s*\{(.*?)\};", rd(ROOT / "src/data/object_events/object_event_pic_tables.h"), re.S):
        pics[mm.group(1)] = len(re.findall(r"overworld_frame", mm.group(2)))
    return ptr, info, frames, tables, pics


ANIM_WORDS = ("WHIRL", "WATER", "FOUNTAIN", "FLOWER", "SPLASH", "WAVE", "BUBBLE", "LAVA", "FIRE", "FLAME", "CANDLE", "SPARK", "STEAM", "SMOKE", "WINDMILL", "SWIRL", "RIPPLE", "TORCH", "ELECTRIC", "GLOW", "BEAM")


def anim_tiles():
    """callback symbol -> set of animated VRAM tile ids, from the generated Hoenn/HnS tileset animation tables."""
    txt = rd(ROOT / "src/data/tilesets/hns_anims.h") + "\n" + rd(ROOT / "src/data/tilesets/hoenn_anims.h")
    runs = {}
    for mm in re.finditer(r"static const struct HoennAnimRun (\w+)\[\]\s*=\s*\{(.*?)\};", txt, re.S):
        runs[mm.group(1)] = [(int(a), int(b), int(c)) for a, b, c in re.findall(r"\{\s*(\d+),\s*(\d+),\s*(\d+)\s*\}", mm.group(2))]
    chans = {}
    for mm in re.finditer(r"static const struct HoennAnimChannel (\w+)\[\]\s*=\s*\{(.*?)\n\};", txt, re.S):
        chans[mm.group(1)] = re.findall(r"(s\w+Runs_\w+)", mm.group(2))
    fn = {}
    for mm in re.finditer(r"static void TilesetAnim_(\w+)\(u16 timer\)\s*\{\s*HoennAnimRunChannels\((\w+)", txt):
        fn[mm.group(1)] = mm.group(2)
    out = {}
    for mm in re.finditer(r"void (InitTilesetAnim_\w+)\(void\)\s*\{(.*?)\}", txt, re.S):
        c = re.search(r"TilesetAnim_(\w+);", mm.group(2))
        tiles = set()
        if c and c.group(1) in fn:
            for rn in chans.get(fn[c.group(1)], []):
                for _, dst, n in runs.get(rn, []):
                    tiles.update(range(dst, dst + n))
        out[mm.group(1)] = tiles
    return out


def metatile_tiles():
    paths = {}
    for f in (ROOT / "src/data/tilesets").glob("*metatiles.h"):
        for name, path in re.findall(r"(gMetatiles_\w+)\[\]\s*=\s*INCBIN_U16\(\"([^\"]+)\"\)", rd(f)):
            paths[name] = ROOT / path
    out = {}
    for f in (ROOT / "src/data/tilesets").glob("*headers.h"):
        for sym, body in re.findall(r"const struct Tileset (gTileset_\w+)\s*=\s*\{(.*?)\};", rd(f), re.S):
            m = re.search(r"\.metatiles\s*=\s*(\w+)", body)
            if m and m.group(1) in paths:
                out[sym] = paths[m.group(1)]
    return out


def check8():
    import struct as _st
    cbs = tileset_callbacks()
    anim = anim_tiles()
    mpaths = metatile_tiles()
    mcache = {}

    def mt_tiles(ts, idx):
        if ts not in mcache:
            b = mpaths[ts].read_bytes() if ts in mpaths else b""
            mcache[ts] = _st.unpack("<%dH" % (len(b) // 2), b) if b else ()
        t = mcache[ts]
        return {v & 0x3FF for v in t[idx * 8:idx * 8 + 8]} if (idx + 1) * 8 <= len(t) else None

    vanilla_cb = {"InitTilesetAnim_General", "InitTilesetAnim_CeladonCity", "InitTilesetAnim_SilphCo", "InitTilesetAnim_MtEmber", "InitTilesetAnim_VermilionGym", "InitTilesetAnim_CeladonGym"}
    for n in W.hj:
        if not W.has_layout(n):
            continue
        l = W.ctx.layout(n)
        pc, sc = cbs.get(l["primary_tileset"]), cbs.get(l["secondary_tileset"])
        if (pc in vanilla_cb) or (sc in vanilla_cb):
            continue
        animset = set(anim.get(pc, set())) | set(anim.get(sc, set()))
        Wd, Ht = W.ctx.size(n)
        cells = Counter()          # (kind, animated?) -> count
        static_mids = Counter()
        for y in range(Ht):
            for x in range(Wd):
                tl = W.tile(n, x, y)
                iswater = tl[2] in SURF or tl[3] in (2, 3)
                if tl[2] in (0x72, 0x73):
                    continue
                if iswater:
                    kind = "waterfall" if (tl[2] == 0x13 or tl[3] == 3) else None
                else:
                    # Gen 3 shore ripples live on the LAND-side edge metatiles next to water; open water is a static fill
                    kind = None
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nb = W.tile(n, x + dx, y + dy)
                        if nb and (nb[2] in SURF or nb[3] == 2) and nb[2] not in (0x72, 0x73):
                            kind = "shore"
                if not kind:
                    continue
                mid = tl[5]
                ts = l["primary_tileset"] if mid < 640 else l["secondary_tileset"]
                tiles = mt_tiles(ts, mid if mid < 640 else mid - 640)
                if tiles is None:
                    continue
                ok = bool(tiles & animset)
                cells[(kind, ok)] += 1
                if not ok:
                    static_mids[(ts, mid)] += 1
        for kind in ("shore", "waterfall"):
            st, an = cells[(kind, False)], cells[(kind, True)]
            if st + an < 6:
                continue
            frac = st / float(st + an)
            if (kind == "shore" and an == 0) or (kind == "waterfall" and frac >= 0.5):
                outdoor = W.maps[n].get("map_type") in OUTDOOR
                top = ", ".join("%s #%d x%d" % (t.replace("gTileset_", ""), m_ if m_ < 640 else m_ - 640, c) for (t, m_), c in static_mids.most_common(3))
                add(8, 1 if outdoor else 2, "MAYBE", n, kind,
                    "%d of %d %s cells use metatiles with NO animated tile (callbacks: primary %s, secondary %s); most common static metatiles: %s" %
                    (st, st + an, "shoreline-land" if kind == "shore" else kind, (pc or "none").replace("InitTilesetAnim_", ""), (sc or "none").replace("InitTilesetAnim_", ""), top))
    ptr, info, frames, tables, pics = parse_gfx()
    seen_g = defaultdict(list)
    for n in W.hj:
        for o in W.maps[n].get("object_events") or []:
            seen_g[str(o.get("graphics_id"))].append((n, o["x"], o["y"]))
    for g, locs in sorted(seen_g.items()):
        pi = ptr.get(g)
        if not pi or pi not in info:
            if not re.match(r"OBJ_EVENT_GFX_(VAR|LG_)", g):
                add(8, 3, "MAYBE", locs[0][0], g, "gfx id has no graphics info entry (%d uses)" % len(locs))
            continue
        at, im = info[pi]
        npic = pics.get(im, 0)
        south = tables.get(at, {}).get("ANIM_STD_FACE_SOUTH")
        nfr = frames.get(south, 0) if south else 0
        word = any(w in g for w in ANIM_WORDS)
        ex = ",".join("%s(%d,%d)" % x for x in locs[:2])
        if npic > 4 and nfr <= 1 and word:
            add(8, 2, "MAYBE", locs[0][0], g, "%d pic frames but facing anim has %d frame(s): never animates (%d uses, e.g. %s)" % (npic, nfr, len(locs), ex))
        elif word and nfr <= 1:
            add(8, 3, "FP?", locs[0][0], g, "single-frame anim (%d pic frames), name suggests it should animate (%d uses, e.g. %s)" % (npic, len(locs), ex))
    for n in ("Route41", "DragonsDen_Cavern"):
        if n in W.maps and W.has_layout(n):
            l = W.ctx.layout(n)
            add(8, 3, "INFO", n, "tilesets", "primary %s (callback %s), secondary %s (callback %s)" % (l["primary_tileset"], cbs.get(l["primary_tileset"]), l["secondary_tileset"], cbs.get(l["secondary_tileset"])))


# ---------------------------------------------------------------- check 9
KANTO_NAMES = set()
for mm in re.finditer(r"\[(SPECIES_\w+)\]\s*=\s*_\(\"([^\"]+)\"\)", rd(ROOT / "src/data/text/species_names.h")):
    if sregion(mm.group(1)) == "K":
        KANTO_NAMES.add(mm.group(2))
KANTO_NAMES -= {"MEW", "MEWTWO", "ABRA", "MAGNETON", "ONIX", "DITTO"}
PATTERNS = [
    (r"SAFARI PASS", "SAFARI PASS", 1),
    (r"\bBAOBA\b", "Baoba", 1),
    (r"\bWARDEN\b", "warden", 1),
    (r"\b(THREE|three|3) STAMPS?\b|\bSTAMPS?\b", "stamps", 1),
    (r"ELITE FOUR|ELITE 4|\bE4\b", "ELITE FOUR mention", 2),
    (r"\bREMATCH", "rematch mention", 2),
    (r"\b(all|every|only|nothing but)\b[^.]{0,20}\bJOHTO\b|\bJOHTO[- ]only\b|\bonly JOHTO\b", "Johto-only claim", 2),
]


def text_blocks(path):
    label, start, buf = None, 0, []
    for i, ln in enumerate(rd(path).splitlines()):
        m = LABEL_RE.match(ln)
        if m:
            if buf and label:
                yield label, start, " ".join(buf)
            label, start, buf = m.group(1), i + 1, []
        elif ln.strip().startswith(".string"):
            s = re.search(r'"(.*)"', ln)
            if s:
                buf.append(re.sub(r"\\[npl]|\$", " ", s.group(1)))
    if buf and label:
        yield label, start, " ".join(buf)


def check9():
    files = [(n, ROOT / "data/maps" / n / "scripts.inc") for n in W.hj if (ROOT / "data/maps" / n / "scripts.inc").exists()]
    files += [(None, p) for p in sorted((ROOT / "data/scripts").glob("*.inc"))]
    for n, p in files:
        reg = W.region.get(n, "?") if n else "?"
        for label, ln, text in text_blocks(p):
            text = re.sub(r"\s+", " ", text)
            where = "%s:%d" % (p.name, ln)
            for pat, why, rank in PATTERNS:
                if re.search(pat, text):
                    add(9, rank, "MAYBE", n or p.name, where, "[%s] %s: %s" % (why, label, text[:170]))
                    break
            if "TIN TOWER" in text and not (n and "TinTower" in n):
                add(9, 2, "MAYBE", n or p.name, where, "[TIN TOWER mentioned outside Tin Tower] %s: %s" % (label, text[:170]))
            if reg == "J" and re.search(r"\b(found|live|lives|appear|around here|nest|spotted|catch|caught|habitat|wild)\b", text, re.I):
                ks = sorted(k for k in KANTO_NAMES if re.search(r"\b%s\b" % re.escape(k), text))
                if ks:
                    add(9, 3, "MAYBE", n, where, "[Kanto species in Johto local-Pokemon dialogue: %s] %s: %s" % (", ".join(ks[:4]), label, text[:170]))


# ---------------------------------------------------------------- run
CHECKS = {1: ("Dead signs / NPCs", check1), 2: ("Seams / connections", check2), 3: ("Wrong map names", None), 4: ("Warps", check4),
          5: ("Wild tables", check5), 6: ("Object placement", check6), 7: ("Map aces", check7), 8: ("Static animated things", check8), 9: ("Text that lies", check9)}


def esc(s):
    return str(s).replace("|", "\\|")


def main():
    a = sys.argv[1:]
    md = a[a.index("--md") + 1] if "--md" in a else None
    tsv = a[a.index("--tsv") + 1] if "--tsv" in a else None
    only = [int(x) for x in a[a.index("--check") + 1:] if x.isdigit()] if "--check" in a else list(CHECKS)
    for k in only:
        (check3(tsv) if k == 3 else CHECKS[k][1]())
    print("check_world: %d Johto/Hoenn maps scanned" % len(W.hj))
    order = {"REAL": 0, "MAYBE": 1, "INFO": 2, "FP?": 3}
    out = []
    for k in only:
        rows = sorted(F[k], key=lambda r: (r["rank"], order.get(r["conf"], 9), r["map"], r["where"]))
        cnt = Counter(r["conf"] for r in rows)
        print("check %d %-26s total %4d   %s" % (k, CHECKS[k][0], len(rows), dict(cnt)))
        out.append("## Check %d: %s\n\nCount: **%d** (%s)\n" % (k, CHECKS[k][0], len(rows), ", ".join("%d %s" % (v, c) for c, v in cnt.items())))
        if k == 7:
            out.append("Every ace entry (eyeball list). Ace = last party member unless a slot is given.\n\n| Map | Tile | Mode | Trainer | Ace shown | Full party | Objects on tile |\n|---|---|---|---|---|---|---|")
            for r in F7_ROWS:
                out.append("| " + " | ".join(esc(x) for x in r) + " |")
            out.append("\nFlagged ace entries:\n")
        shown = [r for r in rows if r["conf"] != "FP?" or "--all" in a]
        if len(shown) < len(rows):
            out.append("(%d FP? rows omitted; rerun with --all to list them)\n" % (len(rows) - len(shown)))
        if shown:
            out.append("| Conf | Map | Where | Detail |\n|---|---|---|---|")
            for r in shown:
                out.append("| %s | %s | %s | %s |" % (r["conf"], esc(r["map"]), esc(r["where"]), esc(r["detail"])))
        out.append("")
    if md:
        Path(md).write_text("\n".join(out))
        print("wrote", md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
