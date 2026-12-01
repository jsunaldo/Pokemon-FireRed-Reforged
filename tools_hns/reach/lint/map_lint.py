#!/usr/bin/env python3
"""Lint maps against tools_legacy/crown_interiors_v2_spec.md (criteria 1, 2,
3 [heuristic], 5 [automatable part] and 6).

    python3 tools_legacy/map_lint.py MAP [MAP ...]     # lint the BUILT maps
    python3 tools_legacy/map_lint.py --all-crown       # 31 v2 maps + 8 JohtoIsle exteriors
    python3 tools_legacy/map_lint.py --group B         # one builder group (A-E)
    options:
      --design     lint the design files (crown_v2/maps/<Map>.json) instead of
                   the built data - no apply needed, for fast iteration
      -v           list every violation (default: per-map table + first few)
      --md FILE    also write a markdown report

Checks (ERROR = hard, exit code 1; WARN = advisory):
  tile        ERROR  a 2x2 window of metatile ids (border-padded 2 cells, the
                     border tiled like fieldmap.c GetBorderBlockAt) that no
                     vanilla layout on the same primary+secondary tileset
                     contains (vanilla windows are border-padded too). A
                     window made only of PRIMARY ids (< 0x280, same graphics
                     whatever the secondary) may come from any vanilla layout
                     on the same primary; --strict-pair turns that off
  collision   ERROR  a metatile placed with a collision value vanilla never
                     uses for that id (primary ids: all vanilla maps on the
                     primary; secondary ids: all on the secondary), or an id
                     vanilla never places / that doesn't exist
  elevation   WARN   an elevation vanilla never uses for that id
  copy6x6     ERROR  a 6x6 window (>= 4 distinct ids) found verbatim in a
                     vanilla layout (any tileset)
  unique      ERROR  blockdata identical (raw, or ids only) to another layout
  reach       ERROR  from the entry (warp 0; exteriors: the ferry arrival
                     tile) an engine-rule BFS (collision, elevation, ledges,
                     SURF only on surf-allowed maps) can't reach a warp, a tile
                     next to an object (or across a counter), a coord event or
                     a hidden item
  needs_surf  ERROR  a target reachable only with SURF on a map that isn't
                     listed in crown_v2/lint_config.json "surf_allowed"
  warp_beh    ERROR  a warp on a metatile without a warp behaviour (door,
                     ladder, stairs, exit mat/arrow, cave door, ...)
  warp_pair   ERROR  warp i -> (map D, warp j) but D's warp j doesn't lead back
  on_wall     ERROR  an object event standing on a collision tile
  sign        WARN   a sign nobody can stand next to
  edge        WARN   water/sand/grass/ledge/ice, or a metatile id that never
                     touches an unconnected map edge in vanilla, on the
                     outermost row/column when the border doesn't continue it
  drift       ERROR  built data differs from the design file (run apply)
  script_xy   WARN   the map's scripts use hard-coded coordinates / movement
                     (keep those spots working when you move things)

Allowlist: tools_legacy/map_lint_allow.json {"entries": [...]} and each
design file's "lint_allow" list. An entry {"map", "check", <any of x, y,
ids, local_id, index>, "why": "<one line>", "approved": true} suppresses
the matching violations. Entries without a "why" are invalid; entries not
yet "approved" (by Claude, the coordinator) do not suppress anything and are
listed as pending.
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "crown_v2"))
import kit  # noqa: E402

FR = kit.FR
ALLOW = Path(__file__).resolve().parent / "map_lint_allow.json"
CONFIG = kit.V2 / "lint_config.json"
DOCKS = Path(__file__).resolve().parent / "crown_isles_docks.json"
STRICT = [False]          # --strict-pair: all-primary windows must also come from the same pair
HARD = {"tile", "collision", "copy6x6", "unique", "reach", "needs_surf", "warp_beh", "warp_pair",
        "on_wall", "drift", "corpus"}
ORDER = ["tile", "collision", "elevation", "copy6x6", "unique", "reach", "needs_surf", "warp_beh",
         "warp_pair", "on_wall", "sign", "edge", "drift", "script_xy"]
N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))


def V(check, msg, **k):
    return dict(check=check, msg=msg, **k)


# --------------------------------------------------------------- loading ----
class MapView:
    def __init__(self, name, use_design=False):
        self.name = name
        self.mj = kit.map_json(name)
        if use_design:
            d = kit.load_design(name)
            self.lay = kit.design_layout(d)
            evs = {"object_events": "objects", "warp_events": "warps",
                   "coord_events": "coord_events", "bg_events": "bg_events"}
            for mk, dk in evs.items():
                for a, b in zip(d.get(dk, []), self.mj.get(mk) or []):
                    b["x"], b["y"], b["elevation"] = a["x"], a["y"], a["elevation"]
            self.allow = d.get("lint_allow", [])
        else:
            self.lay = kit.current_layout(self.mj["layout"])
            self.allow = kit.load_design(name).get("lint_allow", []) if kit.design_path(name).exists() else []
        self.objects = self.mj.get("object_events") or []
        self.warps = self.mj.get("warp_events") or []
        self.coords = self.mj.get("coord_events") or []
        self.bgs = self.mj.get("bg_events") or []


def config():
    return json.loads(CONFIG.read_text()) if CONFIG.exists() else {}


# ---------------------------------------------------------------- checks ----
def check_tiles(m):
    lay, out = m.lay, []
    C = kit.corpus(*lay.pair)
    if not C.layouts:
        return [V("corpus", f"no vanilla layout uses {lay.pair}; pick a vanilla tileset pair")]
    P = 2
    for y in range(-P, lay.H + P - 1):
        for x in range(-P, lay.W + P - 1):
            w = (lay.mid(x, y), lay.mid(x + 1, y), lay.mid(x, y + 1), lay.mid(x + 1, y + 1))
            if not C.has(w, strict=STRICT[0]):
                out.append(V("tile", "2x2 window not in vanilla", x=x, y=y, ids=[f"{i:03X}" for i in w]))
    for y in range(lay.H):
        for x in range(lay.W):
            mid, col, el = lay.mid(x, y), lay.col(x, y), lay.elev(x, y)
            if not kit.valid_id(lay.pair, mid):
                out.append(V("collision", f"metatile {mid:03X} does not exist in this tileset pair",
                             x=x, y=y, ids=[f"{mid:03X}"]))
            elif not C.colls.get(mid):
                out.append(V("collision", f"metatile {mid:03X} is never placed in vanilla on this tileset",
                             x=x, y=y, ids=[f"{mid:03X}"]))
            elif col not in C.colls[mid]:
                out.append(V("collision", f"{mid:03X} has collision {col}; vanilla uses {sorted(C.colls[mid])}",
                             x=x, y=y, ids=[f"{mid:03X}"]))
            elif el not in C.elevs[mid]:
                out.append(V("elevation", f"{mid:03X} has elevation {el}; vanilla uses {sorted(C.elevs[mid])}",
                             x=x, y=y, ids=[f"{mid:03X}"]))
    return out


def check_original(m, all_layouts):
    lay, out = m.lay, []
    idx = kit.originality_index()
    hits = defaultdict(list)
    for x, y, key in kit.windows6(lay):
        if key in idx:
            hits[idx[key]].append((x, y))
    for src, xy in sorted(hits.items(), key=lambda kv: -len(kv[1])):
        xs, ys = [p[0] for p in xy], [p[1] for p in xy]
        out.append(V("copy6x6", f"{len(xy)} 6x6 windows copied verbatim from vanilla {src} "
                                f"(top-left corners x {min(xs)}-{max(xs)}, y {min(ys)}-{max(ys)})",
                     x=min(xs), y=min(ys), src=src, n=len(xy)))
    mine_raw, mine_ids = tuple(lay.blocks), tuple(b & 0x3FF for b in lay.blocks)
    for lid, other in all_layouts.items():
        if lid == lay.id or (other.W, other.H) != (lay.W, lay.H):
            continue
        if tuple(other.blocks) == mine_raw:
            out.append(V("unique", f"blockdata identical to {lid}", src=lid))
        elif tuple(b & 0x3FF for b in other.blocks) == mine_ids:
            out.append(V("unique", f"metatile ids identical to {lid} (only collision/elevation differ)", src=lid))
    return out


_LABELS = None
_MT = None


def script_labels():
    """{label: body} over every map's scripts.inc and data/scripts/*.inc."""
    global _LABELS
    if _LABELS is None:
        _LABELS = {}
        for f in list(FR.glob("data/maps/*/scripts.inc")) + list(FR.glob("data/scripts/*.inc")):
            for g in re.finditer(r"^(\w+)::\n(.*?)(?=^\w+::|\Z)", f.read_text(), re.S | re.M):
                _LABELS[g.group(1)] = g.group(2)
    return _LABELS


