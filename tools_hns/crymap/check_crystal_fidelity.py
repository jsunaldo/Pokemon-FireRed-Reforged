#!/usr/bin/env python3
"""Crystal fidelity gate: per-cell terrain-class diff of Crystal's map vs ours, for ANY Johto map.
Usage: check_crystal_fidelity.py OurMap [--crystal CryMap] [--png out.png] [--offset DX DY]
       check_crystal_fidelity.py --all [--json out.json] [--png-dir DIR --top N]     survey every Johto map with a Crystal counterpart;
                                                                                      records offsets in johto_map_table.json
  * the Johto map -> Crystal map(s) table is johto_map_table.json (built by build_johto_table.py); several candidates = best alignment wins;
  * both maps are reduced to 16px cells of {door,grass,ledge,path,rock,tall,tree,water} (crylib.cry_fine / our_fine);
  * our map may be larger (HGSS border padding, or a bigger rebuild): the window of OUR map that best matches Crystal's walkability
    (walk / block / water / ledge) is found automatically (align()) unless --offset is given; only the overlapping Crystal area is compared;
  * fidelity_exceptions.json  {MapName: [{"cells": [[x,y],..]  or  "rect": [x0,y0,x1,y1], "reason": "..."}]}  in CRYSTAL cell coordinates.
    Only genuine engine/art constraints are valid reasons.
Two tiers (user ruling 2026-12-11: HnS trees are bigger art, so tree<->rock swaps inside a blocked region are cosmetic):
  HARD     walkability kind must match: walk{grass,path,tall,door,ice} / ledge / water / blocked{tree,rock}; and inside walk the
           ground kind must match (tall vs grass vs path = tall grass, gravel apron; not compared in interiors).  Un-excepted HARD mismatches exit 1.
  COSMETIC tree vs rock on a blocked cell in both maps: counted and drawn (blue) but never fails.
Exit 1 on any un-excepted HARD mismatch or any check_art_vs_collision finding.
Hard-mismatch categories: walk<->wall, water, ledge, tall (tall grass vs other walkable), path (path/grass/door ground kind)."""
import json, re, sys
from collections import Counter
from pathlib import Path
import numpy as np
import crylib as C

HERE = Path(__file__).resolve().parent
TABLE = HERE / "johto_map_table.json"
WALK = {"grass", "path", "tall", "door", "ice"}
BLOCK = {"tree", "rock"}
KCODE = {"walk": 0, "block": 1, "water": 2, "ledge": 3}


def kind(c):
    return "walk" if c in WALK else "block" if c in BLOCK else c


def is_cosmetic(a, b): return a in BLOCK and b in BLOCK


def category(c, o):
    kc, ko = kind(c), kind(o)
    if "water" in (kc, ko): return "water"
    if "ledge" in (kc, ko): return "ledge"
    if kc != ko: return "walk<->wall"
    if "tall" in (c, o): return "tall grass"
    return "path/ground"


def karr(f): return np.array([[KCODE.get(kind(c), 4) for c in r] for r in f], np.int8)


def align(cf, of):
    """Our-map window (dx, dy) best matching Crystal.  Ours bigger = padding; ours smaller = Crystal overhangs (uncovered cells cost).
    Returns (dx, dy, cost, rival_cost): rival = best cost at an offset >= 3 cells away (small gap to cost = ambiguous alignment)."""
    ck, ok = karr(cf), karr(of)
    ch, cw = ck.shape; oh, ow = ok.shape
    res = []
    for dy in range(min(0, oh - ch), max(0, oh - ch) + 1):
        for dx in range(min(0, ow - cw), max(0, ow - cw) + 1):
            x0, y0, x1, y1 = max(0, -dx), max(0, -dy), min(cw, ow - dx), min(ch, oh - dy)     # Crystal-space overlap rect
            if x1 <= x0 or y1 <= y0: continue
            sub = ok[y0 + dy:y1 + dy, x0 + dx:x1 + dx]
            res.append(((ck[y0:y1, x0:x1] != sub).sum() + cw * ch - (x1 - x0) * (y1 - y0), dx, dy))
    res.sort()
    c, dx, dy = res[0]
    rival = next((r[0] for r in res if abs(r[1] - dx) >= 3 or abs(r[2] - dy) >= 3), None)
    return dx, dy, int(c), None if rival is None else int(rival)


