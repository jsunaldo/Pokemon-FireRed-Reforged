#!/usr/bin/env python3
"""Johto object / sign position audit against Crystal (Python 3.9, read-only unless --apply).

For every Johto map that can be paired with a Crystal map (same dimensions + same name, or a constant offset found by matching warp
coordinates), compares object_events (NPCs, trainers, item balls, boulders, rocks, cut trees, berry trees) and bg_events (signs,
hidden items) with the Crystal Legacy map (preferred) or vanilla pokecrystal.  One Crystal step (16 px) == one of our metatiles.

Reports (planning/johto_object_positions.md):
  displaced   our object more than 1 tile (Chebyshev) from its Crystal counterpart
  bad tile    object on a collision tile, or object elevation != tile elevation, or unreachable by walking
  missing     Crystal objects with no counterpart in ours
--apply moves clear cases to the Crystal coordinates (+offset) in data/maps/<Map>/map.json:
  same function (item/boulder/rock/tree class or compatible person family), target walkable, unoccupied, reachable, not a scene object.

Usage: check_obj_positions.py [--md OUT.md] [--apply] [--maps A B ...]"""
import json, os, re, sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import check_map_edges as cme  # noqa: E402

LEG = Path(os.path.expanduser("~/Pokemon Legacy Sources/Pokemon_Crystal_Legacy"))
VAN = ROOT.parent / "pokecrystal"

# maps other agents own right now / being ported: never touched by --apply (still reported)
SKIP_APPLY = re.compile(
    r"^(Route28|Route39_Barn|Route39_FarmHouse|SproutTower_.*|GoldenrodCity_DepartmentStore.*|GoldenrodCity_UndergroundEntrance|"
    r"GoldenrodCity_UndergroundStorage|GoldenrodCity_UndergroundSwitches|GoldenrodCity_UndergroundTunnel|GoldenrodCity_TrainStation|"
    r"Mahoganytown|MahoganyTown_.*|BlackthornCity_House3|LakeOfRage_House.*|DragonsDen_.*|CianwoodHouse3|CianwoodShop|"
    r"BurnedTower_.*|EcruteakCity_SageOffice.*|MtSilver_.*|TinTower_.*|.*PokemonCenter|.*Pokecenter)$")

ALIAS = {  # Crystal map -> our map
    "NationalPark": "NationalPark_Normal", "NationalParkBugContest": "NationalPark_BugContest",
    "MountMortar1FOutside": "MtMortar_1F_North", "MountMortar1FInside": "MtMortar_1F_South", "MountMortar2FInside": "MtMortar_2F",
    "MountMortarB1F": "MtMortar_B1F", "IcePathB2FMahoganySide": "IcePath_B2F", "WhirlIslandLugiaChamber": "WhirlIslands_LugiaChamber",
    "WhirlIslandB1F": "WhirlIslands_B1F", "WhirlIslandB2F": "WhirlIslands_B2F", "SilverCaveOutside": "MtSilver_Outside",
    "DarkCaveVioletEntrance": "DarkCave_NorthSide", "DarkCaveBlackthornEntrance": "DarkCave_SouthSide",
    "TohjoFalls": "TohjoFalls_Cavern", "OlivinePort": "OlivineCity_PortOutside", "TinTowerRoof": "TinTower_RoofDay",
    "MahoganyTown": "Mahoganytown", "SilverCaveRoom1": "MtSilver_1F_WaterfallRoom", "SilverCaveRoom2": "MtSilver_2F",
    "SilverCaveRoom3": "MtSilver_3F", "RuinsOfAlphOutside": "RuinsOfAlph_Outside", "SlowpokeWellB1F": "SlowpokeWell_B1F",
    "SlowpokeWellB2F": "SlowpokeWell_B2F", "UnionCaveB1F": "UnionCave_B1F", "UnionCaveB2F": "UnionCave_B2F", "UnionCave1F": "UnionCave_1F",
    "IlexForest": "IlexForest", "EcruteakGym": "EcruteakCity_Gym", "VioletGym": "VioletCity_Gym", "OlivineGym": "OlivineCity_Gym",
    "AzaleaGym": "AzaleaTown_Gym", "BlackthornGym1F": "BlackthornCity_Gym", "GoldenrodGym": "GoldenrodCity_Gym",
    "MahoganyGym": "MahoganyTown_Gym", "CianwoodGym": "CianwoodGym", "ElmsLab": "NewBarkTown_Lab",
    "PlayersHouse1F": "NewBarkTown_PlayersHouse_1F", "PlayersHouse2F": "NewBarkTown_PlayersHouse_2F",
}
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())