def metatile_labels():
    global _MT
    if _MT is None:
        _MT = {g.group(1): int(g.group(2), 16) for g in re.finditer(
            r"#define (METATILE_\w+)\s+0x([0-9A-Fa-f]+)", (FR / "include/constants/metatile_labels.h").read_text()
            + (FR / "include/constants/metatile_labels_legends.h").read_text())}
    return _MT


def script_graph(m):
    """Labels reachable from the map's own scripts (through call/goto/
    map_script...), skipping generic Common_/Std_/EventScript_ helpers."""
    L = script_labels()
    p = FR / "data/maps" / m.name / "scripts.inc"
    own = re.findall(r"^(\w+)::", p.read_text(), re.M) if p.exists() else []
    seen, todo = set(), list(own)
    while todo:
        l = todo.pop()
        if l in seen or l not in L:
            continue
        seen.add(l)
        todo += [t for t in re.findall(r"\b[A-Za-z_]\w*\b", L[l])
                 if t in L and t not in seen and not t.startswith(("Common_", "Std_", "EventScript_"))]
    return seen


def script_effects(m):
    """setmetatile calls [(x, y, metatile id, impassable, label)] and
    movement labels used by the map's script graph."""
    L, MT = script_labels(), metatile_labels()
    sets, moves = [], set()
    for l in sorted(script_graph(m)):
        body = L[l]
        for g in re.finditer(r"setmetatile\s+(\d+),\s*(\d+),\s*(\w+),\s*(\w+)", body):
            mt = g.group(3)
            mid = MT.get(mt, int(mt, 0) if re.fullmatch(r"(0x)?[0-9A-Fa-f]+", mt) else None)
            imp = g.group(4) in ("1", "TRUE")
            sets.append((int(g.group(1)), int(g.group(2)), mid, imp, l))
        for g in re.finditer(r"applymovement\s+\w+,\s*(\w+)", body):
            moves.add(g.group(1))
    return sets, sorted(moves)


