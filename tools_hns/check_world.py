#!/usr/bin/env python3
"""World audit for the Johto / Hoenn ports (Python 3.9, read-only).

Eighteen checks, one per playtest bug class (see planning/world_audit_2026-12-10.md):
  1 dead signs / NPCs      2 seams / connections    3 wrong map names     4 warps
  5 wild tables            6 object placement       7 map aces            8 static animated things
  9 text that lies         10 water/surf  11 HM objects/waterfalls  12 ledges  13 doors/warp triggers
  14 soft-lock pockets     15 NPC reach/elevation  16 encounter tiles
Findings are heuristic: every row carries a confidence (REAL / MAYBE / FP?) and a "likely visible" rank.
Usage: check_world.py [--md OUT.md] [--tsv NAMES.tsv] [--check N ...]
Checks 10-16 are FUNCTIONAL (surf / HM objects / ledges / warp triggers / soft-locks / NPC reach / encounter tiles).
Exit status: 1 if any REAL finding remains (release gate), else 0. MAYBE rows are warnings; FP? rows are hidden (--all shows them)."""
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

F = {i: [] for i in range(1, 19)}   # check -> rows (dict: rank, conf, map, where, detail)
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


# Sign-like metatiles checked by eye (render + neighbours) and found NOT to be signs: bush, front of a display counter, ash patch.
SIGN_WAIVED = {("TrainerHill_Courtyard", 35, 20): "bush metatile", ("SlateportCity_OceanicMuseum_1F", 13, 6): "front of a display counter",
               ("Route119", 9, 23): "ash patch on the ground"}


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
                    add(1, 3, "MAYBE", n, where, "NPC %s elevation %d but tile elevation %d (engine only lets players of matching elevation interact)" % (gfx, e, tl[1]))   # check 15 grades these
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
                if (n, x, y) in SIGN_WAIVED:
                    add(1, 4, "FP?", n, "(%d,%d)" % (x, y), "sign-like metatile, verified by eye: %s" % SIGN_WAIVED[(n, x, y)])
                    continue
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
# name-only Hoenn dungeon table in region_map.c (sections with no Hoenn-page cell)
_rmc = rd(ROOT / "src/region_map.c")
_dn = dict(re.findall(r'static const u8 (sHoennDName_\w+)\[\]\s*=\s*_\("([^"]*)"\)', _rmc))
for _id, _sym in re.findall(r"\{(MAPSEC_\w+),\s*(sHoennDName_\w+)\}", _rmc):
    if _sym in _dn:
        MAPSEC.setdefault(_id, _dn[_sym])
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
# one-way / looping warps identical in the HnS source: Mahogany Hideout exit lands in the shop doorway; the New Bark bedroom loop is a stub
WARP_WAIVED = {("MahoganyHideout_B1F", 0), ("MahoganyHideout_B1F", 2), ("NewBarkTown_PlayersHouse_2F", 0)}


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
                benign = fall or (n, j) in WARP_WAIVED or any(k in n + t for k in ("TrickHouse", "DepartmentStoreElevator", "OutOfRegionStub")) or bt == "MAP_DYNAMIC"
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
            add(5, 1, "MAYBE", W.by_id.get(mid, mid), "-", "%d wild headers for the same map (only the first is used)" % c)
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
            add(5, 2, "MAYBE", n, "land_mons", "land table but NO encounter tiles (grass / cave floor) in the map: can never trigger")
        if "water_mons" in e and not enc[2]:
            add(5, 2, "MAYBE", n, "water_mons", "surf table but NO water-encounter tiles in the map: can never trigger")
        if "fishing_mons" in e and not surf:
            add(5, 2, "MAYBE", n, "fishing_mons", "fishing table but no water in the map: can never trigger")
        if "rock_smash_mons" in e and not rocks:
            add(5, 3, "MAYBE", n, "rock_smash_mons", "rock-smash table but no Rock Smash rock objects on the map")
        if enc[1] and "land_mons" not in e:
            mt = W.maps[n].get("map_type")
            noheader = W.maps[n]["id"] not in byid
            add(5, 2 if mt in OUTDOOR else 3, "FP?" if (noheader or mt in ("MAP_TYPE_INDOOR", "MAP_TYPE_TOWN", "MAP_TYPE_CITY")) else ("REAL" if mt in OUTDOOR else "MAYBE"), n, "land",
                "%d land-encounter tiles but no land table (walking there does nothing)%s" % (enc[1], "; indoor tileset flag, harmless" if mt == "MAP_TYPE_INDOOR" else "; the map has NO wild header at all = deliberate no-encounter map (Crystal/Emerald have none here), the engine does nothing on these tiles" if noheader else ""))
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
                if o.get("trainer_type") == "TRAINER_TYPE_BURIED":
                    add(6, 4, "FP?", n, "(%d,%d)" % pos, "%s is a BURIED trainer in a pit that is also a warp tile: identical to pokeemerald (Lavaridge Gym), by design" % gfx)
                elif tl[2] not in WARP_TRIGGER:
                    add(6, 4, "FP?", n, "(%d,%d)" % pos, "%s stands on a warp whose tile behavior 0x%02X can never fire (inert warp / arrival-only landing)" % (gfx, tl[2]))
                else:
                    add(6, 2, "MAYBE" if fl not in ("0", "") else "REAL", n, "(%d,%d)" % pos, "%s stands on a live warp tile%s" % (gfx, "; has hide flag %s so it may start hidden" % fl if fl not in ("0", "") else ""))
            if tl[0] != 0 and "WATER" not in gfx:
                hard = any(k in gfx for k in ("ITEM_BALL", "BOULDER", "CUT_TREE", "ROCK_SMASH", "WHIRL"))
                if "BERRY_TREE" in gfx:
                    continue     # berry patches are collision tiles by design
                add(6, 2 if hard else 4, ("MAYBE" if "ITEM_BALL" in gfx else "REAL") if hard else "FP?", n, "(%d,%d)" % pos,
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
        if mode == "ACE_SPECIES":
            F7_ROWS.append((n, "(%d,%d)" % (x, y), mode, tr, "-", "-", gl))
            continue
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



# ================================================================ FUNCTIONAL checks (10-16): does the map WORK, not just look right
F.update({i: [] for i in range(10, 17)})
WARP_TRIGGER = {0x60, 0x61, 0x62, 0x63, 0x64, 0x65, 0x66, 0x67, 0x68, 0x69, 0x6A, 0x6B, 0x6C, 0x6D, 0x6E, 0x6F, 0x71, 0x72, 0x73}
WATERFALL, LEDGE = 0x13, {0x38: (1, 0, "east"), 0x39: (-1, 0, "west"), 0x3A: (0, -1, "north"), 0x3B: (0, 1, "south")}
WATER_BEH = {0x10, 0x11, 0x12, 0x15, 0x1A, 0x1B, 0x50, 0x51, 0x52, 0x53, 0x72, 0x73}      # sBehaviorSurfable minus the waterfall
D4 = ((1, 0), (-1, 0), (0, 1), (0, -1))
FUNC_SOLVED_RANK = {}


class Art:
    """Renders one metatile (both layers) for a (primary, secondary) tileset pair, to classify it by colour."""
    def __init__(self):
        import numpy as np
        from PIL import Image
        import hoenn_render as R
        self.np, self.Image, self.R = np, Image, R
        self.hdr = {}
        for f in (ROOT / "src/data/tilesets").glob("*headers.h"):
            for sym, body in re.findall(r"const struct Tileset (gTileset_\w+)\s*=\s*\{(.*?)\};", rd(f), re.S):
                self.hdr[sym] = body
        self.paths = {}
        for f in list((ROOT / "src/data/tilesets").glob("*graphics.h")) + list((ROOT / "src/data/tilesets").glob("*metatiles.h")):
            for name, path in re.findall(r"(g\w+)\[\](?:\[16\])?\s*=\s*\{?\s*INCBIN_U(?:16|32)\(\"([^\"]+)\"", rd(f)):
                self.paths[name] = path
        self.sheet = {}
        self.cache = {}

    def load(self, sym):
        if sym in self.sheet:
            return self.sheet[sym]
        body = self.hdr.get(sym)
        res = None
        if body:
            try:
                f = lambda k: re.search(r"\.%s\s*=\s*(\w+)" % k, body).group(1)
                tp = self.paths[f("tiles")]
                d = ROOT / tp[:tp.rindex("/")]
                tiles = self.R.read_tiles(d / "tiles.png")
                meta = (ROOT / self.paths[f("metatiles")]).read_bytes()
                pals = []
                for i in range(16):
                    pp = d / "palettes" / ("%02d.pal" % i)
                    pals.append(self.R.read_pal(pp) if pp.exists() else [(0, 0, 0)] * 16)
                res = (tiles, meta, pals)
            except Exception:
                res = None
        self.sheet[sym] = res
        return res

    def render(self, prim, sec, mid):
        key = (prim, sec, mid)
        if key in self.cache:
            return self.cache[key]
        P, S = self.load(prim), self.load(sec)
        img = None
        if P and S:
            def meta(m):
                src, i = (P[1], m) if m < 640 else (S[1], m - 640)
                return self.R.struct.unpack_from("<8H", src, i * 16) if (i + 1) * 16 <= len(src) else None

            def tile(t):
                T = P[0] if t < 640 else S[0]
                i = t if t < 640 else t - 640
                return T[i] if i < len(T) else None
            color = lambda p, i: (P[2][p] if p < 7 else S[2][p])[i]
            try:
                img, _ = self.R.draw([mid], 1, 1, meta, tile, color)
            except Exception:
                img = None
        self.cache[key] = img
        return img

    def blue(self, prim, sec, mid):
        """fraction of the 16x16 that is water-blue"""
        img = self.render(prim, sec, mid)
        if img is None:
            return 0.0
        a = img.astype(int)
        r, g, b = a[..., 0], a[..., 1], a[..., 2]
        return float(((b > r + 40) & (b > g + 10) & (b > 120)).mean())


_ART = [None]


def art():
    if _ART[0] is None:
        _ART[0] = Art()
    return _ART[0]


def passable_tile(tl):
    # door / stair / arrow warp tiles carry the collision bit in vanilla data yet are walked onto: count them as passable
    return tl is not None and tl[5] != 0x3FF and (tl[0] == 0 or tl[2] in WARP_TRIGGER)


def step_ok(a, b):
    """walking from tile a to tile b (both passable): the engine's elevation rule"""
    return not (a[1] and b[1] and a[1] != b[1] and a[1] != 15 and b[1] != 15 and a[1] != 0 and b[1] != 0)


def is_water(tl):
    return tl is not None and tl[2] in WATER_BEH


def check10():
    """WATER: ponds that look like water but nothing in them is surfable; surf ponds with no shore the Surf prompt can start from;
    surfable tiles with a collision bit / wrong terrain; unreachable surf areas."""
    A = art()
    for n in W.hj:
        if not W.has_layout(n):
            continue
        Wd, Ht = W.ctx.size(n)
        lay = W.ctx.layout(n)
        prim, sec = lay["primary_tileset"], lay["secondary_tileset"]
        mt = W.maps[n].get("map_type")
        T = {(x, y): W.tile(n, x, y) for y in range(Ht) for x in range(Wd)}
        watercells = {p for p, tl in T.items() if is_water(tl)}
        # (a) blue-art components
        blue = {}
        for p, tl in T.items():
            if tl[5] == 0x3FF or tl[2] == WATERFALL or mt == "MAP_TYPE_INDOOR":
                continue
            blue[p] = A.blue(prim, sec, tl[5]) >= 0.62
        art_cells = {p for p, v in blue.items() if v} | watercells
        seen = set()
        for st in sorted(art_cells):
            if st in seen:
                continue
            comp, q = [st], [st]
            seen.add(st)
            while q:
                c = q.pop()
                for dx, dy in D4:
                    nb = (c[0] + dx, c[1] + dy)
                    if nb in art_cells and nb not in seen:
                        seen.add(nb); comp.append(nb); q.append(nb)
            if len(comp) < 3:
                continue
            surf = [c for c in comp if c in watercells]
            dry = [c for c in comp if c not in watercells and blue.get(c)]
            if not dry:
                continue
            shores = [(c, (c[0] + dx, c[1] + dy)) for c in comp for dx, dy in D4
                      if (c[0] + dx, c[1] + dy) not in art_cells and passable_tile(T.get((c[0] + dx, c[1] + dy)))]
            mids = Counter((T[c][5], T[c][2], T[c][0], T[c][1], T[c][3]) for c in dry)
            desc = ", ".join("0x%03X(beh 0x%02X col %d elev %d terr %d) x%d" % (k + (v,)) for k, v in mids.most_common(3))
            walk_dry = [c for c in dry if T[c][0] == 0 and T[c][1] in (1, 2) and T[c][2] not in (0x16, 0x17, 0x28, 0x2B, 0x22)]   # water-style elevation (1/2), walkable: puddles / shallow / hot springs / seaweed are fine; roofs are collision tiles
            if not surf and shores and len(walk_dry) * 2 >= len(comp) and len(walk_dry) >= 3 and mt in OUTDOOR:
                add(10, 1, "REAL", n, "water-looking pond at %s (%d tiles)" % (min(comp), len(comp)),
                    "looks like water and has %d walkable shore tiles, but NO tile is surfable: %s" % (len(shores), desc))
            elif not surf and shores:
                add(10, 3, "MAYBE", n, "water-looking area at %s (%d tiles)" % (min(comp), len(comp)), "looks like water, nothing surfable, but mostly collision tiles / indoor / cave (decorative?): %s" % desc)
            elif surf and len(dry) >= 2:
                add(10, 3, "MAYBE", n, "water at %s" % (min(dry),), "%d of %d water-looking tiles are not surfable (%s)" % (len(dry), len(comp), desc))
        # (b) surfable tile quality
        wr = defaultdict(list)
        for p in watercells:
            tl = T[p]
            if tl[0] != 0 or tl[3] != 2:
                wr[(tl[5], tl[2], tl[0], tl[1], tl[3])].append(p)
        for (mid, beh, col, el, terr), pts in wr.items():
            why = []
            if col:
                why.append("collision bit set (not enterable)")
            if terr != 2:
                why.append("terrain %d, not 2 (fishing / Surf prompt need the water terrain bit)" % terr)
            add(10, 4, "FP?", n, "%s%s" % (pts[:4], "+" if len(pts) > 4 else ""), "surfable metatile 0x%03X (behavior 0x%02X) is %s (%d tile(s))" % (mid, beh, "; ".join(why), len(pts)))
        # (c) surfable ponds: usable shore + reachability (collision-bit water is a walled-off decorative pond: not a surf area)
        watercells = {p for p in watercells if T[p][0] == 0}
        seen = set()
        edge = lambda p: p[0] in (0, Wd - 1) or p[1] in (0, Ht - 1)
        conns = bool(W.maps[n].get("connections"))
        warps = {(w["x"], w["y"]) for w in (W.maps[n].get("warp_events") or [])}
        for st in sorted(watercells):
            if st in seen:
                continue
            comp, q = [st], [st]
            seen.add(st)
            while q:
                c = q.pop()
                for dx, dy in D4:
                    nb = (c[0] + dx, c[1] + dy)
                    if nb in watercells and nb not in seen:
                        seen.add(nb); comp.append(nb); q.append(nb)
            usable = [c for c in comp if T[c][0] == 0 and T[c][3] == 2 and T[c][1] not in (0, 3, 15) and T[c][2] != 0x11]
            shores, ok = [], []
            for c in comp:
                for dx, dy in D4:
                    nb = (c[0] + dx, c[1] + dy)
                    L = T.get(nb)
                    if L is not None and nb not in watercells and passable_tile(L) and L[2] != WATERFALL:
                        shores.append((nb, c))
                        if L[1] == 3 and c in usable:
                            ok.append((nb, c))
            touches = any(edge(c) for c in comp) and conns
            wtouch = any(((c[0] + dx, c[1] + dy) in warps) for c in comp for dx, dy in D4) or any(c in warps for c in comp)
            if shores and not ok and not touches and not wtouch:
                els = Counter(T[sh][1] for sh, _ in shores)
                wel = Counter(T[c][1] for c in comp)
                std = any(T[sh_l][1] == 3 for sh_l, _ in shores)
                add(10, 1 if std else 3, "REAL" if std else "MAYBE", n, "surf water at %s (%d tiles)" % (min(comp), len(comp)),
                    "no shore can start SURF (the player must stand on elevation 3 facing water of elevation 1/2/4+ with the water terrain bit): shores are elevation %s, water elevation %s" % (dict(els), dict(wel)))
            elif not shores and not touches and not wtouch and len(comp) >= 4:
                add(10, 2, "MAYBE", n, "water at %s (%d tiles)" % (min(comp), len(comp)), "surfable area with no walkable shore, no connected map edge and no warp next to it (unreachable water)")


def check11():
    """WATERFALLS / WHIRLPOOLS / CUT / SMASH / STRENGTH objects and their standard scripts."""
    std = {"CUT_TREE": ("Cut", ("EventScript_CutTree", "CutTree", "_CutTree")), "ROCK_SMASH": ("Rock Smash", ("RockSmash", "EventScript_RockSmash")),
           "PUSHABLE_BOULDER": ("Strength boulder", ("StrengthBoulder", "Strength", "PushableBoulder", "EventScript_Boulder")),
           "WHIRLPOOL": ("Whirlpool", ("Whirlpool", "EventScript_Whirlpool"))}
    for n in W.hj:
        m = W.maps[n]
        for o in m.get("object_events") or []:
            g = str(o.get("graphics_id"))
            for k, (label, keys) in std.items():
                if g.endswith(k) or ("WHIRL" in g and k == "WHIRLPOOL" and not g.endswith(k)):
                    sc = str(o.get("script", "0x0"))
                    if sc in ("0x0", "0", "NULL", ""):
                        add(11, 1, "REAL", n, "(%d,%d)" % (o["x"], o["y"]), "%s object has no script (the HM interaction never fires)" % label)
                    elif not any(kk in sc for kk in keys):
                        add(11, 2, "MAYBE", n, "(%d,%d)" % (o["x"], o["y"]), "%s object uses non-standard script %s (check it calls the HM script)" % (label, sc))
                    break
        # waterfall tiles: behavior 0x13 needs terrain 3, surf neighbour to the south; art that looks like a waterfall must have behavior
        if not W.has_layout(n):
            continue
        Wd, Ht = W.ctx.size(n)
        for y in range(Ht):
            for x in range(Wd):
                tl = W.tile(n, x, y)
                if tl[2] == WATERFALL:
                    if tl[3] != 3:
                        add(11, 2, "MAYBE", n, "(%d,%d)" % (x, y), "waterfall tile 0x%03X has terrain %d, not 3 (Surf prompt logic expects the waterfall terrain)" % (tl[5], tl[3]))
        # same art as a known waterfall metatile but another behavior (same tileset pair): group by bottom-layer tile entries
    # art-based: metatile sharing its bottom-layer tiles with a waterfall metatile but a different behavior
    A = art()
    seenpair = set()
    for n in W.hj:
        if not W.has_layout(n):
            continue
        lay = W.ctx.layout(n)
        pair = (lay["primary_tileset"], lay["secondary_tileset"])
        if pair in seenpair:
            continue
        seenpair.add(pair)
        P, S = A.load(pair[0]), A.load(pair[1])
        if not (P and S):
            continue
        fall, other = {}, {}
        used = set()
        for nn in W.hj:
            ll = W.ctx.layouts.get(W.maps[nn].get("layout"))
            if ll and (ll["primary_tileset"], ll["secondary_tileset"]) == pair and W.has_layout(nn):
                for v in W.blocks(nn):
                    used.add(v & 0x3FF)
        for mid in used:
            src, i = (P[1], mid) if mid < 640 else (S[1], mid - 640)
            if (i + 1) * 16 > len(src):
                continue
            ent = A.R.struct.unpack_from("<8H", src, i * 16)
            beh = (W.ctx.attrs.table(pair[0] if mid < 640 else pair[1])[i if mid < 640 else mid - 640]) & 0x1FF if True else 0
            tiles = tuple(e & 0x3FF for e in ent[:4])
            if beh == WATERFALL:
                for t in tiles:
                    fall[t] = mid
            else:
                other[mid] = (beh, tiles)
        for mid, (beh, tiles) in other.items():
            if beh in WATER_BEH or beh == WATERFALL:
                continue
            hit = sum(1 for t in tiles if t in fall)
            if hit >= 3 and (mid, pair) not in FUNC_SOLVED_RANK:
                FUNC_SOLVED_RANK[(mid, pair)] = 1
                where = [nn for nn in W.hj if W.has_layout(nn) and W.ctx.layouts.get(W.maps[nn].get("layout")) and (W.ctx.layout(nn)["primary_tileset"], W.ctx.layout(nn)["secondary_tileset"]) == pair and any((v & 0x3FF) == mid for v in W.blocks(nn))]
                if where:
                    add(11, 2, "MAYBE", where[0], "metatile 0x%03X" % mid, "waterfall art (shares %d/4 bottom tiles with waterfall metatiles) but behavior 0x%02X, used on %d map(s)" % (hit, beh, len(where)))


def check12():
    """LEDGES: the jump-over direction needs walkable land on both sides along its axis."""
    for n in W.hj:
        if not W.has_layout(n):
            continue
        Wd, Ht = W.ctx.size(n)
        for y in range(Ht):
            for x in range(Wd):
                tl = W.tile(n, x, y)
                if tl[2] not in LEDGE:
                    continue
                dx, dy, name = LEDGE[tl[2]]
                a, b = W.tile(n, x - dx, y - dy), W.tile(n, x + dx, y + dy)
                pa, pb = passable_tile(a), passable_tile(b)
                edge_a = a is None
                if pa and pb:
                    continue
                oa = W.tile(n, x + dx, y + dy)
                if not pb and pa:
                    add(12, 2, "MAYBE", n, "(%d,%d)" % (x, y), "ledge jumps %s (metatile 0x%03X) but the landing tile (%d,%d) is %s" % (name, tl[5], x + dx, y + dy, "off the map" if b is None else "impassable (collision %d)" % b[0]))
                elif pb and not pa and not edge_a:
                    add(12, 2, "MAYBE", n, "(%d,%d)" % (x, y), "ledge jumps %s (metatile 0x%03X) but the take-off tile (%d,%d) is impassable: direction probably reversed" % (name, tl[5], x - dx, y - dy))
                elif not pa and not pb and not (a is None or b is None):
                    add(12, 3, "MAYBE", n, "(%d,%d)" % (x, y), "ledge jumps %s (metatile 0x%03X) but both sides are impassable (decorative or unreachable)" % (name, tl[5]))


def check13():
    """DOORS / WARPS the player can actually trigger."""
    for n in W.hj:
        if not W.has_layout(n):
            continue
        m = W.maps[n]
        Wd, Ht = W.ctx.size(n)
        warps = m.get("warp_events") or []
        wpos = {(w["x"], w["y"]) for w in warps}
        cpos = {(c["x"], c["y"]) for c in (m.get("coord_events") or [])}
        for i, w in enumerate(warps):
            tl = W.tile(n, w["x"], w["y"])
            if tl is None:
                continue
            where = "warp#%d (%d,%d)" % (i, w["x"], w["y"])
            if tl[2] not in WARP_TRIGGER:
                scripted = (w["x"], w["y"]) in cpos
                # one-way landing tiles are normal (pits, stair landings, hall entrances): only a pair where NEITHER end can fire is a dead door
                partner_ok = None
                tn = W.by_id.get(w["dest_map"])
                try:
                    pw = W.maps[tn]["warp_events"][int(str(w["dest_warp_id"]), 0)] if tn else None
                except (ValueError, IndexError, KeyError):
                    pw = None
                if pw is not None and W.has_layout(tn):
                    ptl = W.tile(tn, pw["x"], pw["y"])
                    partner_ok = ptl is not None and ptl[2] in WARP_TRIGGER
                    # does the partner point back at this warp (a real 2-way door)?
                    two_way = str(pw["dest_warp_id"]) == str(i) and pw["dest_map"] == m["id"]
                else:
                    two_way = False
                if partner_ok or not two_way:
                    add(13, 4, "FP?", n, where, "warp on behavior 0x%02X tile is a one-way landing (partner %s) - fine" % (tl[2], "fires" if partner_ok else "is not a 2-way pair"))
                    continue
                sp = ROOT / "data/maps" / n / "scripts.inc"
                swaps = sp.exists() and "setmetatile" in rd(sp)
                scripted = scripted or swaps
                add(13, 1, "MAYBE" if (scripted or m.get("map_type") not in OUTDOOR) else "REAL", n, where,
                    "warp on metatile 0x%03X with behavior 0x%02X: walking onto it never fires (only door/stair/arrow/ladder/cave/pad behaviors trigger a warp)%s" %
                    (tl[5], tl[2], "; a coord event shares the tile or the map swaps metatiles by script (doors may gain a trigger behavior at runtime)" if scripted else "; indoor map: may be an arrival-only landing (E4 hall entrances, gym room doors, Alph chambers), eyeball" if m.get("map_type") not in OUTDOOR else ""))
            else:
                nb = [W.tile(n, w["x"] + dx, w["y"] + dy) for dx, dy in D4]
                if not any(passable_tile(t) for t in nb) and tl[2] not in (0x66,):
                    add(13, 1, "MAYBE", n, where, "warp tile has no walkable neighbour: the player cannot step on / leave it (identical in pokeemerald where it is a script-revealed room)")
        # door metatiles with no warp
        for y in range(Ht):
            for x in range(Wd):
                tl = W.tile(n, x, y)
                if tl[2] in (0x60, 0x69) and (x, y) not in wpos and (x, y) not in cpos:
                    add(13, 2, "MAYBE", n, "(%d,%d)" % (x, y), "door metatile 0x%03X (behavior 0x%02X) has no warp event (decorative door?)" % (tl[5], tl[2]))


def check14():
    """SOFT-LOCK POCKETS: arrival tiles / warp tiles sealed in by walls or elevation, and walkable pockets nobody can enter or leave."""
    for n in W.hj:
        if not W.has_layout(n):
            continue
        m = W.maps[n]
        Wd, Ht = W.ctx.size(n)
        T = {(x, y): W.tile(n, x, y) for y in range(Ht) for x in range(Wd)}
        warps = m.get("warp_events") or []
        objs = {(o["x"], o["y"]) for o in (m.get("object_events") or [])}
        # components of walkable tiles, water counts as walkable (surf), objects ignored (HMs/NPC walk away)
        comp = {}
        cid = 0
        for p, tl in T.items():
            if p in comp or not passable_tile(tl):
                continue
            cid += 1
            comp[p] = cid
            q = [p]
            while q:
                c = q.pop()
                for dx, dy in D4:
                    nb = (c[0] + dx, c[1] + dy)
                    t2 = T.get(nb)
                    if nb in comp or not passable_tile(t2):
                        continue
                    t1 = T[c]
                    if is_water(t1) != is_water(t2):
                        pass   # shore <-> water via Surf: allowed
                    elif not step_ok(t1, t2):
                        continue
                    comp[nb] = cid
                    q.append(nb)
        size = Counter(comp.values())
        exits = defaultdict(int)
        for w in warps:
            c = comp.get((w["x"], w["y"]))
            if c:
                exits[c] += 1
        conn_edge = set()
        for cn in m.get("connections") or []:
            d = cn["direction"]
            for (x, y), c in comp.items():
                if (d == "up" and y == 0) or (d == "down" and y == Ht - 1) or (d == "left" and x == 0) or (d == "right" and x == Wd - 1):
                    conn_edge.add(c)
        # destination tiles of warps INTO this map
        for on, om in W.maps.items():
            for i, w in enumerate(om.get("warp_events") or []):
                if w.get("dest_map") != m["id"]:
                    continue
                try:
                    j = int(str(w["dest_warp_id"]), 0)
                except ValueError:
                    continue
                if not (0 <= j < len(warps)):
                    continue
                dw = warps[j]
                c = comp.get((dw["x"], dw["y"]))
                if c is None:
                    if W.region.get(on) in ("H", "J"):
                        add(14, 1, "MAYBE", n, "warp#%d (%d,%d)" % (j, dw["x"], dw["y"]), "arrival tile (from %s warp#%d) is impassable: the player lands inside a wall" % (on, i))
                    continue
                if size[c] == 1 and tl_is_trap(T, dw) and W.region.get(on) in ("H", "J"):
                    add(14, 1, "MAYBE", n, "warp#%d (%d,%d)" % (j, dw["x"], dw["y"]), "arrival tile (from %s warp#%d) is a one-tile pocket: nothing around it is walkable" % (on, i))
        # pockets: components that contain objects/items but no exits and no entry (cannot be reached)
        arrival = {comp.get((warps[j]["x"], warps[j]["y"])) for j in range(len(warps))}
        for c, sz in size.items():
            if sz >= 12 and not exits.get(c) and c not in conn_edge:
                pts = [p for p, cc in comp.items() if cc == c]
                if any(is_water(T[p]) for p in pts):
                    continue
                add(14, 3, "MAYBE", n, "region at %s (%d tiles)" % (min(pts), sz), "closed walkable pocket: no warp, no connection, no water; unreachable unless entered by a script/HM (fine if decorative)")


def tl_is_trap(T, dw):
    p = (dw["x"], dw["y"])
    return not any(passable_tile(T.get((p[0] + dx, p[1] + dy))) for dx, dy in D4)


def check15():
    """NPCs / trainers: on a warp (check 6 also does that), elevation not matching their tile, or boxed in so they cannot be talked to."""
    for n in W.hj:
        if not W.has_layout(n):
            continue
        m = W.maps[n]
        objs = m.get("object_events") or []
        pos = {(o["x"], o["y"]) for o in objs}
        for o in objs:
            g = short(o.get("graphics_id"))
            if any(k in g for k in ("ITEM_BALL", "BERRY_TREE", "CUT_TREE", "ROCK_SMASH", "BOULDER", "WHIRL", "SUBSTITUTE")):
                continue
            tl = W.tile(n, o["x"], o["y"])
            if tl is None:
                continue
            oel = int(o.get("elevation", 0) or 0)
            where = "(%d,%d)" % (o["x"], o["y"])
            if oel and tl[1] and oel != tl[1] and tl[1] not in (0, 15) and oel not in (0, 15):
                # the player can only interact with an object on his own elevation: find a walkable neighbour of this object's elevation
                nbr = [W.tile(n, o["x"] + dx, o["y"] + dy) for dx, dy in D4]
                if not any(passable_tile(t) and t[1] == oel for t in nbr):
                    add(15, 1, "REAL", n, where, "%s elevation %d but no walkable neighbour tile is on that elevation (tile is %d): the player can never interact" % (g, oel, tl[1]))
                else:
                    add(15, 3, "MAYBE", n, where, "%s elevation %d differs from its tile (%d); a matching neighbour exists" % (g, oel, tl[1]))
            if o.get("script", "0x0") in ("0x0", "0", "NULL"):
                continue
            nbr = [(o["x"] + dx, o["y"] + dy) for dx, dy in D4]
            free = [p for p in nbr if passable_tile(W.tile(n, *p)) and p not in pos]
            tlr = [p for p in nbr if W.tile(n, *p) is not None and W.tile(n, *p)[2] in (0x80, 0x81, 0x82, 0x83, 0x86, 0x97)]   # counters etc
            if not free and not any(p in pos for p in nbr) and not tlr and tl[0] == 0 and "STATUE" not in g:
                add(15, 2, "MAYBE", n, where, "%s has a script but every neighbour tile is blocked: cannot be talked to" % g)


def check16():
    """ENCOUNTER TILES: grass-behavior tiles with no encounter type, encounter tile types with no table (see also check 5)."""
    wild = json.loads(rd(ROOT / "src/data/wild_encounters.json"))["wild_encounter_groups"][0]["encounters"]
    byid = {}
    for e in wild:
        byid.setdefault(e["map"], e)
    for n in W.hj:
        if not W.has_layout(n):
            continue
        Wd, Ht = W.ctx.size(n)
        e = byid.get(W.maps[n]["id"]) or {}
        c = Counter()
        for y in range(Ht):
            for x in range(Wd):
                tl = W.tile(n, x, y)
                if tl[2] == 0x02 and tl[4] != 1:
                    c[(tl[5], tl[4])] += 1
        for (mid, enc), k in c.items():
            add(16, 2, "REAL", n, "metatile 0x%03X" % mid, "tall-grass behavior (0x02) with encounter type %d (no encounters will ever trigger on %d tile(s))" % (enc, k))
        if "land_mons" in e:
            sp = {x["species"] for x in e["land_mons"]["mons"]}
            if sp <= {"SPECIES_NONE"} or not sp:
                add(16, 2, "MAYBE", n, "land_mons", "land table is empty / SPECIES_NONE placeholder")


# ---------------------------------------------------------------- run
def check17():
    """BLOCKED FLOOR: a metatile that is walkable in >=90% of its uses (same tileset pair, >=20 walkable uses) but has the collision bit set at this spot.
    Often deliberate (map-edge walls, under objects, unreachable plateaus); a CONFIRMED list (BLOCKED_FLOOR_CONFIRMED) is REAL."""
    use = defaultdict(lambda: [0, 0])
    for n in W.hj:
        if not W.has_layout(n):
            continue
        l = W.ctx.layout(n)
        Wd, Ht = W.ctx.size(n)
        for y in range(Ht):
            for x in range(Wd):
                t = W.tile(n, x, y)
                use[(l["primary_tileset"], l["secondary_tileset"], t[5])][1 if t[0] else 0] += 1
    for n in W.hj:
        if not W.has_layout(n) or n == "MtMortar_EnteiChamber":   # EnteiChamber is being redesigned elsewhere
            continue
        l = W.ctx.layout(n)
        Wd, Ht = W.ctx.size(n)
        occ = {(o["x"], o["y"]) for o in (W.maps[n].get("object_events") or [])} | {(b["x"], b["y"]) for b in (W.maps[n].get("bg_events") or [])}
        for y in range(Ht):
            for x in range(Wd):
                t = W.tile(n, x, y)
                if not t[0] or is_water(t):
                    continue   # blocked water = deliberate sea wall (HnS style)
                wk, bl = use[(l["primary_tileset"], l["secondary_tileset"], t[5])]
                if wk >= 20 and wk >= 0.9 * (wk + bl):
                    if (n, x, y) in BLOCKED_FLOOR_CONFIRMED:
                        add(17, 1, "REAL", n, "(%d,%d)" % (x, y), "metatile #%d is walkable in %d of %d uses but BLOCKED here (confirmed bug)" % (t[5], wk, wk + bl))
                    elif (x, y) in occ:
                        continue
                    else:
                        add(17, 3, "MAYBE", n, "(%d,%d)" % (x, y), "metatile #%d is walkable in %d of %d uses but has the collision bit here (blocked floor?)" % (t[5], wk, wk + bl))


# ---------------------------------------------------------------- check 18
WALK_OBSTACLE_IGNORE = HERE / "walk_obstacle_ignore.json"
BERRY_RE = re.compile(r"Berry|Fruit|Apricorn", re.I)


def _owner(l, mid):
    return (l["primary_tileset"] if mid < 640 else l["secondary_tileset"], mid)


def _load_walk_ignore():
    try:
        return json.loads(rd(WALK_OBSTACLE_IGNORE)).get("ignore", [])
    except FileNotFoundError:
        return []


def _ignored(rules, n, x, y, own):
    for r in rules:
        if r.get("map") and r["map"] != n:
            continue
        if r.get("tileset") and r["tileset"] != own[0]:
            continue
        if r.get("metatile") is not None and int(str(r["metatile"]), 0) != own[1]:
            continue
        if r.get("rect") and not (r["rect"][0] <= x <= r["rect"][2] and r["rect"][1] <= y <= r["rect"][3]):
            continue
        if not (r.get("map") or r.get("tileset") or r.get("rect")):
            continue
        return True
    return False


def check18():
    """WALKABLE OBSTACLE (reverse of check 17): a cell with collision 0 whose metatile is blocked in >=95% of its uses (>=20 blocked uses; or the
    rarer 'blocked everywhere else' case: >=2 blocked, <=2 walkable, blocked >= 2x walkable -> MAYBE), that the player can actually reach
    (flood from warps / connection edges / object tiles over ordinary walkable cells, elevation rule, water counts) and step onto from a walkable
    neighbour. REAL unless listed in walk_obstacle_ignore.json (by tileset+metatile, map, or map rect, each with a reason).
    Also: any bg_event whose script mentions Berry/Fruit/Apricorn on a collision-0 cell is REAL (trees must be solid)."""
    rules = _load_walk_ignore()
    use = defaultdict(lambda: [0, 0])
    for n in W.maps:
        if not W.has_layout(n):
            continue
        l = W.ctx.layout(n)
        Wd, Ht = W.ctx.size(n)
        for y in range(Ht):
            for x in range(Wd):
                t = W.tile(n, x, y)
                use[_owner(l, t[5])][1 if t[0] else 0] += 1

    def grade(own):
        wk, bl = use[own]
        if bl >= 20 and bl >= 0.95 * (wk + bl):
            return "REAL"
        if bl >= 2 and wk <= 2 and bl >= 2 * wk:
            return "MAYBE"
        return None

    for n in W.hj + [m for m in W.maps if W.region.get(m) == "K"]:
        if not W.has_layout(n) or n in ("MtMortar_EnteiChamber",):
            continue
        l = W.ctx.layout(n)
        m = W.maps[n]
        Wd, Ht = W.ctx.size(n)
        T = {(x, y): W.tile(n, x, y) for y in range(Ht) for x in range(Wd)}
        cand = {}
        for p, t in T.items():
            if t[0] == 0 and t[5] != 0x3FF and t[2] not in WARP_TRIGGER and not is_water(t):
                g = grade(_owner(l, t[5]))
                if g:
                    cand[p] = g
        # bg_event berry trees on a walkable cell
        for b in m.get("bg_events") or []:
            sc = str(b.get("script") or "")
            t = T.get((b["x"], b["y"]))
            if t is not None and t[0] == 0 and BERRY_RE.search(sc) and not _ignored(rules, n, b["x"], b["y"], _owner(l, t[5])):
                add(18, 1, "REAL", n, "(%d,%d)" % (b["x"], b["y"]), "bg_event %s (berry/fruit/apricorn tree) stands on a WALKABLE cell (metatile #%d): the player walks onto the tree" % (sc, t[5]))
        if not cand:
            continue
        seeds = set()
        for w in m.get("warp_events") or []:
            seeds.add((w["x"], w["y"]))
        for o in m.get("object_events") or []:
            seeds.add((o["x"], o["y"]))
        for c in m.get("connections") or []:
            d = c["direction"]
            for (x, y) in T:
                if (d == "up" and y == 0) or (d == "down" and y == Ht - 1) or (d == "left" and x == 0) or (d == "right" and x == Wd - 1):
                    seeds.add((x, y))
        for p in list(seeds):
            for dx, dy in D4:
                seeds.add((p[0] + dx, p[1] + dy))
        good = {p for p in seeds if p not in cand and passable_tile(T.get(p))}
        seen = set(good)
        q = list(good)
        while q:
            c = q.pop()
            for dx, dy in D4:
                nb = (c[0] + dx, c[1] + dy)
                t2 = T.get(nb)
                if nb in seen or nb in cand or not passable_tile(t2):
                    continue
                if not step_ok(T[c], t2) and not (is_water(T[c]) or is_water(t2)):
                    continue
                seen.add(nb)
                q.append(nb)
        # candidate cells enterable from a reachable ordinary cell (then spread through further candidates)
        front = []
        for p in cand:
            for dx, dy in D4:
                nb = (p[0] + dx, p[1] + dy)
                if nb in seen and step_ok(T[nb], T[p]):
                    front.append(p)
                    break
        hit = set(front)
        q = list(front)
        while q:
            c = q.pop()
            for dx, dy in D4:
                nb = (c[0] + dx, c[1] + dy)
                if nb in cand and nb not in hit and step_ok(T[c], T[nb]):
                    hit.add(nb)
                    q.append(nb)
        for p in sorted(hit, key=lambda a: (a[1], a[0])):
            t = T[p]
            own = _owner(l, t[5])
            if _ignored(rules, n, p[0], p[1], own):
                continue
            wk, bl = use[own]
            lt = (W.ctx.attrs.get(l, t[5]) >> 29) & 3
            add(18, 1, cand[p], n, "(%d,%d)" % p, "%s metatile #%d (layer %d, beh 0x%x) is blocked in %d of %d uses but WALKABLE here, and reachable%s" %
                (own[0].replace("gTileset_", ""), t[5], lt, t[2], bl, wk + bl, " (via other walkable obstacle cells)" if p not in front else ""))


BLOCKED_FLOOR_CONFIRMED = set()

CHECKS = {1: ("Dead signs / NPCs", check1), 2: ("Seams / connections", check2), 3: ("Wrong map names", None), 4: ("Warps", check4),
          5: ("Wild tables", check5), 6: ("Object placement", check6), 7: ("Map aces", check7), 8: ("Static animated things", check8), 9: ("Text that lies", check9),
          10: ("Water / surf", check10), 11: ("HM objects / waterfalls", check11), 12: ("Ledges", check12), 13: ("Doors / warp triggers", check13),
          14: ("Soft-lock pockets", check14), 15: ("NPC reach / elevation", check15), 16: ("Encounter tiles", check16), 17: ("Blocked floor", check17), 18: ("Walkable obstacle", check18)}


def esc(s):
    return str(s).replace("|", "\\|")


def oversize_layouts():
    """Layouts that do not fit the map buffer (the engine's own assert is compiled out by NDEBUG)."""
    h = rd(ROOT / "include/fieldmap.h")
    limit = int(re.search(r"#define\s+MAX_MAP_DATA_SIZE\s+(\w+)", h).group(1), 0)
    used = [((l["width"] + 15) * (l["height"] + 14), l["id"])
            for l in json.loads(rd(ROOT / "data/layouts/layouts.json"))["layouts"] if "width" in l]
    return limit, max(used), [u for u in used if u[0] > limit]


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
    real = sum(1 for k in only for r in F[k] if r["conf"] == "REAL")
    maybe = sum(1 for k in only for r in F[k] if r["conf"] == "MAYBE")
    limit, biggest, over = oversize_layouts()
    print("map buffer: largest %s uses %d of %d blocks" % (biggest[1], biggest[0], limit))
    for n, name in over:
        print("  REAL map buffer | %s uses %d blocks, limit %d" % (name, n, limit))
    real += len(over)
    print("TOTAL: %d REAL, %d MAYBE (warnings)" % (real, maybe))
    if real:
        for k in only:
            for r in sorted(F[k], key=lambda r: (r["rank"], r["map"])):
                if r["conf"] == "REAL":
                    print("  REAL check %d | %s | %s | %s" % (k, r["map"], r["where"], r["detail"][:200]))
    return 1 if real else 0


if __name__ == "__main__":
    sys.exit(main())
