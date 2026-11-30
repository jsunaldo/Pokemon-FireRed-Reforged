#!/usr/bin/env python3
"""Behaviour check + mechanics-gap report for the Hoenn outdoor maps.

For every block of every in-scope map: Emerald metatile behaviour / layer type / encounter flags vs the CONVERTED FR attribute
files (as built).  Verifies each block, then writes
  docs/hoenn_maps/behavior_remap.md        remap table for the behaviours that occur (+ per-map counts)
  docs/hoenn_maps/mechanics_gaps.json      every map/tile affected by a mechanic FireRed lacks
"""
import json, struct, sys
from collections import Counter, defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hoenn_batch as B
import hoenn_port_tilesets as T
import hoenn_render as R

FR_NAME = {v: k for k, v in T.FR_MB.items()}
# Emerald behaviour -> human description of the mechanic FR lacks (only behaviours that lose behaviour are listed)
GAP_NOTE = {
    "MB_LONG_GRASS": "long grass (Emerald field effect: tall-grass mask for bikes/sprites) -> plain tall grass",
    "MB_ASHGRASS": "ash grass (collect Soot) -> tall grass; no soot, ash puff effect lost",
    "MB_DEEP_SAND": "deep sand (slow walking + footprints) -> sand",
    "MB_FOOTPRINTS": "footprint sand -> sand",
    "MB_SOOTOPOLIS_DEEP_WATER": "Sootopolis deep water (only passable by Dive) -> deep water (Surf only, no Dive)",
    "MB_JUMP_NORTHEAST": "diagonal ledge end -> north hop", "MB_JUMP_NORTHWEST": "diagonal ledge end -> north hop",
    "MB_JUMP_SOUTHEAST": "diagonal ledge end -> south hop", "MB_JUMP_SOUTHWEST": "diagonal ledge end -> south hop",
    "MB_SHORT_GRASS": "short grass (cosmetic, no encounters) -> normal", "MB_LONG_GRASS_SOUTH_EDGE": "long grass edge -> normal",
    "MB_MUDDY_SLOPE": "mud slope (Mach Bike only) -> normal", "MB_BUMPY_SLOPE": "bumpy slope (Acro Bike hop) -> normal",
    "MB_ISOLATED_VERTICAL_RAIL": "Acro Bike rail -> normal", "MB_ISOLATED_HORIZONTAL_RAIL": "Acro Bike rail -> normal",
    "MB_VERTICAL_RAIL": "Acro Bike rail -> normal", "MB_HORIZONTAL_RAIL": "Acro Bike rail -> normal",
    "MB_ACRO_BIKE_ONLY": "Acro Bike only tile", "MB_MACH_BIKE_ONLY": "Mach Bike only tile",
    "MB_CRACKED_FLOOR": "cracked floor", "MB_CRACKED_FLOOR_HOLE": "cracked floor hole",
    "MB_REFLECTIVE_..": "", "MB_MT_PYRE_HOLE": "Mt. Pyre hole -> fall warp",
    "MB_NON_ANIMATED_DOOR": "door -> cave door", "MB_ANIMATED_DOOR": "door -> warp door (no door animation tileset)",
    "MB_SECRET_BASE_WALL": "secret base wall (secret bases cut)", "MB_SECRET_BASE_TREE": "secret base tree (cut)",
    "MB_SHOAL_CAVE_ENTRANCE": "Shoal Cave tide entrance", "MB_STAIRS_OUTSIDE_ABANDONED_SHIP": "Abandoned Ship stairs",
    "MB_IMPASSABLE_SOUTH_AND_NORTH": "two-way impassable", "MB_IMPASSABLE_WEST_AND_EAST": "two-way impassable",
    "MB_ICE": "ice (FR ice id differs, remapped)",
}


TRIVIAL = {"MB_ANIMATED_DOOR", "MB_NON_ANIMATED_DOOR", "MB_ICE", "MB_NO_RUNNING", "MB_INTERIOR_DEEP_WATER", "MB_VASE"}
GAP_NOTE.update({
    "MB_BRIDGE_OVER_OCEAN": "bridge over ocean (Surf under / walk over, reflections) -> normal ground; walkable, Surf-under lost",
    "MB_BRIDGE_OVER_POND_MED": "bridge over pond -> normal", "MB_BRIDGE_OVER_POND_HIGH": "bridge over pond -> normal",
    "MB_BRIDGE_OVER_POND_MED_EDGE_1": "bridge edge -> normal", "MB_BRIDGE_OVER_POND_MED_EDGE_2": "bridge edge -> normal",
    "MB_BRIDGE_OVER_POND_HIGH_EDGE_1": "bridge edge -> normal", "MB_BRIDGE_OVER_POND_HIGH_EDGE_2": "bridge edge -> normal",
    "MB_FORTREE_BRIDGE": "Fortree wooden bridge -> normal", "MB_BIKE_BRIDGE_OVER_BARRIER": "bike bridge over barrier -> normal",
    "MB_PACIFIDLOG_VERTICAL_LOG_TOP": "Pacifidlog log bridge -> normal", "MB_PACIFIDLOG_VERTICAL_LOG_BOTTOM": "Pacifidlog log bridge -> normal",
    "MB_PACIFIDLOG_HORIZONTAL_LOG_LEFT": "Pacifidlog log bridge -> normal", "MB_PACIFIDLOG_HORIZONTAL_LOG_RIGHT": "Pacifidlog log bridge -> normal",
    "MB_REFLECTION_UNDER_BRIDGE": "water reflection under bridge -> normal (no reflection)",
    "MB_WATER_DOOR": "door entered from water -> normal tile (warp event still fires)",
    "MB_DEEP_SOUTH_WARP": "south warp out of deep water -> south arrow warp",
    "MB_BERRY_TREE_SOIL": "berry soil patch (berry planting cut; objects dropped) -> normal",
    "MB_SECRET_BASE_SPOT_RED_CAVE": "secret base entrance (cut) -> normal", "MB_SECRET_BASE_SPOT_BROWN_CAVE": "secret base entrance (cut) -> normal",
    "MB_SECRET_BASE_SPOT_YELLOW_CAVE": "secret base entrance (cut) -> normal", "MB_SECRET_BASE_SPOT_BLUE_CAVE": "secret base entrance (cut) -> normal",
    "MB_SECRET_BASE_SPOT_TREE_LEFT": "secret base entrance (cut) -> normal", "MB_SECRET_BASE_SPOT_TREE_RIGHT": "secret base entrance (cut) -> normal",
    "MB_SECRET_BASE_SPOT_SHRUB": "secret base entrance (cut) -> normal",
})