def opened(lay, sets):
    """Copy of the layout with every script-opened tile (setmetatile with
    impassable 0) applied: E4 doors etc. Elevation is kept, as the engine does."""
    import copy
    o = copy.copy(lay)
    o.blocks = list(lay.blocks)
    for x, y, mid, imp, _ in sets:
        if mid is not None and not imp and 0 <= x < lay.W and 0 <= y < lay.H:
            i = y * lay.W + x
            o.blocks[i] = (o.blocks[i] & 0xF000) | mid
    return o


def starts_for(m, cfg):
    if m.name in cfg.get("starts", {}):
        return [tuple(p) for p in cfg["starts"][m.name]]
    if m.name.startswith("JohtoIsle_") and DOCKS.exists():
        dk = json.loads(DOCKS.read_text()).get(m.name, {})
        if "arrival" in dk:
            return [tuple(dk["arrival"])]
    return [(m.warps[0]["x"], m.warps[0]["y"])] if m.warps else []


def movement_steps(label):
    body = script_labels().get(label, "")
    d = {"up": (0, -1), "down": (0, 1), "left": (-1, 0), "right": (1, 0)}
    return [d[g.group(1)] for g in re.finditer(r"^\s*(?:walk|walk_fast|walk_slow|walk_faster|player_run|walk_slowest)_(up|down|left|right)\s*$",
                                               body, re.M)]


