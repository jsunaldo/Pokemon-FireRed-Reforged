#!/usr/bin/env python3
"""Shared helpers for the v3-npc ambient-NPC port.  Python 3.9."""
import json, re, struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
WT = HERE.parent.parent
ROOT = WT.parent
HNS = ROOT / "pokemonHnS"
DROPPED = ROOT / "hns_johto" / "dropped_scripts.json"

def load_map(name):
    return json.loads((WT / "data/maps" / name / "map.json").read_text())

_layouts = None
def layout_of(mapjson):
    global _layouts
    if _layouts is None:
        _layouts = {l["id"]: l for l in json.loads((WT / "data/layouts/layouts.json").read_text())["layouts"] if "id" in l}
    return _layouts[mapjson["layout"]]

_bins = {}
def tile(mapname, x, y):
    """-> (metatile, collision, elevation) or None if out of bounds"""
    mj = load_map(mapname); l = layout_of(mj)
    p = WT / l["blockdata_filepath"]
    if p not in _bins:
        b = p.read_bytes(); _bins[p] = struct.unpack("<%dH" % (len(b) // 2), b)
    w, h = l["width"], l["height"]
    if not (0 <= x < w and 0 <= y < h):
        return None
    v = _bins[p][y * w + x]
    return v & 0x3FF, (v >> 10) & 3, v >> 12

def parse_labels(text):
    """label -> list of cleaned lines (comments stripped), in file order"""
    out, cur = {}, None
    for ln in text.splitlines():
        m = re.match(r"^(\w+)::?\s*$", ln)
        if m:
            cur = m.group(1); out[cur] = []; continue
        if cur is None:
            continue
        s = ln.split("@")[0].rstrip() if ".string" not in ln else ln.rstrip()
        if s.strip():
            out[cur].append(s.strip())
    return out

def decode_text(lines):
    s = ""
    for l in lines:
        m = re.match(r'\.string "(.*)"$', l)
        if m: s += m.group(1)
    return s