SURF = {0x10, 0x11, 0x12, 0x13, 0x15, 0x1A, 0x1B, 0x72, 0x73}
FEMALE = {"LASS", "TEACHER", "COOLTRAINER_F", "POKEFAN_F", "GRANNY", "NURSE", "RECEPTIONIST", "SWIMMER_GIRL", "BEAUTY", "KIMONO_GIRL",
          "TWIN", "ROCKET_GIRL", "MOM", "REDS_MOM", "DAISY", "JASMINE", "WHITNEY", "MISTY", "ERIKA", "SABRINA", "KAREN", "CLAIR", "JANINE",
          "LINK_RECEPTIONIST", "PHARMACIST_F", "KRIS"}
O_FEMALE = {"LASS", "BEAUTY", "WOMAN_1", "WOMAN_2", "WOMAN_3", "OLD_WOMAN", "COOLTRAINER_F", "PICNICKER", "NURSE", "KIMONO_GIRL", "CRUSH_GIRL",
            "WORKER_F", "LITTLE_GIRL", "SWIMMER_F_WATER", "SWIMMER_F_LAND", "TUBER_F", "CHANNELER", "ROCKET_F", "CABLE_CLUB_RECEPTIONIST",
            "MOM", "DAISY", "JOHTO_WHITNEY", "JOHTO_JASMINE", "JOHTO_CLAIR", "JANINE", "MISTY", "ERIKA", "SABRINA", "UNION_ROOM_RECEPTIONIST"}


def rd(p):
    return Path(p).read_text(errors="replace")


# ------------------------------------------------------------------ Crystal side
def cry_dims(src):
    consts = {}
    for m in re.finditer(r"map_const (\w+),\s*(\d+),\s*(\d+)", rd(src / "constants/map_constants.asm")):
        consts[m.group(1)] = (int(m.group(2)) * 2, int(m.group(3)) * 2)     # blocks -> steps
    out = {}
    for m in re.finditer(r"map_attributes (\w+), (\w+),", rd(src / "data/maps/attributes.asm")):
        if m.group(2) in consts:
            out[m.group(1)] = consts[m.group(2)]
    return out


def split_args(s):
    return [a.strip() for a in s.split(";")[0].split(",")]


def parse_crystal(path):
    txt = rd(path)
    labels = {}
    cur = None
    for ln in txt.splitlines():
        m = re.match(r"^(\w+):", ln)
        if m:
            cur = m.group(1)
            labels[cur] = []
        elif cur and ln.strip():
            labels[cur].append(ln.strip())
    warps, objs, bgs = [], [], []
    for ln in txt.splitlines():
        s = ln.strip()
        if s.startswith("warp_event"):
            a = split_args(s[len("warp_event"):])
            warps.append((int(a[0]), int(a[1]), a[2]))
        elif s.startswith("object_event"):
            a = split_args(s[len("object_event"):])
            body = labels.get(a[11], [])
            first = body[0] if body else ""
            objs.append(dict(x=int(a[0]), y=int(a[1]), sprite=a[2].replace("SPRITE_", ""), move=a[3], otype=a[9], script=a[11],
                             flag=a[12] if len(a) > 12 else "", first=first))
        elif s.startswith("bg_event"):
            a = split_args(s[len("bg_event"):])
            body = labels.get(a[3], []) if len(a) > 3 else []
            bgs.append(dict(x=int(a[0]), y=int(a[1]), btype=a[2], script=a[3] if len(a) > 3 else "", first=body[0] if body else ""))
    return warps, objs, bgs


def cry_class(o):
    sp = o["sprite"]
    if o["otype"] == "OBJECTTYPE_ITEMBALL" or sp == "POKE_BALL":
        return "item"
    if sp == "BOULDER": return "boulder"
    if sp == "ROCK": return "rock"
    if sp == "FRUIT_TREE": return "berry"
    return "person"