def check_reach(m, cfg, mapids):
    sets, _ = script_effects(m)
    lay, out = opened(m.lay, sets), []
    closed_by_script = {(x, y) for x, y, _, imp, _ in sets if imp}
    starts = starts_for(m, cfg)
    if not starts:
        return [V("reach", "no entry warp / start tile to search from")]
    mv = cfg.get("entry_movement", {}).get(m.name)
    if mv:                                     # scripted walk-in on arrival (E4 rooms)
        x, y = starts[0]
        path = []
        for dx, dy in movement_steps(mv):
            x, y = x + dx, y + dy
            path.append((x, y))
        walls = [p for p in path[:-1] if not (0 <= p[0] < lay.W and 0 <= p[1] < lay.H) or lay.col(*p)]
        if walls:
            out.append(V("script_xy", f"entry walk {mv} passes collision tiles {walls} (scripted, allowed, "
                                      "but keep it the same corridor)"))
        if not path or lay.col(x, y):
            out.append(V("reach", f"entry walk {mv} from warp 0 ends on a blocked tile ({x},{y})"))
        else:
            starts = [(x, y)]
    surf_ok = m.name in cfg.get("surf_allowed", {})
    otiles = {(o["x"], o["y"]) for o in m.objects}
    R = kit.reach(lay, starts, blocked=otiles - set(starts), surf=True)

    def status(tiles):
        got = [R[t] for t in tiles if t in R]
        if not got:
            return "no"
        return "foot" if not all(got) else "surf"

    def judge(kind, what, st, **k):
        if st == "no":
            out.append(V("reach", f"{kind} {what} unreachable from {starts[0]}", **k))
        elif st == "surf" and not surf_ok:
            out.append(V("needs_surf", f"{kind} {what} reachable only with SURF (map not surf-allowed)", **k))

    for i, w in enumerate(m.warps):
        x, y = w["x"], w["y"]
        b = kit.behavior(lay.pair, lay.mid(x, y))
        sib = any(o is not w and o["dest_map"] == w["dest_map"] and
                  kit.behavior(lay.pair, lay.mid(o["x"], o["y"])) in kit.MB_WARP for o in m.warps)
        if i == 0 and mv:
            pass                                   # arrival point of the scripted entry walk
        elif sib and b not in kit.MB_WARP and lay.col(x, y):
            pass                                   # dummy side warp of a wide exit, on a wall (as vanilla)
        else:
            # doors (MB_WARP_DOOR) fire from the tile below, facing north (TryDoorWarp)
            judge("warp", f"#{i} at ({x},{y})", status([(x, y)] + ([(x, y + 1)] if b == 0x69 else [])),
                  index=i, x=x, y=y)
        if b not in kit.MB_WARP and (sib or (x, y) in closed_by_script or (i == 0 and mv)):
            pass                                  # side of a wide doorway / arrival-only (scripts close it)
        elif b not in kit.MB_WARP:
            out.append(V("warp_beh", f"warp #{i} at ({x},{y}) sits on {lay.mid(x, y):03X} behaviour "
                                     f"0x{b or 0:02X} ({kit.MB_NAMES.get(b, '?')}), not a door/ladder/stairs/exit",
                         index=i, x=x, y=y))
        # pairing
        dname = mapids.get(w["dest_map"])
        if dname:
            dw = kit.map_json(dname).get("warp_events") or []
            j = int(w["dest_warp_id"])
            if j >= len(dw):
                out.append(V("warp_pair", f"warp #{i} -> {dname} warp {j}, which doesn't exist", index=i))
            elif mapids.get(dw[j]["dest_map"]) != m.name:
                out.append(V("warp_pair", f"warp #{i} -> {dname} #{j}, which leads to {dw[j]['dest_map']} "
                                          f"instead of back here", index=i))
    for k, o in enumerate(m.objects):
        x, y = o["x"], o["y"]
        lid = o.get("local_id") or f"object#{k + 1}"
        if not (0 <= x < lay.W and 0 <= y < lay.H):
            out.append(V("on_wall", f"{lid} at ({x},{y}) is outside the map", local_id=lid))
            continue
        if lay.col(x, y):
            out.append(V("on_wall", f"{lid} stands on a collision tile ({lay.mid(x, y):03X}) at ({x},{y})",
                         local_id=lid, x=x, y=y))
        talk = [(x + dx, y + dy) for dx, dy in N4]
        for dx, dy in N4:                      # talking across a counter
            cx, cy = x + dx, y + dy
            if 0 <= cx < lay.W and 0 <= cy < lay.H and kit.behavior(lay.pair, lay.mid(cx, cy)) == kit.MB_COUNTER:
                talk.append((cx + dx, cy + dy))
        if str(o.get("script", "0")) in ("0x0", "0", "", "NULL"):
            # no talk script (e.g. Ho-Oh): reached through a coord event whose
            # script moves/uses it
            L = script_labels()
            trig = [(c["x"], c["y"]) for c in m.coords if lid in L.get(c.get("script", ""), "")]
            if trig:
                judge("object", f"{lid} (via its coord trigger)", status(trig),
                      local_id=lid, x=x, y=y)
                continue
        judge("object", f"{lid} at ({x},{y})", status(talk), local_id=lid, x=x, y=y)
    for i, c in enumerate(m.coords):
        judge("coord event", f"#{i} at ({c['x']},{c['y']})", status([(c["x"], c["y"])]), index=i,
              x=c["x"], y=c["y"])
    for i, b in enumerate(m.bgs):
        x, y = b["x"], b["y"]
        near = [(x + dx, y + dy) for dx, dy in N4]
        if b.get("type") == "hidden_item":
            judge("hidden item", f"#{i} at ({x},{y})", status(near + [(x, y)]), index=i, x=x, y=y)
        elif status(near) == "no":
            out.append(V("sign", f"bg event #{i} ({b.get('type')}) at ({x},{y}) can't be faced", index=i, x=x, y=y))
    return out


