"""Adjacency corpus learned from the ORIGINAL HnS/FRLG layouts (every layout in layouts.json sharing the primary tileset, except the
layout being validated).  Primary ids (<640) are tileset-global; pairs touching a secondary id only count for layouts with the same secondary."""
import json, struct
from collections import Counter, defaultdict
import crylib as C

def layouts():
    return [l for l in json.load(open(C.FR / "data/layouts/layouts.json"))["layouts"] if "id" in l]

def read(l):
    b = (C.FR / l["blockdata_filepath"]).read_bytes()
    return [v & 0x3FF for (v,) in struct.iter_unpack("<H", b)]

def learn(target_id, primary, secondary, extra=()):
    """returns right[(a,b)], down[(a,b)] -> count ; extra = [(W,H,ids)] additional original layouts (e.g. the pre-rebuild Route 28)"""
    right, down = Counter(), Counter()
    srcs = []
    for l in layouts():
        if l["id"] == target_id or l["primary_tileset"] != primary: continue
        srcs.append((l["width"], l["height"], read(l), l["secondary_tileset"] == secondary))
    for W, H, ids in extra: srcs.append((W, H, ids, True))
    for W, H, ids, same_sec in srcs:
        for y in range(H):
            for x in range(W):
                a = ids[y * W + x]
                for (dx, dy, tab) in ((1, 0, right), (0, 1, down)):
                    if x + dx < W and y + dy < H:
                        b = ids[(y + dy) * W + x + dx]
                        if (a >= 640 or b >= 640) and not same_sec: continue
                        tab[(a, b)] += 1
    return right, down

def context(mid, tables, which="all"):
    out = {"L": Counter(), "R": Counter(), "U": Counter(), "D": Counter()}
    right, down = tables
    for (a, b), n in right.items():
        if a == mid: out["R"][b] += n
        if b == mid: out["L"][a] += n
    for (a, b), n in down.items():
        if a == mid: out["D"][b] += n
        if b == mid: out["U"][a] += n
    return out
