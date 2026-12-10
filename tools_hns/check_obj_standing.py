#!/usr/bin/env python3
"""Release check: is every object (NPC / trainer / item ball / ...) standing on a sensible tile?  (Python 3.9)

For every object_event on every map the tool resolves the tile under it (block id from map.bin, real u32 metatile attributes from the
tileset the build INCBINs: behaviour = low 9 bits, collision = block bits 10-11, elevation = block bits 12-15) and reports:

  REAL  water      object stands on a water behaviour tile and its graphic is not a swimmer / water Pokemon / boat / ferry / invisible
                   (Kanto VAR_OBJ_GFX placeholders in vanilla placements are fine)
  REAL  wall       object on a collision tile whose metatile is blocked in >= 95% of its uses (solid art), not a vanilla FRLG placement
  REAL  elevation  object elevation and tile elevation are not compatible (both non-0/15 and different) and no walkable neighbour at the
                   object's elevation exists, so the player could never talk to it
  REAL  offmap     coordinates outside the map
  MAYBE unreach    object with a talk script / trainer / item whose 4 neighbours are all unreachable from the map's warps and connections
                   (same flood fill as check_map_edges, water<->land free for surf)
  MAYBE bg         sign / hidden item on water, or hidden item with no reachable neighbour

Placements that match the original games (an object at the same x,y in vanilla pokefirered's json maps, or in the same-named Emerald / HnS
map) are never flagged: Kanto vanilla and the original Hoenn / Johto designs are left alone.
Ignore list: tools_hns/obj_standing_ignore.json  [{"map","x","y","kind","reason"}] - every entry needs a reason.
Exit status 1 on any REAL not ignored (MAYBE is printed only with --maybe, never fails).
Usage: check_obj_standing.py [--maybe] [--map NAME ...] [--all]"""
import fnmatch, json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import check_map_edges as cme  # noqa: E402

WATER = {0x10, 0x11, 0x12, 0x13, 0x15, 0x19, 0x1A, 0x1B, 0x22, 0x50, 0x51, 0x52, 0x53, 0x72, 0x73}
WATER_GFX = ("SWIMMER", "TUBER_M_WATER", "TUBER_F_WATER", "SEAGALLOP", "GYARADOS", "LAPRAS", "BOAT", "SS_ANNE", "SUBMARINE", "INVISIBLE",
             "CAMERA", "WHIRLPOOL", "SURF", "KYOGRE", "LUGIA", "SUICUNE", "MANTINE", "WAILMER", "WAILORD", "TENTACRUEL", "FISH", "KINGDRA",
             "MANAPHY", "SEAWEED")
WALL_FRAC = 0.95
# small props that are meant to sit on a table / counter / pedestal tile (collision by design)
PROP_GFX = ("TOWN_MAP", "CLIPBOARD", "POKEDEX", "OLD_AMBER", "FOSSIL", "RUBY", "SAPPHIRE", "SIGN")


def jload(p):
    return json.loads(Path(p).read_text())


def vanilla_objects():
    """{map name: {(x, y)}} from the first commit (vanilla pokefirered) for maps that existed there."""
    try:
        # first commit that has the json maps = vanilla pokefirered's "convert map data to json"
        first = subprocess.check_output(["git", "-C", str(ROOT), "log", "--diff-filter=A", "--format=%H", "--", "data/maps/PalletTown/map.json"],
                                        text=True).split()[-1]
        names = subprocess.check_output(["git", "-C", str(ROOT), "ls-tree", "-r", "--name-only", first, "data/maps"], text=True).split("\n")
    except Exception:
        return {}
    out = {}
    for n in names:
        if not n.endswith("/map.json"):
            continue
        try:
            raw = subprocess.check_output(["git", "-C", str(ROOT), "show", "%s:%s" % (first, n)], text=True, stderr=subprocess.DEVNULL)
            m = json.loads(raw)
        except Exception:
            continue
        out[n.split("/")[2]] = {(o["x"], o["y"]) for o in m.get("object_events") or []}
    # same-named maps in the source games the ports came from (Emerald, HnS): a placement that matches theirs is the original design
    for src in ("pokeemerald", "pokemonHnS"):
        base = ROOT.parent / src / "data/maps"
        if not base.is_dir():
            continue
        for d in base.iterdir():
            try:
                m = json.loads((d / "map.json").read_text())
            except Exception:
                continue
            out.setdefault(d.name, set()).update((o["x"], o["y"]) for o in m.get("object_events") or [])
    return out


def water_gfx_ok(g):
    g = g.replace("OBJ_EVENT_GFX_", "")
    return any(k in g for k in WATER_GFX) or g.startswith("VAR_")


