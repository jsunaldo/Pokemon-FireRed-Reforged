#!/usr/bin/env python3
"""Pixel / behaviour / connection checks for the 36 ported Johto outdoor maps.

  render_hns(map)  HnS semantics from pokemonHnS's own files (tile<640 primary else secondary[t-640], palette<7 primary else secondary)
  render_fr(map)   FR semantics read back from the worktree exactly as the build includes them (hns_*.h INCBIN paths,
                   layouts.json, map.bin, map.json)
Outputs in hns_johto/: pixeldiff/<map>.png, contact_<area>.png, check_report.json, behavior_remap_johto.md, connections.json
Usage: hns_johto_check.py [map ...]   (default: all 36)
"""
import json, os, re, struct, sys
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
ROOT = Path(__file__).resolve().parent.parent.parent
os.environ.setdefault("HOENN_FR", str(ROOT / "wt-jmaps"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hoenn_port_tilesets as T
import hns_port_tilesets as H
import hns_batch as B

FR, HNS, OUT = B.FR, B.HNS, B.OUT
SCOPE = B.SCOPE
AREAS = {
    "towns": B.TOWNS,
    "routes_A_26-31_46": ["Route26", "Route26North", "Route27", "Route28", "Route29", "Route30", "Route31", "Route46"],
    "routes_B_32-39": ["Route32", "Route33", "Route34", "Route35", "Route36", "Route37", "Route38", "Route39"],
    "routes_C_40-48_lake": ["Route40", "Route41", "Route42", "Route43", "Route44", "Route45", "Route47", "Route48", "LakeOfRage", "LakeOfRageLowTide"],
}


def read_pal(path):
    p = Path(path)
    if not p.exists():
        return [(0, 0, 0)] * 16
    t = p.read_text().split()
    n = int(t[2])
    c = [tuple(int(x) >> 3 for x in t[3 + 3 * i:6 + 3 * i]) for i in range(n)]
    return c + [(0, 0, 0)] * (16 - len(c))


def read_tiles(path):
    a = np.array(Image.open(path), dtype=np.uint8)
    h, w = a.shape
    return [a[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8] for ty in range(h // 8) for tx in range(w // 8)]


class Sheet:
    def __init__(self, d, pal_paths=None):
        d = Path(d)
        self.tiles = read_tiles(d / "tiles.png")
        self.meta = (d / "metatiles.bin").read_bytes()
        pp = pal_paths or [d / "palettes" / ("%02d.pal" % i) for i in range(16)]
        self.pals = [read_pal(p) for p in pp] + [[(0, 0, 0)] * 16] * (16 - len(pp))


def render(P, S, blocks, W, Hh):
    cache = {}
    def tile_rgb(t, hf, vf, p):
        k = (t, hf, vf, p)
        if k in cache:
            return cache[k]
        px = P.tiles[t] if t < 640 else (S.tiles[t - 640] if t - 640 < len(S.tiles) else None)
        if px is None:
            cache[k] = None
            return None
        px = px[:, ::-1] if hf else px
        px = px[::-1, :] if vf else px
        pal = P.pals[p] if p < 7 else S.pals[p]
        lut = np.array(pal, dtype=np.uint8) * 8
        cache[k] = (lut[px], px != 0)
        return cache[k]
    img = np.zeros((Hh * 16, W * 16, 3), dtype=np.uint8)
    img[:] = np.array(P.pals[0][0], dtype=np.uint8) * 8
    errs = []
    for by in range(Hh):
        for bx in range(W):
            mid = blocks[by * W + bx] & 0x3FF
            src, i = (P.meta, mid) if mid < 640 else (S.meta, mid - 640)
            if (i + 1) * 16 > len(src):
                errs.append((bx, by, "metatile %d missing" % mid)); continue
            ents = struct.unpack_from("<8H", src, i * 16)
            for layer in (0, 1):
                for k in range(4):
                    e = ents[layer * 4 + k]
                    r = tile_rgb(e & 0x3FF, (e >> 10) & 1, (e >> 11) & 1, e >> 12)
                    if r is None:
                        errs.append((bx, by, "tile %d missing" % (e & 0x3FF))); continue
                    rgb, m = r
                    ox, oy = bx * 16 + (k % 2) * 8, by * 16 + (k // 2) * 8
                    reg = img[oy:oy + 8, ox:ox + 8]
                    reg[m] = rgb[m]
    return img, errs


def hns_side(name, tsets, layouts):
    j = json.loads((HNS / "data/maps" / name / "map.json").read_text())
    l = layouts[j["layout"]]
    blocks = [v for (v,) in struct.iter_unpack("<H", (HNS / l["blockdata_filepath"]).read_bytes())]
    def sh(sym):
        t = tsets[sym]
        return Sheet(HNS / "data/tilesets" / t["kind"] / t["dir"], t["pal_paths"])
    img, errs = render(sh(l["primary_tileset"]), sh(l["secondary_tileset"]), blocks, l["width"], l["height"])
    return img, errs, blocks, l


def fr_paths(sym):
    hdr = (FR / "src/data/tilesets/hns_headers.h").read_text()
    body = re.search(r"const struct Tileset %s =\s*\{(.*?)\};" % sym, hdr, re.S).group(1)
    f = lambda k: re.search(r"\.%s = (\w+)" % k, body).group(1)
    g = (FR / "src/data/tilesets/hns_graphics.h").read_text()
    mm = (FR / "src/data/tilesets/hns_metatiles.h").read_text()
    td = re.search(r"%s\[\] = INCBIN_U32\(\"([^\"]+)/tiles" % f("tiles"), g).group(1)
    pd = re.search(r"%s\[\]\[16\] =\s*\{\s*INCBIN_U16\(\"([^\"]+)/palettes/00" % f("palettes"), g).group(1)
    md = re.search(r"%s\[\] = INCBIN_U16\(\"([^\"]+)/metatiles" % f("metatiles"), mm).group(1)
    assert td == pd == md
    return FR / td


def fr_side(name):
    j = json.loads((FR / "data/maps" / name / "map.json").read_text())
    l = next(x for x in json.loads((FR / "data/layouts/layouts.json").read_text())["layouts"] if x.get("id") == j["layout"])
    blocks = [v for (v,) in struct.iter_unpack("<H", (FR / l["blockdata_filepath"]).read_bytes())]
    img, errs = render(Sheet(fr_paths(l["primary_tileset"])), Sheet(fr_paths(l["secondary_tileset"])), blocks, l["width"], l["height"])
    return img, errs, blocks, l


def attr_tables(d, fmt):
    b = (Path(d) / "metatile_attributes.bin").read_bytes()
    return [v for (v,) in struct.iter_unpack(fmt, b)]


def compare_all(maps):
    (OUT / "pixeldiff").mkdir(parents=True, exist_ok=True)
    tsets = B.hns_tilesets(HNS)
    layouts = {l["id"]: l for l in json.loads((HNS / "data/layouts/layouts.json").read_text())["layouts"]}
    src = H.Source(HNS)
    results, used = {}, defaultdict(Counter)
    for name in maps:
        ei, ee, eb, el = hns_side(name, tsets, layouts)
        fi, fe, fb, fl = fr_side(name)
        diff = np.any(ei != fi, axis=2) if ei.shape == fi.shape else None
        n = int(diff.sum()) if diff is not None else -1
        w = ei.shape[1]
        if diff is not None:
            out = np.zeros((ei.shape[0], w * 3 + 8, 3), dtype=np.uint8)
            out[:, :w] = ei; out[:, w + 4:2 * w + 4] = fi
            d = (ei // 2 + 64).astype(np.uint8); d[diff] = (255, 0, 0); out[:, 2 * w + 8:] = d
            Image.fromarray(out).save(OUT / "pixeldiff" / ("%s.png" % name))
        Image.fromarray(fi).save(OUT / "pixeldiff" / ("render_%s.png" % name))
        # behaviour / layer / encounter / collision, block by block
        hp, hs = HNS / "data/tilesets" / tsets[el["primary_tileset"]]["kind"] / tsets[el["primary_tileset"]]["dir"], HNS / "data/tilesets" / tsets[el["secondary_tileset"]]["kind"] / tsets[el["secondary_tileset"]]["dir"]
        fp, fs = fr_paths(fl["primary_tileset"]), fr_paths(fl["secondary_tileset"])
        ha = [attr_tables(hp, "<H"), attr_tables(hs, "<H")]
        fa = [attr_tables(fp, "<I"), attr_tables(fs, "<I")]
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
        results[name] = {"size_px": [int(w), int(ei.shape[0])], "diff_pixels": n, "render_errors": [ee[:3], fe[:3]],
                         "block_ids_equal": eb == fb, "attr_mismatch_blocks": bad}
        print(name, results[name]["size_px"], "diff", n, "attr_bad", bad, "errs", len(ee), len(fe), flush=True)
    (OUT / "check_report.json").write_text(json.dumps(results, indent=1))
    # behaviour report
    FRN = {v: k for k, v in T.FR_MB.items()}
    L = ["# HnS -> FireRed metatile behaviours used by the 36 Johto outdoor maps\n", "| HnS | id | FR | id | status | enc | blocks (total / maps) |", "|---|---|---|---|---|---|---|"]
    none = []
    for beh, c in sorted(used.items()):
        fr, st = src.map_behavior(beh)
        he, sf = src.flags.get(beh, (False, False))
        L.append("| %s | 0x%02X | %s | 0x%02X | %s | %s | %d / %d |" % (src.name.get(beh, "?"), beh, FRN[fr], fr, st, "water" if he and sf else "land" if he else "none", sum(c.values()), len(c)))
        if st in ("NONE", "UNUSED"):
            none.append((src.name.get(beh, hex(beh)), sum(c.values()), sorted(c)))
    L.append("\nBehaviours with NO FR equivalent that these maps use (mapped to MB_NORMAL):\n")
    for nme, cnt, mm in none:
        L.append("- %s: %d blocks in %s" % (nme, cnt, ", ".join(mm)))
    (OUT / "behavior_remap_johto.md").write_text("\n".join(L) + "\n")
    return results


def contact_sheets(maps, results):
    cell = 520
    font = None
    for area, names in AREAS.items():
        names = [n for n in names if n in maps]
        if not names:
            continue
        cols = 2 if len(names) <= 4 else 3
        rows = (len(names) + cols - 1) // cols
        # balanced rows: avoid a lone orphan
        sheet = Image.new("RGB", (cols * cell, rows * (cell + 24)), (20, 20, 20))
        dr = ImageDraw.Draw(sheet)
        for i, n in enumerate(names):
            im = Image.open(OUT / "pixeldiff" / ("render_%s.png" % n)).convert("RGB")
            s = min((cell - 8) / im.width, (cell - 8) / im.height)
            im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.NEAREST)
            x, y = (i % cols) * cell, (i // cols) * (cell + 24)
            sheet.paste(im, (x + 4, y + 22))
            r = results[n]
            dr.text((x + 6, y + 5), "%s  %dx%d px   pixel diff %d   attr mismatch %d" % (n, r["size_px"][0] // 16, r["size_px"][1] // 16, r["diff_pixels"], r["attr_mismatch_blocks"]), fill=(255, 255, 255))
        sheet.save(OUT / ("contact_%s.png" % area))
        print("sheet", area, len(names))


OPP = {"up": "down", "down": "up", "left": "right", "right": "left"}


def connection_check():
    maps = {n: json.loads((FR / "data/maps" / n / "map.json").read_text()) for n in SCOPE}
    byid = {m["id"]: n for n, m in maps.items()}
    dims = {}
    for n, m in maps.items():
        l = next(x for x in json.loads((FR / "data/layouts/layouts.json").read_text())["layouts"] if x.get("id") == m["layout"])
        dims[n] = (l["width"], l["height"])
    rep, bad, total = [], [], 0
    for n, m in maps.items():
        for c in m.get("connections", []):
            total += 1
            o = byid.get(c["map"])
            if o is None:
                bad.append((n, c, "target not in scope")); continue
            back = [x for x in maps[o].get("connections", []) if byid.get(x["map"]) == n and x["direction"] == OPP[c["direction"]]]
            ok = len(back) == 1 and back[0]["offset"] == -c["offset"]
            # overlap extent along the shared edge
            a, b = dims[n], dims[o]
            la, lb = (a[0], b[0]) if c["direction"] in ("up", "down") else (a[1], b[1])
            ov = min(la, lb + c["offset"]) - max(0, c["offset"])
            rep.append({"from": n, "dir": c["direction"], "to": o, "offset": c["offset"], "reciprocal": ok, "overlap_blocks": ov})
            if not ok or ov <= 0:
                bad.append((n, c, "not reciprocal or no overlap"))
    (OUT / "connections.json").write_text(json.dumps({"total": total, "bad": bad, "list": rep}, indent=1, default=str))
    print("connections", total, "bad", len(bad))
    return total, bad


if __name__ == "__main__":
    maps = sys.argv[1:] or SCOPE
    res = compare_all(maps)
    contact_sheets(maps, res)
    connection_check()