def diff(cf, of, dx, dy, ground=True):
    """mismatching Crystal cells (x, y, crystal class, ours class) over the overlap only; returns (mismatches, cells_compared)"""
    mism, n = [], 0
    oh, ow = len(of), len(of[0])
    for y in range(len(cf)):
        for x in range(len(cf[0])):
            oy, ox = y + dy, x + dx
            if not (0 <= oy < oh and 0 <= ox < ow): continue
            n += 1
            c, o = cf[y][x], of[oy][ox]
            if c == o: continue
            if not ground and kind(c) == kind(o) and kind(c) == "walk": continue
            mism.append((x, y, c, o))
    return mism, n


def load_exc(name):
    p = HERE / "fidelity_exceptions.json"
    exc = json.loads(p.read_text()).get(name, []) if p.exists() else []
    cells = {}
    for e in exc:
        assert e.get("reason"), "exception without reason: %r" % e
        if "cells" in e:
            for x, y in e["cells"]: cells[(x, y)] = e["reason"]
        if "rect" in e:
            x0, y0, x1, y1 = e["rect"]
            for y in range(y0, y1 + 1):
                for x in range(x0, x1 + 1): cells[(x, y)] = e["reason"]
    return cells


def table():
    return json.loads(TABLE.read_text()) if TABLE.exists() else {}


# ------------------------------------------------------------------ one map pair
def analyze(ours, cry, offset=None, ground=None, cache=None):
    cf, ci = C.cry_fine(cry)
    of, oi = C.our_fine(ours)
    if ground is None: ground = table().get(ours, {}).get("kind") != "interior"
    if offset: dx, dy = offset; cost = rival = None
    else: dx, dy, cost, rival = align(cf, of)
    allm, n = diff(cf, of, dx, dy, ground)
    cosm = [m for m in allm if is_cosmetic(m[2], m[3])]
    hard = [m for m in allm if not is_cosmetic(m[2], m[3])]
    cw, ch, ow, oh = len(cf[0]), len(cf), len(of[0]), len(of)
    return dict(ours=ours, crystal=cry, cf=cf, of=of, ci=ci, oi=oi, dx=dx, dy=dy, compared=n, cdim=(cw, ch), odim=(ow, oh),
                uncovered=cw * ch - n, hard=hard, cosmetic=cosm, cost=cost, rival=rival,
                cats=Counter(category(m[2], m[3]) for m in hard), pct=100.0 * len(hard) / max(1, n))


def overlay(r, path, bad=None, excepted=(), cosm=None):
    """Crystal | ours (the aligned window) | mismatch (ours window with red boxes on hard mismatches, blue = cosmetic)"""
    from PIL import Image, ImageDraw
    ci, oi = r["ci"], r["oi"]
    ci = Image.fromarray(ci) if not hasattr(ci, "crop") else ci
    oi = Image.fromarray(oi) if not hasattr(oi, "crop") else oi
    cw, ch = r["cdim"]; dx, dy = r["dx"], r["dy"]
    bad = [(m[0], m[1]) for m in r["hard"]] if bad is None else bad
    cosm = [(m[0], m[1]) for m in r["cosmetic"]] if cosm is None else cosm
    sx, sy = dx * 16, dy * 16
    crop = oi.convert("RGB").crop((sx, sy, sx + cw * 16, sy + ch * 16))      # PIL pads outside the image with black
    win = crop
    cimg = ci.convert("RGB").crop((0, 0, cw * 16, ch * 16))
    third = win.copy()
    d = ImageDraw.Draw(third)
    for cells, col in ((cosm, (60, 120, 255)), (excepted, (255, 200, 0)), (bad, (255, 0, 0))):
        for x, y in cells: d.rectangle([x * 16, y * 16, x * 16 + 15, y * 16 + 15], outline=col, width=2)
    gap = 12
    out = Image.new("RGB", (cw * 16 * 3 + gap * 2, ch * 16 + 18), (20, 20, 20))
    for i, im in enumerate((cimg, win, third)): out.paste(im, (i * (cw * 16 + gap), 18))
    d = ImageDraw.Draw(out)
    for i, t in enumerate(("Crystal %s" % r["crystal"], "ours %s (window +%d,+%d)" % (r["ours"], dx, dy), "mismatch: %d hard (red), %d cosmetic (blue)" % (len(r["hard"]), len(r["cosmetic"])))):
        d.text((i * (cw * 16 + gap) + 3, 3), t, fill=(255, 255, 255))
    maxw = 2600
    if out.width > maxw: out = out.resize((maxw, int(out.height * maxw / out.width)), Image.LANCZOS)
    out.save(path)