def our_class(o):
    g = str(o.get("graphics_id", "")).replace("OBJ_EVENT_GFX_", "")
    if g == "ITEM_BALL": return "item"
    if g == "PUSHABLE_BOULDER": return "boulder"
    if g == "ROCK_SMASH_ROCK": return "rock"
    if g == "BERRY_TREE": return "berry"
    if g in ("CUT_TREE", "WHIRLPOOL", "TRICK_HOUSE_STATUE"): return "other"
    return "person"


def fam_ok(c, o):
    cf = c["sprite"] in FEMALE
    of = str(o.get("graphics_id", "")).replace("OBJ_EVENT_GFX_", "") in O_FEMALE
    # only call it a mismatch when both sides are clear person sprites of opposite sex
    return cf == of or c["sprite"] in ("SAGE", "OFFICER", "SCIENTIST") or True and (cf == of)


def cry_walk_grid(cn, cdims):
    """Crystal step grid of walkable booleans from blk + tileset collision (None if unavailable)"""
    try:
        for src in (LEG, VAN):
            mp = src / "data/maps/maps.asm"
            m = re.search(r"^\s+map %s, TILESET_(\w+)," % cn, rd(mp), re.M)
            blkp = src / "maps" / ("%s.blk" % cn)
            if m and blkp.exists():
                break
        else:
            return None
        coll = []
        for ln in rd(src / ("data/tilesets/%s_collision.asm" % m.group(1).lower())).splitlines():
            mm = re.match(r"\s*tilecoll (.*?)\s*(;|$)", ln)
            if mm:
                coll.append([x.strip() for x in mm.group(1).split(",")])
        W, H = cdims[cn][0] // 2, cdims[cn][1] // 2
        blk = blkp.read_bytes()
        if len(blk) != W * H:
            return None
        blocked = lambda n: "WALL" in n or n in ("PIT", "BOOKSHELF", "TV", "COUNTER", "DESK", "LEDGE") or n.endswith("TREE") or n == "TOWN_MAP"
        g = {}
        for by in range(H):
            for bx in range(W):
                c = coll[blk[by * W + bx]] if blk[by * W + bx] < len(coll) else ["WALL"] * 4
                for i, (dx, dy) in enumerate(((0, 0), (1, 0), (0, 1), (1, 1))):
                    g[(bx * 2 + dx, by * 2 + dy)] = not blocked(c[i])
        return g
    except Exception:
        return None


def terrain_agree(O, on, g, off, cd):
    """fraction of Crystal steps whose walkability equals ours at +offset"""
    if g is None:
        return None
    tot = ok = 0
    for (x, y), w in g.items():
        t = O.tile(on, x + off[0], y + off[1])
        if t is None:
            continue
        tot += 1
        ok += (t[0] == 0) == w
    return ok / tot if tot else None


# ------------------------------------------------------------------ pairing of maps
def candidates(ctx, cdims):
    ours = {n: m for n, m in ctx.maps.items()}
    ournorm = defaultdict(list)
    for n in ours:
        ournorm[norm(n)].append(n)
    for cn in sorted(cdims):
        on = ALIAS.get(cn)
        if on and on in ours:
            yield cn, on
        elif norm(cn) in ournorm:
            for n in ournorm[norm(cn)]:
                yield cn, n


def best_offset(cwarps, owarps):
    """constant offset (dx,dy) mapping Crystal warp coords onto ours; (dx,dy,hits)"""
    cw = [(x, y) for x, y, _ in cwarps]
    if not cw or not owarps:
        return None
    best = None
    for ox, oy in owarps:
        for cx, cy in cw:
            dx, dy = ox - cx, oy - cy
            hits = sum(1 for x, y in cw if (x + dx, y + dy) in owarps)
            if best is None or hits > best[2]:
                best = (dx, dy, hits)
    return best


