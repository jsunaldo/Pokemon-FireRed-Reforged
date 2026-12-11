#!/usr/bin/env python3
"""Crystal fidelity gate: per-cell terrain-class diff of Crystal's map vs ours.
Usage: check_crystal_fidelity.py MapName [--png out.png] [--offset DX DY]
  * both maps are reduced to 16px cells of {door,grass,ledge,path,rock,tall,tree,water} (crylib.cry_fine / our_fine);
  * our map may be larger (building border margin): the offset minimising mismatch is auto-detected unless --offset is given;
  * fidelity_exceptions.json  {MapName: [{"cells": [[x,y],..]  or  "rect": [x0,y0,x1,y1], "reason": "..."}]}  in CRYSTAL cell coordinates.
    Only genuine engine/art constraints are valid reasons.
Two tiers (user ruling 2026-12-11: HnS trees are bigger art, so tree<->rock swaps inside a blocked region are cosmetic):
  HARD     walkability kind must match: walk{grass,path,tall,door,ice} / ledge / water / blocked{tree,rock}; and inside walk the
           ground kind must match (tall vs grass vs path = tall grass, gravel apron).  Un-excepted HARD mismatches exit 1.
  COSMETIC tree vs rock on a blocked cell in both maps: counted and drawn (blue) but never fails.
Exit 1 on any un-excepted HARD mismatch or any check_art_vs_collision finding (v5: flaw-1 class errors, a cliff face running past its edge, pass the cell classes but fail the seam check)."""
import json, sys
from collections import Counter
from pathlib import Path
import crylib as C

HERE = Path(__file__).resolve().parent


WALK = {"grass", "path", "tall", "door", "ice"}
BLOCK = {"tree", "rock"}


def kind(c):
    return "walk" if c in WALK else "block" if c in BLOCK else c


def is_cosmetic(a, b): return a in BLOCK and b in BLOCK


def diff(cf, of, dx, dy):
    mism = []
    for y in range(len(cf)):
        for x in range(len(cf[0])):
            oy, ox = y + dy, x + dx
            o = of[oy][ox] if 0 <= oy < len(of) and 0 <= ox < len(of[0]) else "OUT"
            if cf[y][x] != o: mism.append((x, y, cf[y][x], o))
    return mism


def best_offset(cf, of):
    best = None
    for dy in range(len(of) - len(cf) + 1):
        for dx in range(len(of[0]) - len(cf[0]) + 1):
            n = len(diff(cf, of, dx, dy))
            if best is None or n < best[0]: best = (n, dx, dy)
    return best[1], best[2]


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


def overlay(cimg, oimg, dx, dy, nrows, ncols, bad, excepted, path, cosm=()):
    from PIL import Image, ImageDraw
    cw, ch = ncols * 16, nrows * 16
    oc = oimg.crop((dx * 16, dy * 16, dx * 16 + cw, dy * 16 + ch))
    out = Image.new("RGB", (cw, ch * 2 + 20), (20, 20, 20))
    out.paste(cimg.convert("RGB").crop((0, 0, cw, ch)), (0, 0)); out.paste(oc, (0, ch + 20))
    out = out.resize((out.width * 2, out.height * 2), Image.NEAREST)
    d = ImageDraw.Draw(out)
    for cells, col in ((cosm, (60, 120, 255)), (excepted, (255, 200, 0)), (bad, (255, 0, 0))):
        for x, y in cells:
            for oy in (0, (ch + 20) * 2):
                d.rectangle([x * 32, y * 32 + oy, x * 32 + 31, y * 32 + 31 + oy], outline=col, width=2)
    out.save(path)


def main():
    a = sys.argv[1:]
    name = a[0]
    png = a[a.index("--png") + 1] if "--png" in a else None
    cf, ci = C.cry_fine(name)
    of, oi = C.our_fine(name)
    from PIL import Image
    ci = Image.fromarray(ci) if not hasattr(ci, "crop") else ci
    oi = Image.fromarray(oi) if not hasattr(oi, "crop") else oi
    if "--offset" in a:
        i = a.index("--offset"); dx, dy = int(a[i + 1]), int(a[i + 2])
    else:
        dx, dy = best_offset(cf, of)
    allm = diff(cf, of, dx, dy)
    cosm = [m for m in allm if is_cosmetic(m[2], m[3])]
    mism = [m for m in allm if not is_cosmetic(m[2], m[3])]
    exc = load_exc(name)
    bad = [m for m in mism if (m[0], m[1]) not in exc]
    okx = [m for m in mism if (m[0], m[1]) in exc]
    walk = [m for m in bad if kind(m[2]) != kind(m[3])]
    print("%s: crystal %dx%d, ours %dx%d, offset (%d,%d)" % (name, len(cf[0]), len(cf), len(of[0]), len(of), dx, dy))
    print("cosmetic (tree<->rock inside blocked): %d" % len(cosm))
    print("HARD mismatches: %d total, %d excepted, %d UNEXCEPTED (of which %d walkability-kind, %d ground-kind)" % (len(mism), len(okx), len(bad), len(walk), len(bad) - len(walk)))
    pairs = Counter((m[2], m[3]) for m in bad)
    for (c, o), n in pairs.most_common(): print("  crystal %-6s -> ours %-6s x%d" % (c, o, n))
    for c, o in pairs:
        print("  %s->%s at %s" % (c, o, " ".join("(%d,%d)" % (m[0], m[1]) for m in bad if (m[2], m[3]) == (c, o))))
    unused = [k for k in exc if k not in {(m[0], m[1]) for m in mism}]
    if unused: print("note: %d excepted cells no longer mismatch (stale exceptions): %s" % (len(unused), unused[:20]))
    import check_art_vs_collision as A          # v5: the cell classes above cannot see HOW a cliff/tree is drawn; the art checks can (art vs collision, seams, tree completeness)
    art = A.check(name)
    print("art checks (art vs collision, seams, tree completeness): %d finding(s)" % len(art))
    for x, y, k, d in art: print("  (%d,%d) %s: %s" % (x, y, k, d))
    if png: overlay(ci, oi, dx, dy, len(cf), len(cf[0]), [(m[0], m[1]) for m in bad], [(m[0], m[1]) for m in okx], png, [(m[0], m[1]) for m in cosm])
    sys.exit(1 if (bad or art) else 0)


main()