# ------------------------------------------------------------------ gameplay flags (aligned maps only)
def clusters(cells):
    cells = set(cells); out = []
    while cells:
        st = [cells.pop()]; comp = list(st)
        while st:
            x, y = st.pop()
            for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                p = (x + d[0], y + d[1])
                if p in cells: cells.remove(p); st.append(p); comp.append(p)
        out.append(comp)
    return sorted(out, key=len, reverse=True)


def cry_events(cry):
    """Crystal item balls / hidden items / trainers / other NPCs: [(kind, x, y, detail)]"""
    p = C.CRY / ("maps/%s.asm" % cry)
    if not p.exists(): return []
    out = []
    for ln in p.read_text().splitlines():
        s = ln.strip()
        if s.startswith("object_event"):
            f = [t.strip() for t in s[len("object_event"):].split(",")]
            if len(f) < 11: continue
            ot = f[9]
            k = "item ball" if ot == "OBJECTTYPE_ITEMBALL" else "trainer" if ot == "OBJECTTYPE_TRAINER" else "npc"
            out.append((k, int(f[0]), int(f[1]), "%s %s" % (f[2], f[11] if k == "item ball" and len(f) > 11 else "")))
        elif s.startswith("bg_event") and "BGEVENT_ITEM" in s:
            f = [t.strip() for t in s[len("bg_event"):].split(",")]
            out.append(("hidden item", int(f[0]), int(f[1]), f[3] if len(f) > 3 else ""))
    return out


def our_counts(ours):
    j = json.loads((C.FR / "data/maps" / ours / "map.json").read_text())
    ob = j.get("object_events", [])
    return dict(balls=sum(1 for o in ob if o["graphics_id"] == "OBJ_EVENT_GFX_ITEM_BALL"), hidden=sum(1 for b in j.get("bg_events", []) if b["type"] == "hidden_item"),
                trainers=sum(1 for o in ob if o.get("trainer_type", "TRAINER_TYPE_NONE") != "TRAINER_TYPE_NONE"))


def counts(r):
    """item / trainer / ledge inventory: Crystal vs ours (works on rescaled maps too, no alignment needed)"""
    ev = cry_events(r["crystal"]); k = Counter(e[0] for e in ev)
    cc = dict(balls=k["item ball"], hidden=k["hidden item"], trainers=k["trainer"])
    oc = our_counts(r["ours"])
    cc["ledge_cells"] = sum(1 for row in r["cf"] for c in row if c == "ledge"); oc["ledge_cells"] = sum(1 for row in r["of"] for c in row if c == "ledge")
    return cc, oc


