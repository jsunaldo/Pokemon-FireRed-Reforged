#!/usr/bin/env python3
"""Build plan.json: final item balls / hidden items / rocks / boulders / berry trees per map. Python 3.9.
HnS gives the spots; Crystal Legacy (CL) decides the item where it has the same item or a nearby spot."""
import json, re, sys
from icommon import *
from terrain import *

SKIP_MAPS = {
 "LakeOfRage": "owned by rocket arc", "LakeOfRageLowTide": "owned by rocket arc",
 "RocketHideout_B1F": "owned by rocket arc", "RocketHideout_B2F": "owned by rocket arc", "RocketHideout_B3F": "owned by rocket arc",
 "SlowpokeWell_B1F": "owned by rocket arc", "SlowpokeWell_B2F": "owned by rocket arc",
 "NewBarkTown_Lab": "plot (Elm's Lab starter balls)", "DragonsDen_Cavern": "owned (Dragon's Den Silver spot)",
 "BurnedTower_1F": "owned by beast scripts job", "BurnedTower_B1F": "owned by beast scripts job",
 "TohjoFalls_GiovanniRoom": "plot (HnS Giovanni room, not in this story)", "NationalPark_BugContest": "closed (Bug-Catching Contest)",
 "WhirlIslands_LugiaChamber": "owned (Lugia chamber)", "MtSilver_SummitDay": "owned (Mt. Silver summit)", "TinTower_RoofDay": "owned (Tin Tower roof)",
}
CL_MATCH_DIST = 0.12
# HnS ball spots Terrain's plain flood calls "isolated" but check_reach's World (stairs, ledges, elevation) walks to - verified with reach/show.py.
# The four Crystal Tin Tower balls (3F Full Heal, 4F PP Up, 5F Rare Candy, 7F Max Revive) sit on these.
REACH_OK = {("TinTower_3F", 4, 16), ("TinTower_4F", 10, 9), ("TinTower_5F", 9, 11), ("TinTower_7F", 14, 4)}
KEY_ITEMS = {"ITEM_GS_BALL": "key item owned by the Legends job (Kurt / Ilex)", "ITEM_COIN_CASE": "key item the player already owns (Celadon); a second one would be unpickable",
             "ITEM_RAINBOW_WING": "key item owned by the Legends job", "ITEM_SILVER_WING": "key item owned by the Legends job"}

def convert_hns(name):
    return hns_item(name) if name else None

def pair_items(spots, cl_balls, multi=False):
    """spots: list of dict(x,y,item(FR or None), hns). cl_balls: list(item FR/None, qty, nx, ny, raw). Returns spots updated + leftover CL."""
    used_spot, used_cl = set(), set()
    # 1. identical item
    for i, s in enumerate(spots):
        if s["item"] is None: continue
        for j, c in enumerate(cl_balls):
            if j in used_cl or c["fr"] != s["item"]: continue
            s["src"] = "CL+HnS"; s["qty"] = c["qty"]; used_spot.add(i); used_cl.add(j); break
    # 2. nearest by normalized position
    cand = []
    rem_s = len(spots) - len(used_spot); rem_c = len(cl_balls) - len(used_cl)
    thr = 9.9 if rem_s == rem_c else CL_MATCH_DIST
    if multi: return [c for j, c in enumerate(cl_balls) if j not in used_cl]
    for i, s in enumerate(spots):
        if i in used_spot: continue
        for j, c in enumerate(cl_balls):
            if j in used_cl or c["nx"] is None: continue
            d = ((s["nx"] - c["nx"]) ** 2 + (s["ny"] - c["ny"]) ** 2) ** 0.5
            cand.append((d, i, j))
    for d, i, j in sorted(cand):
        if i in used_spot or j in used_cl or d > thr: continue
        c = cl_balls[j]; s = spots[i]
        used_cl.add(j); used_spot.add(i)
        if c["fr"] is None: continue          # CL item has no FR equivalent: keep HnS item, consume the CL entry
        s["note"] = "CL %s replaces HnS %s" % (c["raw"], s["hns"]); s["item"] = c["fr"]; s["qty"] = c["qty"]; s["src"] = "CL"
    left = [c for j, c in enumerate(cl_balls) if j not in used_cl]
    return left