def attrs(paths):
    f = paths[3] / "metatile_attributes.bin"
    return struct.unpack("<%dI" % (f.stat().st_size // 4), f.read_bytes())


def main(maps):
    used = defaultdict(Counter)
    where = defaultdict(lambda: defaultdict(list))
    problems = []
    for name in maps:
        ei, ee, eb, el = R.render_emerald(name)
        _, _, fb, fl, (P, S) = R.render_fr(name)
        pd, sd = R.em_dir_for(el["primary_tileset"], "p"), R.em_dir_for(el["secondary_tileset"], "s")
        ea = {0: struct.unpack("<%dH" % (len((pd / "metatile_attributes.bin").read_bytes()) // 2), (pd / "metatile_attributes.bin").read_bytes()),
              1: struct.unpack("<%dH" % (len((sd / "metatile_attributes.bin").read_bytes()) // 2), (sd / "metatile_attributes.bin").read_bytes())}
        fa = {0: attrs(P), 1: attrs(S)}
        W = el["width"]
        for pos, (a, b) in enumerate(zip(eb, fb)):
            ia, ib = a & 0x3FF, b & 0x3FF
            e_attr = ea[0][ia] if ia < 512 else ea[1][ia - 512]
            f_attr = fa[0][ib] if ib < 640 else fa[1][ib - 640]
            beh = e_attr & 0xFF
            exp_beh, status = T.map_behavior(beh)
            if (f_attr & 0x1FF) != exp_beh or ((f_attr >> 29) & 3) != ((e_attr >> 12) & 3):
                problems.append((name, pos, hex(e_attr), hex(f_attr)))
            he, sf = T.EM_FLAGS.get(beh, (False, False))
            if ((f_attr >> 24) & 7) != ((2 if sf else 1) if he else 0):
                problems.append((name, pos, "enc", hex(e_attr), hex(f_attr)))
            used[beh][name] += 1
            if status in ("NONE", "REMAP") and T.EM_MB_NAME.get(beh) not in TRIVIAL:
                where[beh][name].append((pos % W, pos // W))
    print("blocks mismatching behaviour/layer/encounter bits:", len(problems), problems[:5])
    lines = ["# Emerald -> FireRed metatile behaviour remap, Hoenn outdoor maps (%d maps)\n" % len(maps),
             "SAME = identical id and meaning, REMAP = nearest FR behaviour (different id/name or lossy), NONE = no FR equivalent (MB_NORMAL), UNUSED = Emerald-unused id.\n",
             "| Emerald | id | FR | id | status | enc | blocks (total) | maps |", "|---|---|---|---|---|---|---|---|"]
    for beh, c in sorted(used.items()):
        fr, st = T.map_behavior(beh)
        he, sf = T.EM_FLAGS.get(beh, (False, False))
        enc = "water" if he and sf else "land" if he else "-"
        lines.append("| %s | 0x%02X | %s | 0x%02X | %s | %s | %d | %d |" % (T.EM_MB_NAME.get(beh, "?"), beh, FR_NAME[fr], fr, st, enc, sum(c.values()), len(c)))
    lines.append("\nChecked blocks: %d, mismatches: %d\n" % (sum(sum(c.values()) for c in used.values()), len(problems)))
    gaps = {}
    for beh, per in sorted(where.items()):
        nm = T.EM_MB_NAME[beh]
        fr, st = T.map_behavior(beh)
        gaps[nm] = {"fr_behavior": FR_NAME[fr], "status": st, "note": GAP_NOTE.get(nm, "no FR equivalent"),
                    "total_blocks": sum(len(v) for v in per.values()),
                    "maps": {m: {"blocks": len(v), "first_xy": v[:6]} for m, v in per.items()}}
    R.OUT.parent.mkdir(parents=True, exist_ok=True)
    (R.OUT.parent / "behavior_remap.md").write_text("\n".join(lines) + "\n")
    (R.OUT.parent / "mechanics_gaps.json").write_text(json.dumps(gaps, indent=1))
    for nm, g in gaps.items():
        print(nm, "->", g["fr_behavior"], g["status"], g["total_blocks"], "blocks in", len(g["maps"]), "maps")
    return problems


if __name__ == "__main__":
    main(sys.argv[1:] or B.SCOPE)
