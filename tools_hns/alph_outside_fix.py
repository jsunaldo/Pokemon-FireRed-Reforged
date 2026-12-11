#!/usr/bin/env python3
"""alph_outside_fix.py - Ruins of Alph (outside) walking access, v3-alphout (Python 3.9, idempotent).

The HnS layout splits the ruins into three walking regions joined only by Union Cave and by Surf: from the Route 32 / 36 gates a player could reach
only Kabuto + the Research Center + the Inner Chamber stairs.  Crystal (pokecrystal RuinsOfAlphOutside) has Kabuto, Ho-Oh, Omanyte, the Inner Chamber
and the Research Center on foot from the gates, Aerodactyl across the pond with Surf.  Two openings, existing metatiles only:

  W  row 26, x 14..18: a gap through the rock neck between the central ruins and the west half (Ho-Oh hut + west Union Cave door)
  T  (14,39)(15,39): gap in the terrace ledge line so the south Union Cave door (14,36) can be walked to
  S  x=4, y 35..40 + (5,40)(5,41): the walkable rock-top patch above the Omanyte hut gets a stair path down to the hut's front yard
  A  v3-alph2: Aerodactyl is Surf-only (Crystal).  The raised Omanyte yard / terrace hopped down the x=22 ledge column onto the pond's south shore and the
     bottom corridor.  A two-wide stack of the map's own pine trees (x=22..23, y 38..45, same 2x2 tree blocks as the east border) now closes it: it reads as
     impassable and is.  The west half of the corridor stays reachable by hopping (row 42 ledges, (9,43), (8,44)); the east half (Aerodactyl hut, south shore)
     needs Surf over the pond.  No new metatiles.
"""
import json, struct, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
LAY = json.loads((ROOT / "data/layouts/layouts.json").read_text())
l = [x for x in LAY["layouts"] if x and x["id"] == "LAYOUT_RUINS_OF_ALPH_OUTSIDE"][0]
W, H = l["width"], l["height"]
p = ROOT / l["blockdata_filepath"]
raw = bytearray(p.read_bytes())
B = list(struct.unpack("<%dH" % (W * H), raw[:W * H * 2]))


def put(x, y, mid, col=0, elev=3):
    B[y * W + x] = mid | (col << 10) | (elev << 12)


FLOOR = 217
# W: gap
for x in range(14, 19):
    put(x, 26, FLOOR)
put(18, 25, 125, 1, 0)                    # bottom-right corner of the rock face above the gap (was a vertical edge)
put(14, 27, 107, 1, 0)                    # top-left / top / top-right edge of the rock below
for x in range(15, 18):
    put(x, 27, 108, 1, 0)
put(18, 27, 109, 1, 0)
# S: path through the rock patch (3..5, 35..38; it was elevation 4 and walkable but sealed)
for y in range(35, 39):
    put(3, y, 138, 1, 0)
    put(5, y, 136, 1, 0)
for y in range(35, 41):
    put(4, y, FLOOR)
put(5, 40, FLOOR)
put(5, 41, FLOOR)
# T: ramp onto the south terrace (it was reachable only by hopping down from the Union Cave door, so the door itself could not be walked to)
put(14, 39, FLOOR)
put(15, 39, FLOOR)
# A: pine-tree wall, 2x2 tree blocks (top 20/21, bottom 28/29, collision on, elevation 0) copied from the east border
for ty in (38, 40, 42, 44):
    for tx in (22, 23):
        put(tx, ty, 20 + (tx & 1), 1, 0)
        put(tx, ty + 1, 28 + (tx & 1), 1, 0)
p.write_bytes(struct.pack("<%dH" % (W * H), *B) + raw[W * H * 2:])
print("ok")