# ------------------------------------------------------------------ our side
class Ours:
    def __init__(self):
        self.ctx = cme.Ctx()
        self._b = {}

    def size(self, n):
        return self.ctx.size(n)

    def tile(self, n, x, y):
        Wd, Ht = self.ctx.size(n)
        if not (0 <= x < Wd and 0 <= y < Ht):
            return None
        if n not in self._b:
            self._b[n] = self.ctx.blocks(n)
        v = self._b[n][y * Wd + x]
        l = self.ctx.layout(n)
        try:
            at = self.ctx.attrs.get(l, v & 0x3FF)
        except Exception:
            at = 0
        return ((v >> 10) & 3, v >> 12, at & 0x1FF)       # collision, elevation, behavior

    def reach(self, n):
        m = self.ctx.maps[n]
        Wd, Ht = self.ctx.size(n)
        seeds = [(w["x"], w["y"]) for w in m.get("warp_events") or []]
        for c in m.get("connections") or []:
            d = c["direction"]
            if d in ("left", "west"): seeds += [(0, y) for y in range(Ht)]
            if d in ("right", "east"): seeds += [(Wd - 1, y) for y in range(Ht)]
            if d in ("up", "north"): seeds += [(x, 0) for x in range(Wd)]
            if d in ("down", "south"): seeds += [(x, Ht - 1) for x in range(Wd)]
        seen = set()
        st = []
        for s in seeds:
            t = self.tile(n, *s)
            if t is not None:
                seen.add(s); st.append(s)
        while st:
            x, y = st.pop()
            a = self.tile(n, x, y)
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                p = (x + dx, y + dy)
                if p in seen:
                    continue
                b = self.tile(n, *p)
                if b is None or b[0] != 0:
                    continue
                water = a[2] in SURF or b[2] in SURF
                if not water and a[1] not in (0, 15) and b[1] not in (0, 15) and a[1] != b[1]:
                    continue
                seen.add(p); st.append(p)
        return seen

    def talkable(self, n, reach, x, y, cls):
        """player can stand next to it (or, for persons, talk across a 1-tile counter)"""
        if (x, y) in reach:
            return True
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if (x + dx, y + dy) in reach:
                return True
            mid = self.tile(n, x + dx, y + dy)
            if cls == "person" and mid is not None and mid[0] != 0 and (x + 2 * dx, y + 2 * dy) in reach:
                return True
        return False

    def scene_ids(self, n):
        """local ids (1-based) that a script walks (applymovement/setobjectxy/moveobject) - treated as scene objects"""
        ids = set()
        d = ROOT / "data/maps" / n
        for f in list(d.glob("*.inc")) + list(d.glob("*.pory")):
            for m in re.finditer(r"(?:applymovement|setobjectxy|setobjectxyperm|moveobjectoffscreen|turnobject|setobjectmovementtype)\s+(\w+)", rd(f)):
                a = m.group(1)
                if a.isdigit():
                    ids.add(int(a))
        return ids


def match(cobjs, oobjs, off):
    """greedy min-distance assignment inside each class.  -> pairs [(ci, oi, dist, strong)], unmatched c, unmatched o"""
    pairs = []
    usedc, usedo = set(), set()
    cand = []
    for ci, c in enumerate(cobjs):
        cc = cry_class(c)
        for oi, o in enumerate(oobjs):
            oc = our_class(o)
            if cc != oc:
                continue
            dx, dy = o["x"] - (c["x"] + off[0]), o["y"] - (c["y"] + off[1])
            dist = max(abs(dx), abs(dy))
            strong = True
            if cc == "person":
                of = str(o.get("graphics_id", "")).replace("OBJ_EVENT_GFX_", "") in O_FEMALE
                strong = (c["sprite"] in FEMALE) == of
            cand.append((dist + (0 if strong else 3) + 0.01 * (abs(dx) + abs(dy)), ci, oi, dist, strong))
    cand.sort()
    for cost, ci, oi, dist, strong in cand:
        if ci in usedc or oi in usedo:
            continue
        if cost > 12:
            continue
        usedc.add(ci); usedo.add(oi)
        pairs.append((ci, oi, dist, strong))
    return pairs, [i for i in range(len(cobjs)) if i not in usedc], [i for i in range(len(oobjs)) if i not in usedo]


