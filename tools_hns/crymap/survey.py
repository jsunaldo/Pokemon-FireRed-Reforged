#!/usr/bin/env python3
"""Phase 1 survey: Crystal vs our Johto map, per-map divergence.  Usage: survey.py [--out DIR] [map ...]"""
import json, re, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
import crylib as C

SCR = Path("/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/crymap")

# Crystal map -> our map (exact name matches are auto-found; these are the manual ones).  (ours, confidence)
ALIAS = {
    "NationalPark": ("NationalPark_Normal", "high"), "NationalParkBugContest": ("NationalPark_BugContest", "high"),
    "MountMortar1FOutside": ("MtMortar_1F_North", "low"), "MountMortar1FInside": ("MtMortar_1F_South", "low"),
    "MountMortar2FInside": ("MtMortar_2F", "med"), "MountMortarB1F": ("MtMortar_B1F", "med"),
    "IcePathB2FMahoganySide": ("IcePath_B2F", "low"), "WhirlIslandLugiaChamber": ("WhirlIslands_LugiaChamber", "med"),
    "WhirlIslandB1F": ("WhirlIslands_B1F", "low"), "WhirlIslandB2F": ("WhirlIslands_B2F", "low"),
    "SilverCaveOutside": ("MtSilver_Outside", "high"), "DarkCaveVioletEntrance": ("DarkCave_NorthSide", "med"),
    "DarkCaveBlackthornEntrance": ("DarkCave_SouthSide", "med"), "DragonsDen1F": ("DragonsDen_Cavern", "low"),
    "TohjoFalls": ("TohjoFalls_Cavern", "med"), "OlivinePort": ("OlivineCity_PortOutside", "med"),
    "TinTowerRoof": ("TinTower_RoofDay", "high"), "MahoganyTown": ("Mahoganytown", "high"),
    "SilverCaveRoom1": ("MtSilver_1F_WaterfallRoom", "low"), "SilverCaveRoom2": ("MtSilver_2F", "low"),
    "SilverCaveRoom3": ("MtSilver_3F", "low"),
}
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())


def pairs(idx):
    ours = {}
    for d in (C.FR / "data/maps").iterdir():
        if (d / "map.json").exists(): ours[norm(d.name)] = d.name
    out = []
    for cn, info in idx.items():
        if info["env"] not in ("ROUTE", "TOWN", "CAVE", "DUNGEON"): continue
        if cn in ALIAS: out.append((cn, ALIAS[cn][0], ALIAS[cn][1]))
        elif norm(cn) in ours: out.append((cn, ours[norm(cn)], "exact"))
    # only ones whose our layout uses an Hns primary tileset (i.e. the Johto port)
    L = {l["id"]: l for l in json.load(open(C.FR / "data/layouts/layouts.json"))["layouts"] if "id" in l}
    keep = []
    for cn, on, conf in out:
        j = json.load(open(C.FR / "data/maps" / on / "map.json"))
        if L[j["layout"]]["primary_tileset"].startswith("gTileset_Hns"): keep.append((cn, on, conf))
    return sorted(keep)


def hist(f):
    n = sum(len(r) for r in f)
    h = {k: 0 for k in C.FINE}
    for r in f:
        for c in r: h[c] += 1
    return {k: v / n for k, v in h.items()}


def resample(f, th, tw):
    Hh, W = len(f), len(f[0])
    return [[f[min(Hh - 1, int((y + .5) * Hh / th))][min(W - 1, int((x + .5) * W / tw))] for x in range(tw)] for y in range(th)]


def metrics(cf, of):
    ch, oh = hist(cf), hist(of)
    comp = 50 * sum(abs(ch[k] - oh[k]) for k in C.FINE)
    ch_h, ch_w = len(cf), len(cf[0])
    rs = resample(of, ch_h, ch_w)
    diff = sum(1 for y in range(ch_h) for x in range(ch_w) if C.COARSE[cf[y][x]] != C.COARSE[rs[y][x]])
    pos = 100 * diff / (ch_h * ch_w)
    # walkable-silhouette overlap (open+tall+ledge+water+door vs solid), IoU
    walk = lambda c: C.COARSE[c] != "solid"
    a = np.array([[walk(c) for c in r] for r in cf]); b = np.array([[walk(c) for c in r] for r in rs])
    iou = (a & b).sum() / max(1, (a | b).sum())
    return ch, oh, comp, pos, 100 * (1 - iou)


def note(ch, oh, cw, ch_, ow, oh_):
    bits = []
    name = {"path": "path/sand", "grass": "short grass", "tall": "tall grass", "water": "water", "ledge": "ledges", "door": "doors",
            "tree": "trees", "rock": "rock/walls", "ice": "ice"}
    d = sorted(((oh[k] - ch[k], k) for k in C.FINE), key=lambda t: -abs(t[0]))
    for v, k in d[:3]:
        if abs(v) >= 0.04: bits.append("%+d%% %s" % (round(v * 100), name[k]))
    r = (ow * oh_) / float(cw * ch_)
    if r > 1.35 or r < 0.74: bits.append("area x%.1f" % r)
    return ", ".join(bits) or "close"


def sbs(cimg, oimg, title):
    h = max(cimg.shape[0], oimg.shape[0]) + 14
    out = np.full((h + 0, cimg.shape[1] + oimg.shape[1] + 12, 3), 40, np.uint8)
    out[14:14 + cimg.shape[0], :cimg.shape[1]] = cimg
    out[14:14 + oimg.shape[0], cimg.shape[1] + 12:] = oimg
    im = Image.fromarray(out); d = ImageDraw.Draw(im)
    d.text((2, 1), "Crystal  %s" % title, fill=(255, 255, 255)); d.text((cimg.shape[1] + 14, 1), "ours", fill=(255, 255, 255))
    return im


def main():
    idx = C.cry_map_index()
    want = [a for a in sys.argv[1:]]
    SBS = SCR / "sbs"; SBS.mkdir(parents=True, exist_ok=True)
    rows = []
    for cn, on, conf in pairs(idx):
        if want and cn not in want: continue
        try:
            cf, cimg = C.cry_fine(cn, idx); of, oimg = C.our_fine(on)
        except Exception as e:
            print("FAIL", cn, on, repr(e)); continue
        ch, oh, comp, pos, sil = metrics(cf, of)
        cw, chh = len(cf[0]), len(cf)
        ow, ohh = len(of[0]), len(of)
        score = (comp + pos + sil) / 3.0
        sbs(cimg, oimg, "%s" % cn).save(SBS / ("%s.png" % cn))
        rows.append(dict(crystal=cn, ours=on, conf=conf, cdim=[cw, chh], odim=[ow, ohh], comp=round(comp, 1), pos=round(pos, 1),
                         sil=round(sil, 1), score=round(score, 1), note=note(ch, oh, cw, chh, ow, ohh), env=idx[cn]["env"],
                         chist={k: round(v, 3) for k, v in ch.items()}, ohist={k: round(v, 3) for k, v in oh.items()}))
        print("%-28s %-30s %5.1f  %s" % (cn, on, score, rows[-1]["note"]), flush=True)
    if not want: (SCR / "survey.json").write_text(json.dumps(sorted(rows, key=lambda r: -r["score"]), indent=1))


if __name__ == "__main__":
    main()