def main():
    col = json.load(open(HERE / "collected.json"))
    plan = {}; log = []
    for m, e in col.items():
        if m in SKIP_MAPS:
            n = sum(len(e[k]) for k in ("balls", "rocks", "boulders", "trees", "cuts")) + len(e["cl_hidden"])
            plan[m] = {"skipped_map": SKIP_MAPS[m], "count": n, "balls": [], "hidden": [], "rocks": [], "boulders": [], "trees": [], "skips": []}
            continue
        T = Terrain(m); land, wat = T.reach()
        P = {"balls": [], "hidden": [], "rocks": [], "boulders": [], "trees": [], "cuts": [], "skips": []}
        taken = set()
        W, H = e["dims"]
        def far(p, d=3):
            return all(max(abs(p[0] - q[0]), abs(p[1] - q[1])) >= d for q in (taken | set(T.occ)))
        def place(x, y, kind, desc, radius=2, allow_water=False, need_far=False):
            """validate/move a spot; returns (x,y,note) or None"""
            def good(p):
                if p in taken or not T.ok_spot(*p): return False
                if need_far and not far(p): return False
                return p in land or (allow_water and p in wat) or (m, p[0], p[1]) in REACH_OK
            if good((x, y)): return (x, y, "")
            q = T.nearest(x, y, radius, good)
            if q: return (q[0], q[1], "moved from (%d,%d)" % (x, y))
            tt = T.t(x, y)
            place.why = "out of map bounds" if tt is None else ("collision %d" % tt[1] if tt[1] else ("occupied by %s" % T.occ[(x, y)] if (x, y) in T.occ else ("behavior 0x%02x" % T.beh.get((x, y), 0xff) if T.beh.get((x, y), 0xff) not in WALK else "unreachable from any warp/edge (isolated pocket)")))
            return None
        # ---- item balls
        spots = []
        for b in e["balls"]:
            fr = convert_hns(b["hns_item"])
            spots.append({"x": b["x"], "y": b["y"], "hns": b["hns_item"], "item": fr, "qty": b["qty"], "src": "HnS", "nx": b["x"] / W, "ny": b["y"] / H, "cmds": b["cmds"]})
        clb = []
        for c in e["cl_balls"]:
            cw, ch = c["dims"] if c.get("dims") else (None, None)
            clb.append({"fr": cl_item(c["item"]), "raw": c["item"], "qty": c["qty"], "nx": c["x"] / cw if cw else None, "ny": c["y"] / ch if ch else None, "cl": c["cl"], "x": c["x"], "y": c["y"]})
        multi = len({c['cl'] for c in clb}) > 1
        left = pair_items(spots, clb, multi)
        for s in spots:
            if s["hns"] is None:
                P["skips"].append({"kind": "ball", "x": s["x"], "y": s["y"], "why": "HnS script not a plain finditem (%s)" % " ".join(s["cmds"])[:60]}); continue
            if s["item"] is None:
                P["skips"].append({"kind": "ball", "x": s["x"], "y": s["y"], "why": "no FR item for HnS %s" % s["hns"]}); continue
            if s["item"] in KEY_ITEMS:
                P["skips"].append({"kind": "ball", "x": s["x"], "y": s["y"], "why": "%s: %s" % (s["item"], KEY_ITEMS[s["item"]])}); continue
            r = place(s["x"], s["y"], "ball", s["item"], allow_water=True)
            if r is None:
                P["skips"].append({"kind": "ball", "x": s["x"], "y": s["y"], "why": "%s at (%d,%d) for %s" % (place.why, s["x"], s["y"], s["item"])}); continue
            taken.add((r[0], r[1]))
            P["balls"].append({"x": r[0], "y": r[1], "item": s["item"], "qty": s["qty"], "src": s["src"], "note": (s.get("note", "") + " " + r[2]).strip(), "water": (r[0], r[1]) not in land})
        # CL balls with no HnS spot: scaled-position placement
        for c in left:
            if multi:
                P["skips"].append({"kind": "cl-ball", "x": c["x"], "y": c["y"], "why": "CL %s in %s: map merges several CL floors, no spot" % (c["raw"], c["cl"])}); continue
            if c["fr"] is None: P["skips"].append({"kind": "cl-ball", "x": c["x"], "y": c["y"], "why": "CL item %s has no FR equivalent" % c["raw"]}); continue
            if c["nx"] is None: continue
            tx, ty = int(round(c["nx"] * W)), int(round(c["ny"] * H))
            r = place(max(0, min(W - 1, tx)), max(0, min(H - 1, ty)), "ball", c["fr"], radius=8, need_far=True)
            if r is None:
                P["skips"].append({"kind": "cl-ball", "x": c["x"], "y": c["y"], "why": "no valid reachable tile near scaled spot for %s" % c["fr"]}); continue
            taken.add((r[0], r[1]))
            P["balls"].append({"x": r[0], "y": r[1], "item": c["fr"], "qty": c["qty"], "src": "CL-scaled", "note": "CL %s placed by scaled position (no HnS spot) %s" % (c["raw"], r[2]), "water": (r[0], r[1]) not in land})
        # ---- hidden items (CL only)
        for h in e["cl_hidden"]:
            fr = cl_item(h["item"])
            if fr is None:
                P["skips"].append({"kind": "hidden", "x": h["x"], "y": h["y"], "why": "CL item %s has no FR equivalent" % h["item"]}); continue
            cw, ch = h["dims"]
            tx, ty = int(round(h["x"] / cw * W)), int(round(h["y"] / ch * H))
            def good_h(p):
                return p not in taken and T.ok_spot(*p) and p in land and far(p, 2)
            q = T.nearest(max(0, min(W - 1, tx)), max(0, min(H - 1, ty)), 8, good_h)
            if q is None:
                P["skips"].append({"kind": "hidden", "x": h["x"], "y": h["y"], "why": "no valid tile within 8 of scaled spot for %s" % fr}); continue
            taken.add(q)
            P["hidden"].append({"x": q[0], "y": q[1], "item": fr, "qty": 1, "src": "CL-scaled", "note": "CL (%d,%d) in %s scaled to (%d,%d)" % (h["x"], h["y"], h["cl"], tx, ty)})
        # ---- rocks / boulders / berry trees / cut trees
        for kind, key in (("rock", "rocks"), ("boulder", "boulders")):
            for r0 in e[key]:
                r = place(r0["x"], r0["y"], kind, "", radius=0, allow_water=False) 
                if r is None:
                    P["skips"].append({"kind": kind, "x": r0["x"], "y": r0["y"], "why": "%s at (%d,%d)" % (place.why, r0["x"], r0["y"])}); continue
                taken.add((r[0], r[1])); P[key].append({"x": r[0], "y": r[1]})
        for t in e["trees"]:
            P["trees"].append({"x": t["x"], "y": t["y"], "berry": t["berry"], "tilecoll": t["tile"][1]})
        for c in e["cuts"]:
            P["skips"].append({"kind": "cut-tree", "x": c["x"], "y": c["y"], "why": "not requested (Machete tree, HnS EventScript_CutTree)"})
        plan[m] = P
    json.dump(plan, open(HERE / "plan.json", "w"), indent=1)
    tot = collections.Counter()
    for m, P in plan.items():
        for k in ("balls", "hidden", "rocks", "boulders", "trees"): tot[k] += len(P[k])
        for s in P["skips"]: tot["skip:" + s["kind"]] += 1
    print(dict(tot))
main()