def match_bg(cbgs, obgs, off):
    pairs = []
    usedc, usedo = set(), set()
    cand = []
    for ci, c in enumerate(cbgs):
        cc = "hidden" if c["btype"] == "BGEVENT_ITEM" else "sign"
        for oi, o in enumerate(obgs):
            oc = "hidden" if o["type"] == "hidden_item" else "sign"
            if cc != oc:
                continue
            dx, dy = o["x"] - (c["x"] + off[0]), o["y"] - (c["y"] + off[1])
            cand.append((max(abs(dx), abs(dy)) + 0.01 * (abs(dx) + abs(dy)), ci, oi))
    cand.sort()
    for cost, ci, oi in cand:
        if ci in usedc or oi in usedo or cost > 12:
            continue
        usedc.add(ci); usedo.add(oi)
        pairs.append((ci, oi, int(cost)))
    return pairs, [i for i in range(len(cbgs)) if i not in usedc], [i for i in range(len(obgs)) if i not in usedo]


def oname(o):
    return "%s %s" % (str(o.get("graphics_id", "")).replace("OBJ_EVENT_GFX_", ""), str(o.get("script", "")).split("_EventScript_")[-1].replace("JohtoItem_Find_", "item:"))


def cname(c):
    f = c["first"]
    extra = ""
    if f.startswith("itemball") or f.startswith("hiddenitem"):
        extra = " " + f.replace("itemball ", "item:").replace("hiddenitem ", "hidden:")
    return "%s %s%s" % (c["sprite"], c["script"], extra)