def gameplay(r, interior=False, min_cluster=6):
    """aligned-map gameplay differences (call only when the alignment is trusted)"""
    cf, of, dx, dy = r["cf"], r["of"], r["dx"], r["dy"]
    oh, ow = len(of), len(of[0])
    lost, extra, water, ledge_lost, ledge_extra = [], [], [], [], []
    for x, y, c, o in r["hard"]:
        kc, ko = kind(c), kind(o)
        if kc in ("walk", "water", "ledge") and ko == "block": lost.append((x, y))
        elif kc == "block" and ko in ("walk", "water", "ledge"): extra.append((x, y))
        if "water" in (kc, ko) and kc != ko: water.append((x, y))
        if kc == "ledge" and ko != "ledge": ledge_lost.append((x, y))
        if ko == "ledge" and kc != "ledge": ledge_extra.append((x, y))
    out = []
    bb = lambda cl: "x%d-%d y%d-%d" % (min(p[0] for p in cl), max(p[0] for p in cl), min(p[1] for p in cl), max(p[1] for p in cl))
    if not interior:           # interiors are re-designed footprints in HGSS; only item/trainer spots are compared there
        for cl in clusters(lost):
            if len(cl) >= min_cluster: out.append("Crystal-walkable area blocked in ours: %d cells (%s, Crystal coords)" % (len(cl), bb(cl)))
        for cl in clusters(extra):
            if len(cl) >= min_cluster: out.append("extra walkable area in ours not in Crystal: %d cells (%s)" % (len(cl), bb(cl)))
        for cl in clusters(water):
            if len(cl) >= min_cluster: out.append("water/land swapped: %d cells (%s)" % (len(cl), bb(cl)))
        if len(ledge_lost) >= 2: out.append("missing ledge cells (Crystal hop that ours lacks): %d (%s)" % (len(ledge_lost), bb(ledge_lost)))
        if len(ledge_extra) >= 2: out.append("extra ledge cells in ours: %d (%s)" % (len(ledge_extra), bb(ledge_extra)))
    for k, x, y, det in cry_events(r["crystal"]):
        ox, oy = x + dx, y + dy
        if k == "npc": continue                                   # generic NPC standing spots move with every HGSS redesign
        if not (0 <= ox < ow and 0 <= oy < oh): out.append("Crystal %s %s at (%d,%d) falls outside our map window" % (k, det.strip(), x, y)); continue
        if k != "hidden item" and kind(of[oy][ox]) == "block":    # hidden items work on blocked cells (player faces them)
            out.append("Crystal %s %s at (%d,%d) lands on a blocked/unreachable cell in ours (%s)" % (k, det.strip(), x, y, of[oy][ox]))
    return out


# ------------------------------------------------------------------ CLI
def art_findings(ours):
    import check_art_vs_collision as A
    try: return A.check(ours)
    except Exception as e: return [(0, 0, "ART-CHECK-ERROR", repr(e))]


def survey(only=None):
    t = table(); rows = []
    for ours, e in sorted(t.items()):
        if not e["crystal"] or (only and ours not in only): continue
        best = None; cands = []
        for cry in e["crystal"]:
            try: r = analyze(ours, cry)
            except Exception as ex:
                cands.append((cry, "ERR " + repr(ex))); continue
            cands.append((cry, r["pct"]))
            if best is None or r["pct"] < best["pct"]: best = r
        if best is None:
            rows.append(dict(ours=ours, kind=e["kind"], conf=e["conf"], error=str(cands))); print("FAIL", ours, cands); continue
        r = best
        art = art_findings(ours)
        area = (r["odim"][0] * r["odim"][1]) / float(r["cdim"][0] * r["cdim"][1])
        n = len(r["hard"])
        # alignment trust: low mismatch + not heavily rescaled; else the single window is only a best effort
        trusted = r["pct"] <= 30 and 0.6 <= area <= 3.0
        gp = gameplay(r, e["kind"] == "interior") if trusted else []
        cc, oc = counts(r)
        ambiguous = r["rival"] is not None and r["cost"] is not None and r["rival"] - r["cost"] <= max(3, 0.1 * r["cost"])
        band = "large" if (n > 100 or r["pct"] > 30 or area > 3.0 or area < 0.6) else "medium" if n >= 20 else "small"
        rows.append(dict(ours=ours, crystal=r["crystal"], candidates=len(e["crystal"]), kind=e["kind"], conf=e["conf"], offset=[r["dx"], r["dy"]],
                         cdim=r["cdim"], odim=r["odim"], area_ratio=round(area, 2), compared=r["compared"], uncovered=r["uncovered"], hard=n,
                         cosmetic=len(r["cosmetic"]), pct=round(r["pct"], 1), cats=dict(r["cats"]), art=len(art), art_kinds=dict(Counter(k for _, _, k, _ in art)),
                         trusted=trusted, ambiguous=ambiguous, crystal_counts=cc, our_counts=oc, band=band, gameplay=gp, cost=r["cost"], rival=r["rival"]))
        print("%-38s %-28s off(%3d,%3d) cmp %5d hard %5d (%5.1f%%) art %3d %s" % (ours, r["crystal"], r["dx"], r["dy"], r["compared"], n, r["pct"], len(art), band), flush=True)
        r["_row"] = rows[-1]; e["_r"] = r
    for ours, e in t.items():
        e.pop("_r", None)
    return rows, t


