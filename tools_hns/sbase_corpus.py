#!/usr/bin/env python3
"""Vanilla corpus for the Secret Base tilesets: the Emerald Legacy SecretBase_* layouts (the only vanilla maps that use them)."""
import json, struct
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent.parent
EM = ROOT / "Pokemon_Emerald_Legacy"
PAD = 2


def layouts(sec="gTileset_SecretBaseBlueCave"):
    out = {}
    for l in json.loads((EM / "data/layouts/layouts.json").read_text())["layouts"]:
        if l["name"].startswith("SecretBase_") and (sec is None or l["secondary_tileset"] == sec):
            b = [v for (v,) in struct.iter_unpack("<H", (EM / l["blockdata_filepath"]).read_bytes())]
            bd = [v for (v,) in struct.iter_unpack("<H", (EM / l["border_filepath"]).read_bytes())]
            out[l["name"]] = dict(W=l["width"], H=l["height"], blocks=b, border=bd, sec=l["secondary_tileset"])
    return out


def mid_at(L, x, y):
    if 0 <= x < L["W"] and 0 <= y < L["H"]:
        return L["blocks"][y * L["W"] + x] & 0x3FF
    return L["border"][(y % 2) * 2 + (x % 2)] & 0x3FF


def windows(L):
    s = set()
    for y in range(-PAD, L["H"] + PAD - 1):
        for x in range(-PAD, L["W"] + PAD - 1):
            s.add((mid_at(L, x, y), mid_at(L, x + 1, y), mid_at(L, x, y + 1), mid_at(L, x + 1, y + 1)))
    return s


def corpus_windows(sec="gTileset_SecretBaseBlueCave"):
    s = set()
    for L in layouts(sec).values():
        s |= windows(L)
    return s


def collisions(sec="gTileset_SecretBaseBlueCave"):
    """{metatile id: {(collision, elevation)}} placed in vanilla."""
    d = {}
    for L in layouts(sec).values():
        for v in L["blocks"]:
            d.setdefault(v & 0x3FF, set()).add(((v >> 10) & 3, v >> 12))
    return d


if __name__ == "__main__":
    for sec in ("gTileset_SecretBaseBlueCave", None):
        w = corpus_windows(sec)
        ids = sorted({i for t in w for i in t})
        print(sec, len(w), "windows", ["%03X" % i for i in ids])
    print({("%03X" % k): sorted(v) for k, v in collisions().items()})