def main():
    args = sys.argv[1:]
    apply = "--apply" in args
    md = None
    only = set()
    if "--md" in args:
        md = args[args.index("--md") + 1]
    if "--maps" in args:
        only = set(a for a in args[args.index("--maps") + 1:] if not a.startswith("--"))
    O = Ours()
    leg_dims, van_dims = cry_dims(LEG), cry_dims(VAN)
    cdims = dict(van_dims); cdims.update(leg_dims)
    region = {}
    for n, m in O.ctx.maps.items():
        l = O.ctx.layouts.get(m.get("layout"), {})
        ts = "%s %s" % (l.get("primary_tileset"), l.get("secondary_tileset"))
        region[n] = "J" if "Hns" in ts else "?"
    rows = defaultdict(list)       # map -> report rows
    stats = dict(maps=0, objs=0, disp=0, fixed=0, left=0, bad=0, missing=0)
    fixes = []                     # (map, idx, old, new, why)
    leftlog = []
    skiplog = []
    paired = []
    seenpair = set()
    for cn, on in candidates(O.ctx, cdims):
        if region.get(on) != "J" or on in seenpair:
            continue
        if only and on not in only and cn not in only:
            continue
        try:
            Wd, Ht = O.size(on)
        except Exception:
            continue
        cpath = LEG / "maps" / ("%s.asm" % cn)
        src = "Legacy"
        if not cpath.exists():
            cpath = VAN / "maps" / ("%s.asm" % cn); src = "vanilla"
        if not cpath.exists():
            continue
        m = O.ctx.maps[on]
        cw, cobjs, cbgs = parse_crystal(cpath)
        owarps = {(w["x"], w["y"]) for w in m.get("warp_events") or []}
        cd = cdims[cn]
        off, how = None, ""
        bo = best_offset(cw, owarps)
        if (Wd, Ht) == cd:
            off, how = (0, 0), "same size %dx%d" % cd
            if bo and bo[2] > 0 and (bo[0], bo[1]) != (0, 0) and bo[2] > sum(1 for x, y, _ in cw if (x, y) in owarps):
                off, how = (bo[0], bo[1]), "size matches; warps fit offset"
        elif bo and len(cw) > 1 and (bo[2] == len(cw) or (len(cw) >= 4 and bo[2] >= len(cw) - 1)):
            off, how = (bo[0], bo[1]), "warp offset (%+d,%+d), %d/%d warps; ours %dx%d vs Crystal %dx%d" % (bo[0], bo[1], bo[2], len(cw), Wd, Ht, cd[0], cd[1])
        if off is None:
            continue
        seenpair.add(on)
        agree = terrain_agree(O, on, cry_walk_grid(cn, cdims), off, cd)
        trusted = agree is not None and agree >= 0.75
        how += "; terrain agreement %s" % ("n/a" if agree is None else "%d%%" % round(agree * 100))
        # vanilla objects Legacy dropped (e.g. Kiyo) are compared as extras
        extra = []
        if src == "Legacy" and (VAN / "maps" / ("%s.asm" % cn)).exists():
            _, vobjs, vbgs = parse_crystal(VAN / "maps" / ("%s.asm" % cn))
            have = {(c["sprite"], c["x"], c["y"]) for c in cobjs}
            extra = [v for v in vobjs if (v["sprite"], v["x"], v["y"]) not in have and cry_class(v) == "person"]
            for v in extra:
                v["van"] = True
        allc = cobjs + extra
        oobjs = m.get("object_events") or []
        pairs, uc, uo = match(allc, oobjs, off)
        obgs = m.get("bg_events") or []
        bpairs, ubc, ubo = match_bg(cbgs, obgs, off)
        reach = O.reach(on)
        scene = O.scene_ids(on)
        occupied = {(o["x"], o["y"]) for o in oobjs} | owarps | {(b["x"], b["y"]) for b in obgs}
        paired.append((cn, on, how, src, len(allc), len(oobjs)))
        stats["maps"] += 1
        stats["objs"] += len(oobjs)
        for ci, oi, dist, strong in pairs:
            c, o = allc[ci], oobjs[oi]
            tgt = (c["x"] + off[0], c["y"] + off[1])
            cur = (o["x"], o["y"])
            if dist <= 1:
                continue
            stats["disp"] += 1
            note = "displaced %d%s%s" % (dist, "" if strong else " (weak match: sex of sprite differs)", "; Crystal object is vanilla-only (Legacy moved it)" if c.get("van") else "")
            t = O.tile(on, *tgt)
            status = "left"
            why = ""
            if t is None:
                why = "Crystal coordinate off our map"
            elif t[0] != 0:
                why = "our tile at Crystal coordinate is a wall/collision (HnS layout changed here)"
            elif tgt in occupied and tgt != cur:
                why = "Crystal coordinate already occupied by another object/warp/sign"
            elif tgt not in reach and cur in reach:
                why = "Crystal coordinate not reachable from any warp/edge in our layout"
            elif (oi + 1) in scene:
                why = "scene object (a script walks it via movement); not moved"
            elif not strong:
                why = "weak match; not moved automatically"
            elif our_class(o) == "person" and c.get("van"):
                why = "vanilla-only object; not auto-moved"
            elif not trusted:
                why = "pairing terrain agreement too low to trust Crystal coordinates (report only)"
            elif SKIP_APPLY.match(on):
                why = "map owned by another agent right now"
            elif t[2] in SURF and our_class(o) != "other":
                why = "Crystal coordinate is water in ours"
            else:
                status = "fix"
            if status == "fix" and apply:
                new = dict(o); new["x"], new["y"] = tgt
                if t[1] not in (0, 15):
                    new["elevation"] = t[1]
                fixes.append((on, oi, cur, tgt, o, new))
                stats["fixed"] += 1
                rows[on].append(("FIXED", oname(o), "(%d,%d) e%s" % (cur + (o.get("elevation"),)), "(%d,%d)" % tgt, note + "; moved to Crystal coordinate (tile e%d)" % t[1]))
            elif status == "fix":
                rows[on].append(("WOULD-FIX", oname(o), "(%d,%d)" % cur, "(%d,%d)" % tgt, note))
            else:
                stats["left"] += 1
                rows[on].append(("LEFT", oname(o), "(%d,%d)" % cur, "(%d,%d)" % tgt, note + "; " + why))
        for ci, oi, dist in bpairs:
            c, o = cbgs[ci], obgs[oi]
            if dist <= 1:
                continue
            stats["disp"] += 1
            tgt = (c["x"] + off[0], c["y"] + off[1])
            t = O.tile(on, *tgt)
            ok = t is not None and t[0] == 0 or (t is not None and o["type"] == "sign")
            note = "%s displaced %d" % (o["type"], dist)
            if trusted and t is not None and t[0] == 0 and o["type"] == "hidden_item" and tgt not in occupied and tgt in reach and not SKIP_APPLY.match(on):
                if apply:
                    new = dict(o); new["x"], new["y"] = tgt
                    if t[1] not in (0, 15): new["elevation"] = t[1]
                    fixes.append((on, -1 - oi, (o["x"], o["y"]), tgt, o, new))
                    stats["fixed"] += 1
                    rows[on].append(("FIXED", "hidden %s" % o.get("item"), "(%d,%d)" % (o["x"], o["y"]), "(%d,%d)" % tgt, note))
                else:
                    rows[on].append(("WOULD-FIX", "hidden %s" % o.get("item"), "(%d,%d)" % (o["x"], o["y"]), "(%d,%d)" % tgt, note))
            else:
                stats["left"] += 1
                rows[on].append(("LEFT", "%s %s" % (o["type"], o.get("item", "")), "(%d,%d)" % (o["x"], o["y"]), "(%d,%d)" % tgt,
                                 note + "; signs are tied to buildings/signposts in the HnS layout, so left" if o["type"] == "sign" else note + "; Crystal tile not walkable/free/reachable in ours"))
        for ci in uc:
            c = allc[ci]
            if cry_class(c) == "person" and c.get("van"):
                pass
            stats["missing"] += 1
            rows[on].append(("MISSING", "-", "-", "(%d,%d)" % (c["x"] + off[0], c["y"] + off[1]), "Crystal %s has no counterpart%s" % (cname(c), " (vanilla only)" if c.get("van") else "")))
    # tile problems on every Johto map (no Crystal pairing needed)
    bad_all = defaultdict(list)
    for on in sorted(O.ctx.maps):
        if region.get(on) != "J" or (only and on not in only):
            continue
        m = O.ctx.maps[on]
        try:
            O.size(on)
        except Exception:
            continue
        reach = None
        for i, o in enumerate(m.get("object_events") or []):
            t = O.tile(on, o["x"], o["y"])
            cls = our_class(o)
            gfx = str(o.get("graphics_id", ""))
            if t is None:
                bad_all[on].append((oname(o), "(%d,%d)" % (o["x"], o["y"]), "outside map")); continue
            probs = []
            if t[0] != 0 and cls in ("item", "boulder", "rock", "person") and "BERRY" not in gfx:
                probs.append("on collision tile (behavior 0x%02X)%s" % (t[2], "; may be an NPC behind a counter" if cls == "person" else ""))
            eo = int(o.get("elevation", 0) or 0)
            if t[0] == 0 and eo and t[1] not in (0, 15) and eo != t[1]:
                probs.append("object elevation %d != tile elevation %d (player cannot talk to it)" % (eo, t[1]))
            if t[0] == 0 and cls in ("item", "person"):
                if reach is None:
                    reach = O.reach(on)
                if not O.talkable(on, reach, o["x"], o["y"], cls):
                    probs.append("unreachable by walking from any warp/edge (hint: Surf/Cut/Strength/ledges not modeled)")
            if probs:
                bad_all[on].append((oname(o), "(%d,%d)" % (o["x"], o["y"]), "; ".join(probs)))
                stats["bad"] += 1
    # apply edits (json text patch keeps formatting)
    if apply:
        byfile = defaultdict(list)
        for on, oi, cur, tgt, o, new in fixes:
            byfile[on].append((oi, cur, tgt, new))
        for on, lst in byfile.items():
            p = ROOT / "data/maps" / on / "map.json"
            j = json.loads(p.read_text())
            for oi, cur, tgt, new in lst:
                tgtlist = j["object_events"] if oi >= 0 else j["bg_events"]
                idx = oi if oi >= 0 else -1 - oi
                tgtlist[idx]["x"], tgtlist[idx]["y"] = tgt
                if "elevation" in new:
                    tgtlist[idx]["elevation"] = new["elevation"]
            p.write_text(json.dumps(j, indent=2) + "\n")
    # report
    out = []
    out.append("# Johto object positions vs Crystal\n")
    out.append("Generated by `tools_hns/check_obj_positions.py%s` (Python 3.9). Compared maps: %d (paired with Crystal Legacy where its map exists, else vanilla pokecrystal; vanilla-only persons that Legacy dropped are compared as extras).\n" % (" --apply" if apply else "", stats["maps"]))
    out.append("Method: one Crystal step == one of our metatiles. Maps pair by name (+ manual aliases) and need identical dimensions or a constant offset that maps the Crystal warp coordinates onto ours. Objects pair by class (item ball / boulder / rock / berry tree / person, persons also by sprite sex) with a greedy nearest-first assignment; a pair more than 1 tile apart (Chebyshev) is reported displaced. BAD = object on a collision tile, elevation different from its tile, or unreachable by walking (approximate: Surf/Cut/Strength/ledges are not modeled, treat as hints).\n")
    out.append("Maps that are HGSS-scaled (most towns/routes/interiors, different dimensions with no warp offset) cannot be compared this way and are not covered.\n")
    out.append("## Moves made in the first pass (hand-written note; the tables below only show what is still pending)\n")
    out.append("* **MtMortar_B1F Karate King Kiyo**: (13,3) -> (16,4), facing down, elevation 3 (= Crystal's coordinate and facing). The Entei-chamber work had walled off the Crystal/HnS winding passage that leads from the NW chamber to Kiyo's dead-end alcove, so Kiyo had been parked at (13,3) beside the Entei hole at (11,1). Fix: restored the 21 HnS passage metatiles (x 11-16, y 3-6) in `data/layouts/MtMortar_B1F/map.bin`, keeping the Entei room (x 10-13, y 0-3) and its hole warp at (11,1). Verified in mGBA: ladder side -> walk -> talk -> battle -> Tyrogue flag.\n* **MtMortar_2F Super Nerd (TRAINER_JR_HUGH)**: (11,29) elev 0 -> (13,30) elev 4 (Crystal Hugh at (13,26), ours is Crystal +4 rows; walkable, free, reachable, same function).\n")
    out.append("## Summary\n")
    out.append("* paired maps: %d, our objects in them: %d\n* displaced pairs found: %d (%s)\n* fixed: %d, left with reason: %d\n* BAD-tile object rows: %d, Crystal objects with no counterpart: %d\n" % (
        stats["maps"], stats["objs"], stats["disp"], "after --apply" if apply else "dry run", stats["fixed"], stats["left"], stats["bad"], stats["missing"]))
    out.append("## Paired maps\n")
    out.append("| Crystal map | Our map | Pairing | Ref | Crystal objs | Our objs |\n|---|---|---|---|--:|--:|")
    for cn, on, how, src, a, b in sorted(paired, key=lambda t: t[1]):
        out.append("| %s | %s | %s | %s | %d | %d |" % (cn, on, how, src, a, b))
    out.append("")
    order = {"FIXED": 0, "WOULD-FIX": 0, "LEFT": 1, "BAD": 2, "MISSING": 3}
    out.append("## Per map\n")
    for on in sorted(rows):
        if not rows[on]:
            continue
        out.append("### %s\n" % on)
        out.append("| Status | Object | Ours | Crystal | Note |\n|---|---|---|---|---|")
        for st, nm, a, b, note in sorted(rows[on], key=lambda r: (order[r[0]], r[1])):
            out.append("| %s | %s | %s | %s | %s |" % (st, nm, a, b, note))
        out.append("")
    out.append("## Tile problems on every Johto map (not limited to Crystal-paired maps)\n")
    out.append("Object on a collision tile, elevation different from its tile, or unreachable by walking. Heuristic: unreachable is approximate (no Surf/Cut/Strength/ledge model), treat as a lead, not a verdict.\n")
    out.append("| Map | Object | Ours | Problem |\n|---|---|---|---|")
    for on in sorted(bad_all):
        for nm, a, why in bad_all[on]:
            out.append("| %s | %s | %s | %s |" % (on, nm, a, why))
    out.append("")
    text = "\n".join(out)
    if md:
        Path(md).write_text(text)
    print("maps %d  our objs %d  displaced %d  fixed %d  left %d  bad %d  missing %d" % tuple(stats[k] for k in ("maps", "objs", "disp", "fixed", "left", "bad", "missing")))
    if not md:
        print(text)


if __name__ == "__main__":
    main()
