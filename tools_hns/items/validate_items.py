#!/usr/bin/env python3
"""Checker for the v3-johto-items port. Run after apply_npcs.py + apply_items.py.  Python 3.9.
Checks every object / bg event this port added: tile walkable, elevation, no overlap, reachable, label + flag + item validity, flag range 384..767,
per-map template cap (64), visible-object window cap, hidden-item word packing, NPC specs (via tools_hns/npc/validate.py check_spec)."""
import json, re, sys, glob, collections
from icommon import *
from terrain import *
sys.path.insert(0, str(WT / "tools_hns/npc"))
import validate as nv

OUR_GFX = {"OBJ_EVENT_GFX_ITEM_BALL", "OBJ_EVENT_GFX_FOSSIL", "OBJ_EVENT_GFX_OLD_AMBER", "OBJ_EVENT_GFX_ROCK_SMASH_ROCK", "OBJ_EVENT_GFX_PUSHABLE_BOULDER"}
TEMPLATE_CAP = 64
WIN_W, WIN_H = 20, 17          # TrySpawnObjectEvents window in tiles
WIN_CAP = 14                   # 16 object slots minus player and follower

flags_h = (WT / "include/constants/flags.h").read_text()
FLAGS = {n: int(v) for n, v in re.findall(r"#define (FLAG_J(?:ITEM|HID|GIFT)_\w+)\s+FLAG_EXT_GENERAL\((\d+)\)", flags_h)}
ITEMS_H = (WT / "include/constants/items.h").read_text()
ITEMVAL = {n: int(v) for n, v in re.findall(r"#define (ITEM_\w+)\s+(\d+)\s*$", ITEMS_H, re.M)}
# Gen 4+ items present by name in this tree would be a bug; the tree's item table ends at ITEM_SAPPHIRE + region tickets
LABELS = nv.all_defined_labels()

errs, warns = [], []
def err(m, s): errs.append("%s: %s" % (m, s))

def decode(word):
    return word & 1023, (word >> 10) & 4095, (word >> 22) & 127, (word >> 29) & 1

def check_map(m, counts):
    mj = load_map(m); T = Terrain(m)
    land, wat = T.reach()
    objs = mj.get("object_events", [])
    if len(objs) > TEMPLATE_CAP: err(m, "%d object templates > %d" % (len(objs), TEMPLATE_CAP))
    occ = collections.Counter()
    for o in objs: occ[(o["x"], o["y"])] += 1
    for k in ("warp_events", "bg_events", "coord_events"):
        for e in mj.get(k, []):
            if not (k == "bg_events" and e["type"] == "sign" and "_EventScript_BerryTree" in e.get("script", "")): occ[(e["x"], e["y"])] += 1
    # sliding window of visible objects
    pts = [(o["x"], o["y"]) for o in objs]
    if pts:
        worst = 0
        for x0 in range(-2, T.w + 1):
            for y0 in range(0, T.h + 1):
                if not any(x0 <= px < x0 + WIN_W and y0 <= py < y0 + WIN_H for px, py in pts): continue
                n = sum(1 for px, py in pts if x0 <= px < x0 + WIN_W and y0 <= py < y0 + WIN_H)
                worst = max(worst, n)
        if worst > 16: err(m, "%d objects inside one spawn window (cap 16, aim <= %d)" % (worst, WIN_CAP))
        elif worst > WIN_CAP: warns.append("%s: %d objects in one spawn window (player + follower take slots)" % (m, worst))
    seen_flags, seen_temp = {}, {}
    def tilecheck(kind, x, y, elev, need_walk=True, need_reach=True):
        t = T.t(x, y); k = "%s %s(%d,%d)" % (m, kind, x, y)
        if t is None: err(m, "%s out of bounds" % k); return
        if need_walk:
            if t[1] != 0: err(m, "%s tile blocked (collision %d)" % (kind, t[1]))
            if T.beh.get((x, y), 0xFF) not in WALK: err(m, "%s %s behavior 0x%02x not floor" % (kind, (x, y), T.beh.get((x, y), 0xFF)))
        if t[2] not in (0, 15) and elev not in (0, t[2]): err(m, "%s elevation %s != tile %s" % (kind, elev, t[2]))
        if need_reach and (x, y) not in wat: err(m, "%s %s unreachable from any warp or edge" % (kind, (x, y)))
        if occ[(x, y)] > 1: err(m, "%s %s shares a tile with another object/warp/bg/coord event" % (kind, (x, y)))
    for o in objs:
        g = o["graphics_id"]
        if g not in OUR_GFX or not (o["script"].startswith("JohtoItem_") or o["script"] in ("EventScript_RockSmash", "EventScript_StrengthBoulder")): continue
        if o["script"].startswith("JohtoItem_"):
            counts["ball"] += 1
            tilecheck("ball " + o["script"], o["x"], o["y"], o["elevation"])
            fl = o["flag"]
            if fl not in FLAGS: err(m, "ball flag %s not defined in flags.h block" % fl)
            elif not 384 <= FLAGS[fl] <= 767: err(m, "ball flag %s = %d outside 384..767" % (fl, FLAGS[fl]))
            if fl in seen_flags: err(m, "duplicate flag " + fl)
            seen_flags[fl] = 1
            if o["script"] not in LABELS: err(m, "script label %s undefined" % o["script"])
            mm = re.match(r"JohtoItem_Find_(\w+?)(?:_x(\d+))?$", o["script"])
        elif o["script"] == "EventScript_RockSmash":
            counts["rock"] += 1
            tilecheck("rock", o["x"], o["y"], o["elevation"])
            if g != "OBJ_EVENT_GFX_ROCK_SMASH_ROCK": err(m, "rock gfx %s" % g)
            if not re.match(r"FLAG_TEMP_(1[0-9A-F])$", o["flag"]): err(m, "rock flag %s not a FLAG_TEMP_10..1F" % o["flag"])
            if o["flag"] in seen_temp: err(m, "rocks share temp flag " + o["flag"])
            seen_temp[o["flag"]] = 1
        else:
            counts["boulder"] += 1
            tilecheck("boulder", o["x"], o["y"], o["elevation"])
            if g != "OBJ_EVENT_GFX_PUSHABLE_BOULDER": err(m, "boulder gfx %s" % g)
    for b in mj.get("bg_events", []):
        if b["type"] == "hidden_item" and b["flag"].startswith("FLAG_JHID_"):
            counts["hidden"] += 1
            tilecheck("hidden " + b["item"], b["x"], b["y"], b["elevation"])
            fl = b["flag"]
            if fl not in FLAGS: err(m, "hidden flag %s undefined" % fl)
            elif not 384 <= FLAGS[fl] <= 767: err(m, "hidden flag %s outside 384..767" % fl)
            if fl in seen_flags: err(m, "duplicate flag " + fl)
            seen_flags[fl] = 1
            if b["item"] not in ITEMVAL or ITEMVAL[b["item"]] >= 377: err(m, "hidden item %s invalid" % b["item"])
            word = ITEMVAL[b["item"]] | (((FLAGS.get(fl, 0) + 0x900) - 1000) << 10) | (b["quantity"] << 22)
            it, off, q, uf = decode(word)
            if (it, off + 1000, q, uf) != (ITEMVAL[b["item"]], FLAGS.get(fl, 0) + 0x900, b["quantity"], 0): err(m, "hidden item word does not round-trip")
        if b["type"] == "sign" and "_EventScript_BerryTree" in b.get("script", ""):
            counts["tree"] += 1
            t = T.t(b["x"], b["y"]); k = "tree (%d,%d)" % (b["x"], b["y"])
            if t is None: err(m, k + " out of bounds"); continue
            if t[2] not in (0, 15) and b["elevation"] not in (0, t[2]): err(m, k + " elevation mismatch")
            if occ[(b["x"], b["y"])] >= 1: err(m, k + " shares a tile with an object/warp/bg/coord event")
            if b["script"] not in LABELS: err(m, "tree script %s undefined" % b["script"])
            # the tree tile must be approachable: some 4-neighbour walkable and reachable
            nb = [(b["x"] + dx, b["y"] + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))]
            if not any(p in wat for p in nb): err(m, k + " has no reachable neighbour tile to stand on")