@kit.lru_cache(None)
def edge_ok_ids(pair):
    """ids that appear on an outer row/column of a vanilla map, on a side
    with no map connection (so the border shows there)."""
    usage = defaultdict(set)                     # layout -> sides with connections (per user map)
    users = defaultdict(list)
    for name, mj in kit.vanilla_maps().items():
        sides = {c["direction"] for c in (mj.get("connections") or [])}
        users[mj["layout"]].append(sides)
    ok = set()
    for l in kit.corpus(*pair).layouts:
        if not users.get(l.id):
            continue
        open_sides = {s for s in ("up", "down", "left", "right") if any(s not in u for u in users[l.id])}
        for s in open_sides:
            if s == "up":
                cells = [(x, 0) for x in range(l.W)]
            elif s == "down":
                cells = [(x, l.H - 1) for x in range(l.W)]
            elif s == "left":
                cells = [(0, y) for y in range(l.H)]
            else:
                cells = [(l.W - 1, y) for y in range(l.H)]
            ok |= {l.mid(x, y) for x, y in cells}
    return ok


def check_edges(m):
    lay, out = m.lay, []
    if m.mj.get("connections"):
        return out
    pair = lay.pair
    ok = edge_ok_ids(pair)
    C = kit.corpus(*pair)
    runs = defaultdict(list)
    for side, cells, outside in (
            ("top", [(x, 0) for x in range(lay.W)], (0, -1)),
            ("bottom", [(x, lay.H - 1) for x in range(lay.W)], (0, 1)),
            ("left", [(0, y) for y in range(lay.H)], (-1, 0)),
            ("right", [(lay.W - 1, y) for y in range(lay.H)], (1, 0))):
        for x, y in cells:
            mid = lay.mid(x, y)
            cls = kit.mb_class(kit.behavior(pair, mid) or 0)
            bmid = lay.mid(x + outside[0], y + outside[1])
            bcls = kit.mb_class(kit.behavior(pair, bmid) or 0)
            why = None
            if cls and cls != bcls:
                why = f"{cls} ({mid:03X}) meets the edge, border is {bmid:03X}"
            elif mid not in ok and C.id_count.get(mid, 0) >= 3 and mid != bmid:
                why = f"{mid:03X} never touches an open map edge in vanilla"
            if why:
                runs[(side, why)].append((x, y))
    for (side, why), cells in runs.items():
        out.append(V("edge", f"{side} edge: {why} at " + ", ".join(f"({x},{y})" for x, y in cells[:6])
                     + (f" +{len(cells) - 6}" if len(cells) > 6 else ""), x=cells[0][0], y=cells[0][1]))
    return out