def main():
    a = sys.argv[1:]
    if "--all" in a:
        rows, t = survey()
        full = table()
        for r in rows:
            if "offset" in r:
                full[r["ours"]].update(offset=r["offset"], aligned_crystal=r["crystal"], mismatch_pct=r["pct"], area_ratio=r["area_ratio"], trusted_alignment=r["trusted"])
        TABLE.write_text(json.dumps(full, indent=1, sort_keys=True))
        if "--json" in a: Path(a[a.index("--json") + 1]).write_text(json.dumps(rows, indent=1))
        if "--png-dir" in a:
            d = Path(a[a.index("--png-dir") + 1]); d.mkdir(parents=True, exist_ok=True)
            top = int(a[a.index("--top") + 1]) if "--top" in a else 10
            for r in sorted((x for x in rows if "hard" in x), key=lambda x: -x["hard"])[:top]:
                rr = analyze(r["ours"], r["crystal"], offset=tuple(r["offset"]))
                overlay(rr, str(d / ("%s.png" % r["ours"])))
        return 0
    name = a[0]
    t = table()
    cands = [a[a.index("--crystal") + 1]] if "--crystal" in a else t.get(name, {}).get("crystal") or [name]
    png = a[a.index("--png") + 1] if "--png" in a else None
    off = None
    if "--offset" in a:
        i = a.index("--offset"); off = (int(a[i + 1]), int(a[i + 2]))
    rs = [analyze(name, c, off) for c in cands]
    r = min(rs, key=lambda x: x["pct"])
    cf, of, dx, dy = r["cf"], r["of"], r["dx"], r["dy"]
    exc = load_exc(name)
    bad = [m for m in r["hard"] if (m[0], m[1]) not in exc]
    okx = [m for m in r["hard"] if (m[0], m[1]) in exc]
    walk = [m for m in bad if kind(m[2]) != kind(m[3])]
    print("%s vs Crystal %s: crystal %dx%d, ours %dx%d, offset (%d,%d), %d cells compared (%d Crystal cells uncovered)" % (name, r["crystal"], r["cdim"][0], r["cdim"][1], r["odim"][0], r["odim"][1], dx, dy, r["compared"], r["uncovered"]))
    if r["rival"] is not None and r["cost"] is not None: print("alignment cost %d, best alternative >=3 cells away %d" % (r["cost"], r["rival"]))
    print("cosmetic (tree<->rock inside blocked): %d" % len(r["cosmetic"]))
    print("HARD mismatches: %d total (%.1f%%), %d excepted, %d UNEXCEPTED (of which %d walkability-kind, %d ground-kind)" % (len(r["hard"]), r["pct"], len(okx), len(bad), len(walk), len(bad) - len(walk)))
    print("categories: %s" % dict(Counter(category(m[2], m[3]) for m in bad)))
    pairs = Counter((m[2], m[3]) for m in bad)
    for (c, o), n in pairs.most_common(): print("  crystal %-6s -> ours %-6s x%d" % (c, o, n))
    if len(bad) <= 200:
        for c, o in pairs: print("  %s->%s at %s" % (c, o, " ".join("(%d,%d)" % (m[0], m[1]) for m in bad if (m[2], m[3]) == (c, o))))
    unused = [k for k in exc if k not in {(m[0], m[1]) for m in r["hard"]}]
    if unused: print("note: %d excepted cells no longer mismatch (stale exceptions): %s" % (len(unused), unused[:20]))
    art = art_findings(name)
    print("art checks (art vs collision, seams, tree completeness): %d finding(s)" % len(art))
    for x, y, k, d in art[:40]: print("  (%d,%d) %s: %s" % (x, y, k, d))
    if png: overlay(r, png, [(m[0], m[1]) for m in bad], [(m[0], m[1]) for m in okx])
    sys.exit(1 if (bad or art) else 0)


if __name__ == "__main__":
    main()
