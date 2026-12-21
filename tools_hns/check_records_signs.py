#!/usr/bin/env python3
"""check_records_signs.py - no sign may open the link Battle Records screen (Python 3.9, read-only).

A metatile with behaviour MB_BATTLE_RECORDS opens Battle Records when the player faces it from below, unless
a sign bg_event sits on the same cell. Imported HnS tilesets carry that behaviour on ordinary signboards, so
every such cell must have a sign bg_event. The genuine boards in the link rooms are allowlisted below.
Exit 1 on any finding, or if a tileset used by a layout has no readable metatile attributes.
"""
import json, os, re, struct, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
os.chdir(ROOT)

# Maps whose Battle Records boards are meant to open Battle Records.
GENUINE = re.compile(r"(_PokemonCenter_2F|^EverGrandeCity_PokemonLeague_2F)$")
NUM_PRIMARY = 640

mb = open("include/constants/metatile_behaviors.h").read()
RECORDS = int(re.search(r"#define\s+MB_BATTLE_RECORDS\s+(0x[0-9A-Fa-f]+|\d+)", mb).group(1), 0) \
    if re.search(r"#define\s+MB_BATTLE_RECORDS\s", mb) else 0x8E

tdir = Path("src/data/tilesets")
headers = "\n".join(p.read_text() for p in tdir.glob("*headers*.h"))
metatiles = "\n".join(p.read_text() for p in tdir.glob("*metatiles*.h"))
incbins = dict(re.findall(r'(gMetatileAttributes_\w+)\[\]\s*=\s*INCBIN_U\d+\("([^"]+)"', metatiles))
tilesets = {m.group(1): incbins.get(m.group(2)) for m in re.finditer(
    r"const struct Tileset (\w+)\s*=\s*\{.*?\.metatileAttributes = (\w+)", headers, re.S)}
layouts = {l["id"]: l for l in json.load(open("data/layouts/layouts.json"))["layouts"] if "id" in l}

cache, unreadable, bad, checked = {}, set(), [], 0


def attributes(name):
    if name not in cache:
        path = tilesets.get(name)
        cache[name] = Path(path).read_bytes() if path and os.path.exists(path) else b""
    if not cache[name] and name not in (None, "NULL", "0"):
        unreadable.add(name)
    return cache[name]


for l in layouts.values():
    for k in ("primary_tileset", "secondary_tileset"):
        attributes(l.get(k))

for p in sorted(Path("data/maps").glob("*/map.json")):
    j = json.load(open(p))
    l = layouts.get(j.get("layout"))
    if not l:
        continue
    name = p.parent.name
    checked += 1
    if GENUINE.search(name):
        continue
    raw = Path(l["blockdata_filepath"]).read_bytes()
    width = l["width"]
    signs = {(e["x"], e["y"]) for e in j.get("bg_events") or [] if e.get("type") == "sign" and e.get("script")}
    for i, (v,) in enumerate(struct.iter_unpack("<H", raw)):
        m = v & 0x3FF
        data, idx = (attributes(l["primary_tileset"]), m) if m < NUM_PRIMARY else \
            (attributes(l["secondary_tileset"]), m - NUM_PRIMARY)
        if len(data) < idx * 4 + 4:
            continue
        if struct.unpack_from("<I", data, idx * 4)[0] & 0x1FF == RECORDS and (i % width, i // width) not in signs:
            bad.append("%s (%d,%d): opens Battle Records" % (name, i % width, i // width))

for u in sorted(unreadable):
    bad.append("UNREADABLE tileset %s: no metatile attributes found" % u)
for b in bad:
    print(b)
print("check_records_signs: %d map(s) checked, %d finding(s)" % (checked, len(bad)))
if bad:
    print("Do this: add a sign bg_event (map.json + scripts.inc text) on each listed cell; for an unreadable "
          "tileset, fix its INCBIN in src/data/tilesets or the parser in this file.")
sys.exit(1 if bad else 0)