def main():
    plan = json.load(open(HERE / "plan.json"))
    maps = sorted({m for m, P in plan.items() if "skipped_map" not in P and (P["balls"] or P["hidden"] or P["rocks"] or P["boulders"] or P["trees"])})
    counts = collections.Counter()
    for m in maps: check_map(m, counts)
    # plan <-> tree consistency
    exp = collections.Counter()
    for m, P in plan.items():
        if "skipped_map" in P: continue
        exp["ball"] += len(P["balls"]); exp["hidden"] += len(P["hidden"]); exp["rock"] += len(P["rocks"]); exp["boulder"] += len(P["boulders"]); exp["tree"] += len(P["trees"])
    for k in exp:
        if exp[k] != counts[k]: err("plan", "%s: plan has %d, tree has %d" % (k, exp[k], counts[k]))
    # flag table
    vals = list(FLAGS.values())
    if len(vals) != len(set(vals)): err("flags", "duplicate flag numbers in flags.h block")
    for n, v in FLAGS.items():
        if not 384 <= v <= 767: err("flags", "%s = %d outside 384..767" % (n, v))
    # npc specs
    nv.OBJ_CAP = TEMPLATE_CAP
    nerr, nwarn = [], []
    nobj = 0
    for f in sorted(glob.glob(str(HERE / "specs/*.json"))):
        sp = nv.check_spec(f, LABELS, nerr, nwarn); nobj += len(sp["objects"])
        T = Terrain(sp["map"]); land, wat = T.reach()
        mine = {o["script"] for o in sp["objects"]}
        for o in sp["objects"]:
            if (o["x"], o["y"]) not in wat: nerr.append("%s %s: NPC tile unreachable from warps/edges" % (sp["map"], o["script"]))
    errs.extend(nerr)
    for w in warns: print("WARN", w)
    for e in errs: print("ERR ", e)
    print("%d maps checked: %s | NPC specs %d objects | %d warnings, %d errors" % (len(maps), dict(counts), nobj, len(warns), len(errs)))
    sys.exit(1 if errs else 0)
main()