def check_drift(m):
    if not kit.design_path(m.name).exists():
        return []
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import apply_crown_v2 as A
    changed, problems = A.apply(check=True, only={m.name})
    out = [V("drift", f"built data differs from the design: {c} (run apply_crown_v2.py)") for c in changed]
    out += [V("drift", f"design invalid: {p}") for p in problems]
    return out


def check_scripts(m):
    p = FR / "data/maps" / m.name / "scripts.inc"
    if not p.exists():
        return []
    t = p.read_text()
    hits = []
    for pat, what in ((r"setobjectxyperm\s+(\w+),\s*(\d+),\s*(\d+)", "setobjectxyperm"),
                      (r"setobjectxy\s+(\w+),\s*(\d+),\s*(\d+)", "setobjectxy"),
                      (r"(?:warp|warpsilent|warpdoor)\s+(MAP_\w+),\s*(-?\d+),\s*(\d+),\s*(\d+)", "warp-to-xy")):
        for g in re.finditer(pat, t):
            hits.append(f"{what} {', '.join(g.groups())}")
    sets, moves = script_effects(m)
    for x, y, mid, imp, l in sets:
        hits.append(f"setmetatile {x},{y} -> {mid:03X}{' (impassable)' if imp else ''} in {l}")
    hits = list(dict.fromkeys(h for h in hits if not h.startswith("setmetatile ") or " -> " in h))
    out = [V("script_xy", h) for h in hits]
    if moves:
        out.append(V("script_xy", f"movement scripts (walk paths must stay clear): {', '.join(moves)}"))
    return out


# ------------------------------------------------------------- allowlist ----
def load_allow(extra):
    ents = []
    if ALLOW.exists():
        ents += json.loads(ALLOW.read_text()).get("entries", [])
    ents += extra
    return ents


def allowed(v, mapname, ents, pending):
    for e in ents:
        if e.get("map") != mapname or e.get("check") != v["check"]:
            continue
        if any(k in v and e[k] != v[k] for k in e if k not in ("map", "check", "why", "approved", "approved_by")):
            continue
        if any(k not in v for k in e if k not in ("map", "check", "why", "approved", "approved_by")):
            continue
        if not str(e.get("why", "")).strip():
            pending.append(f"allowlist entry without a 'why' (ignored): {e}")
            continue
        if e.get("approved") is not True:
            pending.append(f"allowlist entry pending approval: {e}")
            continue
        return True
    return False


# ------------------------------------------------------------------ main ----
def lint(names, use_design=False):
    cfg = config()
    mapids = {}
    for p in (FR / "data/maps").glob("*/map.json"):
        mapids[json.loads(p.read_text())["id"]] = p.parent.name
    L = {l["id"]: l for l in kit.layouts_json()["layouts"] if l}
    all_layouts = dict(kit.vanilla_layouts())
    for lid in L:
        if lid not in kit.vanilla_layouts():
            try:
                all_layouts[lid] = kit.current_layout(lid, L)
            except FileNotFoundError:
                pass
    results = {}
    for n in names:
        m = MapView(n, use_design)
        if use_design:
            all_layouts[m.lay.id] = m.lay
        vs = (check_tiles(m) + check_original(m, all_layouts) + check_reach(m, cfg, mapids)
              + check_edges(m) + ([] if use_design else check_drift(m)) + check_scripts(m))
        ents = load_allow(m.allow)
        pending = []
        kept = [v for v in vs if not allowed(v, n, ents, pending)]
        results[n] = (m, kept, sorted(set(pending)), len(vs) - len(kept))
    return results


