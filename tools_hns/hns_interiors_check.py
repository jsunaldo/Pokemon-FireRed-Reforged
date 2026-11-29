#!/usr/bin/env python3
"""Pixel / behaviour checks for the ported Johto interior + dungeon maps, plus contact sheets grouped by city / dungeon.
Outputs in hns_johto/: interior_pixeldiff/<map>.png (+render_), contact_int_<group>.png, check_report_interiors.json, behavior_remap_interiors.md"""
import json, os, re, sys, math
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
ROOT = Path(__file__).resolve().parent.parent.parent
os.environ.setdefault("HOENN_FR", str(ROOT / "wt-jint"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hoenn_port_tilesets as T
import hns_port_tilesets as H
import hns_batch as B
import hns_johto_check as C
import hns_interiors as I

OUT = B.OUT
PD = OUT / "interior_pixeldiff"
GROUPS = [
    ("NewBark", r"^NewBarkTown_"), ("Cherrygrove", r"^CherrygroveCity_"), ("Violet", r"^VioletCity_"), ("Azalea", r"^AzaleaTown_"),
    ("Goldenrod_town", r"^GoldenrodCity_(BikeShop|BillsHouse|FlowerShop|GameCorner|Gym|House|PokemonCenter|TrainStation)"),
    ("Goldenrod_DeptStore", r"^GoldenrodCity_DepartmentStore"), ("Goldenrod_RadioTower", r"^GoldenrodCity_RadioTower"),
    ("Goldenrod_Underground", r"^GoldenrodCity_Underground"), ("Ecruteak", r"^(EcruteakCity_|BellchimeTrail)"),
    ("Olivine", r"^OlivineCity_"), ("Cianwood", r"^Cianwood"), ("Mahogany_LakeOfRage", r"^(MahoganyTown_|LakeOfRage_|RocketHideout|MahoganyHideout)"),
    ("Blackthorn", r"^BlackthornCity_"), ("Gates_and_route_houses", r"^(Gate_|ReceptionGate|Route\d+_|RuinsOfAlph_Lab)"),
    ("NationalPark", r"^NationalPark"), ("SproutTower", r"^SproutTower"), ("UnionCave", r"^UnionCave"), ("IlexForest", r"^IlexForest"),
    ("DarkCave", r"^DarkCave"), ("MtMortar", r"^MtMortar"), ("IcePath", r"^IcePath"), ("WhirlIslands", r"^WhirlIslands"),
    ("TinTower", r"^TinTower"), ("BurnedTower", r"^BurnedTower"), ("DragonsDen", r"^DragonsDen"), ("SlowpokeWell", r"^SlowpokeWell"),
    ("RuinsOfAlph", r"^RuinsOfAlph"), ("MtSilver", r"^MtSilver"), ("TohjoFalls_CliffEdge_Embedded", r"^(TohjoFalls|CliffEdge|EmbeddedTower)"),
]


def group_of(n):
    for g, rx in GROUPS:
        if re.search(rx, n):
            return g
    return "Other"


def fr_name(n):
    return I.FR_NAME(n)


def main():
    inn = json.loads((OUT / "interior_scope.json").read_text())["interiors"]
    maps = sys.argv[1:] or inn
    PD.mkdir(parents=True, exist_ok=True)
    tsets = B.hns_tilesets(C.HNS)
    layouts = {l["id"]: l for l in json.loads((C.HNS / "data/layouts/layouts.json").read_text())["layouts"] if "id" in l}
    src = H.Source(C.HNS)
    results, used = {}, defaultdict(Counter)
    for name in maps:
        ei, ee, eb, el = C.hns_side(name, tsets, layouts)
        fi, fe, fb, fl = C.fr_side(fr_name(name))
        diff = np.any(ei != fi, axis=2) if ei.shape == fi.shape else None
        n = int(diff.sum()) if diff is not None else -1
        w = ei.shape[1]
        if diff is not None and n:
            out = np.zeros((ei.shape[0], w * 3 + 8, 3), dtype=np.uint8)
            out[:, :w] = ei; out[:, w + 4:2 * w + 4] = fi
            d = (ei // 2 + 64).astype(np.uint8); d[diff] = (255, 0, 0); out[:, 2 * w + 8:] = d
            Image.fromarray(out).save(PD / ("%s.png" % name))
        Image.fromarray(fi).save(PD / ("render_%s.png" % name))
        hp = C.HNS / "data/tilesets" / tsets[el["primary_tileset"]]["kind"] / tsets[el["primary_tileset"]]["dir"]
        hs = C.HNS / "data/tilesets" / tsets[el["secondary_tileset"]]["kind"] / tsets[el["secondary_tileset"]]["dir"]
        fp, fs = C.fr_paths(fl["primary_tileset"]), C.fr_paths(fl["secondary_tileset"])
        ha = [C.attr_tables(hp, "<H"), C.attr_tables(hs, "<H")]
        fa = [C.attr_tables(fp, "<I"), C.attr_tables(fs, "<I")]
        bad = 0
        for a, b in zip(eb, fb):
            i, k = a & 0x3FF, b & 0x3FF
            x = ha[0][i] if i < 640 else ha[1][i - 640]
            y = fa[0][k] if k < 640 else fa[1][k - 640]
            beh = x & 0xFF
            eb_, st = src.map_behavior(beh)
            he, sf = src.flags.get(beh, (False, False))
            enc = (2 if sf else 1) if he else 0
            if (y & 0x1FF) != eb_ or ((y >> 29) & 3) != ((x >> 12) & 3) or ((y >> 24) & 7) != enc or (a & 0xFC00) != (b & 0xFC00):
                bad += 1
            used[beh][name] += 1
        results[name] = {"group": group_of(name), "size_px": [int(w), int(ei.shape[0])], "diff_pixels": n, "render_errors": [ee[:3], fe[:3]],
                         "block_ids_equal": eb == fb, "attr_mismatch_blocks": bad}
        print(name, results[name]["size_px"], "diff", n, "attr_bad", bad, "errs", len(ee), len(fe), flush=True)
    (OUT / "check_report_interiors.json").write_text(json.dumps(results, indent=1))
    # behaviour report
    FRN = {v: k for k, v in T.FR_MB.items()}
    L = ["# HnS -> FireRed metatile behaviours used by the Johto interior and dungeon maps\n", "| HnS | id | FR | id | status | blocks / maps |", "|---|---|---|---|---|---|"]
    none = []
    for beh, c in sorted(used.items()):
        fr, st = src.map_behavior(beh)
        L.append("| %s | 0x%02X | %s | 0x%02X | %s | %d / %d |" % (src.name.get(beh, "?"), beh, FRN[fr], fr, st, sum(c.values()), len(c)))
        if st in ("NONE", "UNUSED"):
            none.append((src.name.get(beh, hex(beh)), sum(c.values()), sorted(c)))
    L.append("\nBehaviours with NO FR equivalent used by these maps (mapped to MB_NORMAL or nearest):\n")
    for nme, cnt, mm in none:
        L.append("- %s: %d blocks in %s" % (nme, cnt, ", ".join(mm)))
    (OUT / "behavior_remap_interiors.md").write_text("\n".join(L) + "\n")
    # contact sheets
    byg = defaultdict(list)
    for n in maps:
        byg[group_of(n)].append(n)
    cell = 420
    for g, names in byg.items():
        k = len(names)
        cols = next((c for c in (5, 4, 3, 2) if k % c == 0 and k > c), None) or next((c for c in (4, 3, 5, 2) if k % c >= 2 and k > c), None) or min(k, 4)
        rows = math.ceil(k / cols)
        sheet = Image.new("RGB", (cols * cell, rows * (cell + 24)), (20, 20, 20))
        dr = ImageDraw.Draw(sheet)
        for i, n in enumerate(names):
            im = Image.open(PD / ("render_%s.png" % n)).convert("RGB")
            s = min((cell - 8) / im.width, (cell - 8) / im.height, 2.0)
            im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.NEAREST)
            x, y = (i % cols) * cell, (i // cols) * (cell + 24)
            sheet.paste(im, (x + 4, y + 22))
            r = results[n]
            dr.text((x + 6, y + 5), "%s %dx%d  px-diff %d  attr-mismatch %d" % (n, r["size_px"][0] // 16, r["size_px"][1] // 16, r["diff_pixels"], r["attr_mismatch_blocks"]), fill=(255, 255, 255))
        sheet.save(OUT / ("contact_int_%s.png" % g))
        print("sheet", g, len(names), "cols", cols, "rows", rows)
    print("TOTAL maps", len(results), "nonzero diff", [n for n, r in results.items() if r["diff_pixels"]], "attr bad", [n for n, r in results.items() if r["attr_mismatch_blocks"]])


main()
