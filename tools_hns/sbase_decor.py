#!/usr/bin/env python3
"""Emerald secret-base decoration stamps, parsed from Pokemon_Emerald_Legacy (header.h + tiles.h + metatile_labels.h).
stamps()[NAME] = dict(w, h, perm, tiles=[[id,...] row-major top row first], wall=[same ids for cells over a north wall])."""
import re, struct
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent.parent
EM = ROOT / "Pokemon_Emerald_Legacy"
SHAPE = {"1x1": (1, 1), "2x1": (2, 1), "3x1": (3, 1), "4x2": (4, 2), "2x2": (2, 2), "1x2": (1, 2), "1x3": (1, 3), "2x4": (2, 4), "3x3": (3, 3), "3x2": (3, 2)}


def labels():
    t = (EM / "include/constants/metatile_labels.h").read_text()
    return {m.group(1): int(m.group(2), 16) for m in re.finditer(r"#define METATILE_SecretBase_(\w+)\s+0x([0-9A-Fa-f]+)", t)}


def attrs():
    b = (EM / "data/tilesets/secondary/secret_base/metatile_attributes.bin").read_bytes()
    return struct.unpack("<%dH" % (len(b) // 2), b)


def stamps():
    L = labels()
    hdr = (EM / "src/data/decoration/header.h").read_text()
    tl = (EM / "src/data/decoration/tiles.h").read_text()
    arrs = {m.group(1): re.findall(r"DECOR_TILE\((\w+)\)", m.group(2)) for m in re.finditer(r"DecorGfx_(\w+)\[\] = \{(.*?)\};", tl, re.S)}
    out = {}
    for m in re.finditer(r"\[DECOR_(\w+)\] =\s*\{(.*?)\n    \}", hdr, re.S):
        n, body = m.group(1), m.group(2)
        if n == "NONE":
            continue
        perm = re.search(r"\.permission = DECORPERM_(\w+)", body).group(1)
        shape = re.search(r"\.shape = DECORSHAPE_(\w+)", body).group(1)
        g = re.search(r"\.tiles = DecorGfx_(\w+)", body).group(1)
        if perm == "SPRITE" or g not in arrs or not arrs[g]:
            continue
        w, h = SHAPE[shape]
        ids = [L[x] for x in arrs[g]]
        out[n] = dict(w=w, h=h, perm=perm, tiles=[ids[r * w:(r + 1) * w] for r in range(h)])
    return out


def collision(mid, perm):
    """ShowDecorationOnMap_: impassable if behaviour B9 or (perm != PASS_FLOOR and layer type != normal)."""
    a = attrs()[mid - 512]
    beh, layer = a & 0xFF, a >> 12
    return 1 if (beh == 0xB9 or (perm != "PASS_FLOOR" and layer != 0)) else 0


if __name__ == "__main__":
    for n, s in stamps().items():
        print(n, s["w"], s["h"], s["perm"], [["%03X" % i for i in r] for r in s["tiles"]], "col", [[collision(i, s["perm"]) for i in r] for r in s["tiles"]])