def report(results, verbose=False):
    lines = []
    hdr = ["map", "size", "tiles"] + ORDER + ["allowed"]
    lines.append("| " + " | ".join(hdr) + " |")
    lines.append("|" + "---|" * len(hdr))
    for n, (m, vs, pending, nallow) in results.items():
        c = defaultdict(int)
        for v in vs:
            c[v["check"]] += 1
        cells = [n, f"{m.lay.W}x{m.lay.H}", m.lay.secondary.replace("gTileset_", "")]
        cells += [str(c[k]) if c[k] else "." for k in ORDER] + [str(nallow) if nallow else "."]
        lines.append("| " + " | ".join(cells) + " |")
    det = []
    for n, (m, vs, pending, nallow) in results.items():
        if not vs and not pending:
            continue
        det.append(f"\n### {n}  ({m.lay.id}, {m.lay.primary[9:]}+{m.lay.secondary[9:]})")
        by = defaultdict(list)
        for v in vs:
            by[v["check"]].append(v)
        for k in ORDER + ["corpus"]:
            if k not in by:
                continue
            items = by[k]
            sev = "ERROR" if k in HARD else "warn"
            if k == "tile":
                grp = defaultdict(list)
                for v in items:
                    grp[tuple(v["ids"])].append((v["x"], v["y"]))
                det.append(f"- {sev} tile: {len(items)} unseen 2x2 windows ({len(grp)} distinct); ids TL TR BL BR @ x,y:")
                shown = list(grp.items()) if verbose else list(grp.items())[:12]
                for ids, xy in shown:
                    det.append(f"  - {' '.join(ids)} @ " + " ".join(f"{x},{y}" for x, y in xy[:12])
                               + (f" (+{len(xy) - 12})" if len(xy) > 12 else ""))
                if len(shown) < len(grp):
                    det.append(f"  - ... {len(grp) - len(shown)} more distinct windows (-v lists all)")
            else:
                lim = len(items) if verbose else 8
                for v in items[:lim]:
                    det.append(f"- {sev} {k}: {v['msg']}" + (f" @ {v['x']},{v['y']}" if 'x' in v and k in
                                                             ('collision', 'elevation') else ""))
                if len(items) > lim:
                    det.append(f"- ... {len(items) - lim} more {k} (-v lists all)")
        for p in pending:
            det.append(f"- note: {p}")
    return "\n".join(lines), "\n".join(det)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    names = [a for a in argv if not a.startswith("-") and not a.endswith(".md")
             and not (len(a) == 1 and "--group" in argv)]
    if "--group" in argv:
        g = argv[argv.index("--group") + 1]
        names = [n for n in names if n != g] + kit.GROUPS[g.upper()]
    if "--all-crown" in argv:
        names = kit.ALL_MAPS
    if not names:
        print(__doc__)
        return 2
    STRICT[0] = "--strict-pair" in argv
    w = kit.check_upstream()
    if w:
        print("note:", w)
    res = lint(names, use_design="--design" in argv)
    table, det = report(res, verbose="-v" in argv)
    print(table)
    print(det)
    hard = sum(1 for _, vs, _, _ in res.values() for v in vs if v["check"] in HARD)
    bad = sum(1 for _, vs, _, _ in res.values() if any(v["check"] in HARD for v in vs))
    print(f"\nmap_lint: {len(res)} maps, {bad} failing, {hard} hard violations")
    if "--md" in argv:
        out = Path(argv[argv.index("--md") + 1])
        per = ", ".join(f"{n} {sum(1 for v in vs if v['check'] in HARD)}" for n, (_, vs, _, _) in res.items())
        out.write_text(
            "# map_lint baseline\n\n"
            f"`python3 tools_legacy/map_lint.py {' '.join(argv)}`{' (strict pair)' if STRICT[0] else ''}\n\n"
            f"Maps: {len(res)}; failing: {bad}; hard violations: {hard}.\n\n"
            f"Hard violations per map: {per}.\n\n"
            "Columns count violations per check (`.` = none); for copy6x6 / unique the count is the "
            "number of vanilla layouts copied / matched. ERROR checks: " + ", ".join(sorted(HARD)) +
            ". Run with -v for every window.\n\n" + table + "\n" + det + "\n")
        print("wrote", out)
    return 1 if hard else 0


if __name__ == "__main__":
    sys.exit(main())