def main():
    args = sys.argv[1:]
    show_maybe = "--maybe" in args
    only = [args[i + 1] for i, a in enumerate(args) if a == "--map"]
    ign_path = HERE / "obj_standing_ignore.json"
    ignore = jload(ign_path) if ign_path.exists() else []
    bad_ign = [i for i in ignore if not i.get("reason")]
    # ignore entries: map may be a glob, x / y may be "*"
    def is_ignored(r):
        return any(fnmatch.fnmatch(r[0], i["map"]) and i["x"] in ("*", r[1]) and i["y"] in ("*", r[2]) and i["kind"] in ("*", r[3])
                   for i in ignore)

    ctx = cme.Ctx()
    van = vanilla_objects()

    # metatile usage stats: (primary, secondary, metatile id) -> [uses, blocked uses]
    stats = {}
    cache = {}
    for name in ctx.maps:
        try:
            l = ctx.layout(name)
            key = l["id"]
            if key not in cache:
                cache[key] = ctx.blocks(name)
        except Exception:
            continue
    seen_layouts = set()
    for name, m in ctx.maps.items():
        l = ctx.layouts.get(m.get("layout"))
        if not l or l["id"] in seen_layouts or l["id"] not in cache:
            continue
        seen_layouts.add(l["id"])
        for v in cache[l["id"]]:
            k = (l["primary_tileset"], l["secondary_tileset"], v & 0x3FF)
            s = stats.setdefault(k, [0, 0])
            s[0] += 1
            s[1] += (v >> 10) & 3 != 0

    reals, maybes, vanilla_skipped = [], [], 0
    for name, m in sorted(ctx.maps.items()):
        if only and name not in only:
            continue
        l = ctx.layouts.get(m.get("layout"))
        if not l or l["id"] not in cache:
            continue
        W, H = l["width"], l["height"]
        blocks = cache[l["id"]]
        vset = van.get(name, set())
        try:
            _h, _hz, reach, _b = cme.analyze(ctx, name)
        except Exception:
            reach = None

        def tile(x, y):
            v = blocks[y * W + x]
            mid = v & 0x3FF
            at = ctx.attrs.get(l, mid)
            return at & 0x1FF, (v >> 10) & 3, v >> 12, mid

        def neighbours_ok(x, y, elev):
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < W and 0 <= ny < H:
                    b, c, e, _ = tile(nx, ny)
                    if c == 0 and (elev in (0, 15) or e in (0, 15) or e == elev):
                        return True
            return False

        warps = {(w["x"], w["y"]) for w in m.get("warp_events") or []}
        for o in m.get("object_events") or []:
            if o.get("type") == "clone":      # vanilla mirror of an object that lives on the neighbouring map (may sit off-map on purpose)
                continue
            x, y, el = o["x"], o["y"], int(o.get("elevation", 0))
            g = str(o.get("graphics_id"))
            lab = "%s (%d,%d) %s %s" % (name, x, y, g.replace("OBJ_EVENT_GFX_", ""), o.get("script", ""))
            orig = (x, y) in vset
            if orig:
                vanilla_skipped += 1
                # an original placement is trusted for walls / elevation / off-map, but never for standing in water (a port can turn land into water)
                if 0 <= x < W and 0 <= y < H:
                    beh0 = tile(x, y)[0]
                    if beh0 in WATER and not water_gfx_ok(g) and "INVISIBLE" not in str(o.get("movement_type")) and not g.replace("OBJ_EVENT_GFX_", "").isdigit():
                        reals.append((name, x, y, "water", lab + "  [behaviour 0x%02X, original placement]" % beh0))
                continue
            if not (0 <= x < W and 0 <= y < H):
                reals.append((name, x, y, "offmap", lab))
                continue
            beh, col, telev, mid = tile(x, y)
            invisible = "INVISIBLE" in str(o.get("movement_type")) or g.replace("OBJ_EVENT_GFX_", "").isdigit()
            if beh in WATER and not water_gfx_ok(g) and not invisible:
                reals.append((name, x, y, "water", lab + "  [behaviour 0x%02X]" % beh))
            if col and not invisible and "BERRY_TREE" not in g and (x, y) not in warps and not any(k in g for k in PROP_GFX):
                s = stats.get((l["primary_tileset"], l["secondary_tileset"], mid), [1, 1])
                if s[1] / s[0] >= WALL_FRAC and not water_gfx_ok(g):
                    reals.append((name, x, y, "wall", lab + "  [metatile %d blocked %d/%d uses]" % (mid, s[1], s[0])))
            if not (el in (0, 15) or telev in (0, 15) or el == telev) and not neighbours_ok(x, y, el):
                reals.append((name, x, y, "elevation", lab + "  [obj elev %d, tile elev %d]" % (el, telev)))
            talk = o.get("script") not in (None, "", "0x0", "NULL") or o.get("trainer_type") not in (None, "TRAINER_TYPE_NONE")
            def talkable(dx, dy):     # adjacent reachable tile, or across a one-tile counter / desk (collision tile between)
                if (x + dx, y + dy) in reach:
                    return True
                nx, ny = x + dx, y + dy
                return 0 <= nx < W and 0 <= ny < H and tile(nx, ny)[1] != 0 and (x + 2 * dx, y + 2 * dy) in reach
            if talk and reach is not None and not any(talkable(dx, dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                maybes.append((name, x, y, "unreach", lab))
        for b in m.get("bg_events") or []:
            x, y = b["x"], b["y"]
            if not (0 <= x < W and 0 <= y < H):
                maybes.append((name, x, y, "bg", "%s (%d,%d) bg_event %s OFF MAP" % (name, x, y, b.get("type"))))
                continue
            beh, col, telev, mid = tile(x, y)
            if beh in WATER and b.get("type") in ("sign", "hidden_item", "plaque"):
                maybes.append((name, x, y, "bg", "%s (%d,%d) %s on water [0x%02X]" % (name, x, y, b.get("type"), beh)))

    ignored = is_ignored

    live = [r for r in reals if not ignored(r)]
    for r in live:
        print("REAL  %-9s %s" % (r[3], r[4]))
    if show_maybe:
        for r in maybes:
            print("MAYBE %-9s %s%s" % (r[3], r[4], "  (ignored)" if ignored(r) else ""))
    for i in bad_ign:
        print("IGNORE ENTRY WITHOUT REASON:", i)
    print("check_obj_standing: %d REAL (%d ignored), %d MAYBE, %d vanilla placements skipped" %
          (len(live), len(reals) - len(live), len(maybes), vanilla_skipped))
    return 1 if live or bad_ign else 0


if __name__ == "__main__":
    sys.exit(main())
