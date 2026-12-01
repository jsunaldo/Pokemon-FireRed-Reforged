#!/usr/bin/env python3
"""Port the Emerald Legacy maps that hold the Hoenn legendaries (v3 Hoenn legends job).  Python 3.9.

Maps: Cave of Origin 1F/B1F, Sky Pillar (Outside, Entrance, 1F-5F, Top), Sealed Chamber, Desert Ruins, Island Cave, Ancient Tomb,
Southern Island.  Layouts + tilesets (new pruned secondaries, prefix hoenn_lg_) + map.json skeletons + registrations.
Events (objects / warps / signs) are written by hand in LEGEND_SPECS below; scripts live in data/scripts/hoenn_legends.inc and
data/maps/<name>/scripts.inc (written by hand).  Re-runnable: it only touches the maps listed here.
"""
import json, os, re, struct, sys
from collections import defaultdict
from pathlib import Path

WT = Path(__file__).resolve().parent.parent.parent
os.environ["HOENN_FR"] = str(WT)
sys.path.insert(0, str(WT / "tools_hns"))
import hoenn_port_tilesets as T
import hoenn_batch as B

FR, EM = T.FR, T.EM
GROUP = "gMapGroup_HoennInterior3"
PFX = "lg_"
CAMEL = lambda s: "".join(w.capitalize() for w in s.split("_"))

MAPS = ["CaveOfOrigin_1F", "CaveOfOrigin_B1F",
        "SkyPillar_Outside", "SkyPillar_Entrance", "SkyPillar_1F", "SkyPillar_2F", "SkyPillar_3F", "SkyPillar_4F", "SkyPillar_5F", "SkyPillar_Top",
        "SealedChamber_OuterRoom", "SealedChamber_InnerRoom", "DesertRuins", "IslandCave", "AncientTomb",
        "SouthernIsland_Exterior", "SouthernIsland_Interior"]
# layouts that belong to an EXISTING outdoor map (Emerald swaps them in with setmaplayoutindex): Route 131 always shows the Sky Pillar
EXTRA_LAYOUTS = ["LAYOUT_ROUTE131_SKY_PILLAR", "LAYOUT_ROUTE130_MIRAGE_ISLAND"]
MUSIC = {"SkyPillar": "MUS_HOENN_MT_CHIMNEY", "SouthernIsland": "MUS_HOENN_ROUTE119"}
SECTION = {"CaveOfOrigin": "MAPSEC_CAVE_OF_ORIGIN", "SkyPillar": "MAPSEC_SKY_PILLAR", "SealedChamber": "MAPSEC_SEALED_CHAMBER",
           "DesertRuins": "MAPSEC_DESERT_RUINS", "IslandCave": "MAPSEC_ISLAND_CAVE", "AncientTomb": "MAPSEC_ANCIENT_TOMB",
           "SouthernIsland": "MAPSEC_SOUTHERN_ISLAND"}


# metatiles scripts place at run time (setmetatile): kept even when no layout uses them.  name -> Emerald id
EXTRA_KEEP_NAMES = {"gTileset_Cave": {"Cave_EntranceCover": 0x229, "Cave_SealedChamberBraille_Mid": 0x235,
                                      "Cave_SealedChamberEntrance_BottomLeft": 0x232, "Cave_SealedChamberEntrance_BottomMid": 0x233,
                                      "Cave_SealedChamberEntrance_BottomRight": 0x234, "Cave_SealedChamberEntrance_TopLeft": 0x22A,
                                      "Cave_SealedChamberEntrance_TopMid": 0x22B, "Cave_SealedChamberEntrance_TopRight": 0x22C}}
EXTRA_KEEP = {k: set(v.values()) for k, v in EXTRA_KEEP_NAMES.items()}
LABELS_HDR = "include/constants/metatile_labels_legends.h"


def prefix_of(n):
    return n.split("_")[0]


def main():
    mg = json.loads((EM / "data/maps/map_groups.json").read_text())
    layouts = {l["id"]: l for l in json.loads((EM / "data/layouts/layouts.json").read_text())["layouts"]}
    J = {n: json.loads((EM / "data/maps" / n / "map.json").read_text()) for n in MAPS}
    lp = FR / "data/layouts/layouts.json"
    L = json.loads(lp.read_text())
    mine = {Path(layouts[J[n]["layout"]]["blockdata_filepath"]).parent.name for n in MAPS} | {Path(layouts[x]["blockdata_filepath"]).parent.name for x in EXTRA_LAYOUTS}
    # idempotent: drop what an earlier run of this script registered (dirs named after the Emerald dirs, or Hoenn_<dir>)
    L["layouts"] = [x for x in L["layouts"] if not ("blockdata_filepath" in x and Path(x["blockdata_filepath"]).parent.name in
                                                     mine | {"Hoenn_" + d for d in mine} and x.get("id", "").startswith("LAYOUT_") and
                                                     any(x["id"] in (layouts[lid_]["id"], layouts[lid_]["id"].replace("LAYOUT_", "LAYOUT_HOENN_", 1)) for lid_ in [J[n]["layout"] for n in MAPS] + EXTRA_LAYOUTS))]
    have_ids = {x.get("id") for x in L["layouts"]}
    have_dirs = {Path(x["blockdata_filepath"]).parent.name for x in L["layouts"] if "blockdata_filepath" in x}
    symdir = {}
    import hoenn_interiors as HI
    symdir = HI.em_tileset_dirs()
    # ---- tilesets
    used = {}
    for n, lid_ in [(n, J[n]["layout"]) for n in MAPS] + [("(extra)", x) for x in EXTRA_LAYOUTS]:
        l = layouts[lid_]
        if l["id"] in used:
            used[l["id"]]["maps"].append(n)
            continue
        blk = [v for (v,) in struct.iter_unpack("<H", (EM / l["blockdata_filepath"]).read_bytes())]
        brd = [v for (v,) in struct.iter_unpack("<H", (EM / l["border_filepath"]).read_bytes())]
        if l["id"].startswith("LAYOUT_SKY_PILLAR"):
            # Emerald's cracked floor (0x236) and holes (0x237) need the Mach Bike and drop you a floor: FR has neither.
            # Plain floor (0x234) in their place, collision bits cleared.  Logged in docs/hoenn_maps/legend_workarounds.md.
            blk = [((v & ~0x0C00 & ~0x3FF) | 0x234) if (v & 0x3FF) in (0x236, 0x237) else v for v in blk]
        if l["id"] == "LAYOUT_SKY_PILLAR_OUTSIDE":
            # Emerald opens the pillar door (setmetatile) after Wallace's scene; here it is always open: open-door metatiles, no collision
            for (dx, dy, mt) in ((14, 4, 0x2AA), (14, 5, 0x2B2)):
                i = dy * l["width"] + dx
                blk[i] = (blk[i] & 0xF000) | mt
        if l["id"] == "LAYOUT_SKY_PILLAR_3F":
            # Emerald reaches the middle stairs (7,1) only by falling through holes from above; with no holes the pocket is sealed by one rock
            # at (4,2).  That rock becomes corridor floor (0x2BE) so the stairs chain 3F -> 4F (7,1) -> 5F -> Top is walkable.
            i = 2 * l["width"] + 4
            blk[i] = (blk[i] & 0xF000) | 0x2BE
        used[l["id"]] = {"l": l, "blocks": blk, "border": brd, "maps": [n],
                         "sec_used": sorted({v & 0x3FF for v in blk + brd if (v & 0x3FF) >= 512})}
    by = defaultdict(list)
    for lid, u in used.items():
        by[(u["l"]["primary_tileset"], u["l"]["secondary_tileset"])].append(lid)
    assign, entries, labels = {}, [], []
    for (psym, ssym), lids in sorted(by.items()):
        assert psym == "gTileset_General", psym
        kind, pdir = symdir[psym]
        P = T.Tileset(kind, pdir)
        kind, dname = symdir[ssym]
        ts = T.Tileset(kind, dname)
        s = set()
        for lid in lids:
            s |= set(used[lid]["sec_used"]) or {512}
        s |= EXTRA_KEEP.get(ssym, set())
        keep = sorted(i - 512 for i in s)
        pruned = B.prune(ts, keep)
        conv = T.convert_secondary(pruned, P)
        inf = conv["info"]
        assert inf["tile_limit_ok"] and inf["metatile_limit_ok"], (ssym, inf)
        name = PFX + dname
        sym = "Lg" + CAMEL(dname)
        T.write_tileset("secondary", name, conv, sym)
        entries.append({"kind": "secondary", "dir": name, "sym": sym})
        newid = {512 + k: 640 + idx for idx, k in enumerate(keep)}
        for nm, eid in EXTRA_KEEP_NAMES.get(ssym, {}).items():
            labels.append("#define METATILE_Hoenn_%s 0x%03X\n" % (nm, newid[eid]))
        for lid in lids:
            assign[lid] = ("gTileset_HoennGeneral", "gTileset_Hoenn" + sym, newid)
        print("tileset", name, "<-", ssym, "metatiles", len(ts.metatiles), "->", len(conv["metatiles"]), "tiles", len(ts.tiles), "->", len(conv["tiles"]), "pals", inf["pals_used"])
    write_headers(entries)
    labels.append("#define METATILE_Hoenn_General_RockWall_RockBase 0x07C\n#define METATILE_Hoenn_General_RockWall_SandBase 0x091\n")
    (FR / LABELS_HDR).write_text("// GENERATED by tools_hns/legends/hoenn_legend_port.py: run-time metatiles of the legend caves (pruned lg_cave tileset ids)\n" + "".join(labels))
    # ---- layouts
    lay_out, lay_name = {}, {}
    for lid, u in used.items():
        l = u["l"]
        lid2 = lid if lid not in have_ids else lid.replace("LAYOUT_", "LAYOUT_HOENN_", 1)
        ld = Path(l["blockdata_filepath"]).parent.name
        ld2 = ld if ld not in have_dirs else "Hoenn_" + ld
        psym, ssym, newid = assign[lid]
        conv = B.block_mapper(newid)
        d = FR / "data/layouts" / ld2
        d.mkdir(parents=True, exist_ok=True)
        (d / "map.bin").write_bytes(b"".join(struct.pack("<H", v) for v in conv(u["blocks"])))
        (d / "border.bin").write_bytes(b"".join(struct.pack("<H", v) for v in conv(u["border"])))
        assert (l["width"] + 15) * (l["height"] + 14) <= 0x2800, "map too big: " + lid
        lay_out[lid2] = {"id": lid2, "name": l["name"] if lid2 == lid else l["name"] + "_Hoenn", "width": l["width"], "height": l["height"],
                         "border_width": 2, "border_height": 2, "primary_tileset": psym, "secondary_tileset": ssym,
                         "border_filepath": "data/layouts/%s/border.bin" % ld2, "blockdata_filepath": "data/layouts/%s/map.bin" % ld2}
        lay_name[lid] = lid2
    L["layouts"] = [x for x in L["layouts"] if x.get("id") not in lay_out] + list(lay_out.values())
    lp.write_text(json.dumps(L, indent=2) + "\n")
    # ---- map.json skeletons (events are merged from legend_events.json when present; never overwrite hand edits)
    for n in MAPS:
        j = J[n]
        p = FR / "data/maps" / n / "map.json"
        if p.exists():
            continue
        pre = prefix_of(n)
        m = {"id": j["id"], "name": n, "layout": lay_name[j["layout"]], "music": MUSIC.get(pre, "MUS_HOENN_CAVE_OF_ORIGIN"),
             "region_map_section": SECTION[pre], "requires_flash": False, "map_type": j["map_type"], "allow_cycling": True,
             "allow_escaping": False, "allow_running": True, "show_map_name": True, "weather": "WEATHER_NONE", "floor_number": 0,
             "battle_scene": "MAP_BATTLE_SCENE_NORMAL", "object_events": [], "warp_events": [], "coord_events": [], "bg_events": []}
        if j["weather"] in ("WEATHER_FOG_HORIZONTAL",):
            m["weather"] = j["weather"]
        (FR / "data/maps" / n).mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(m, indent=2) + "\n")
        sp = FR / "data/maps" / n / "scripts.inc"
        if not sp.exists():
            sp.write_text("%s_MapScripts::\n\t.byte 0\n" % n)
    # ---- registrations
    gp = FR / "data/maps/map_groups.json"
    G = json.loads(gp.read_text())
    for n in MAPS:
        if n not in G[GROUP]:
            G[GROUP].append(n)
    assert len(G[GROUP]) <= 127
    gp.write_text(json.dumps(G, indent=2) + "\n")
    (FR / "data/maps/hoenn_legend_map_scripts.inc").write_text("".join('\t.include "data/maps/%s/scripts.inc"\n' % n for n in MAPS))
    es = FR / "data/event_scripts.s"
    t = es.read_text()
    line = '\t.include "data/maps/hoenn_legend_map_scripts.inc"\n'
    if line not in t:
        anchor = '\t.include "data/maps/hoenn_interior_map_scripts.inc"\n'
        assert anchor in t
        es.write_text(t.replace(anchor, anchor + line, 1))
    print("ported", len(MAPS), "maps; group", GROUP, len(G[GROUP]))


def write_headers(entries):
    g, m, h = [], [], []
    for e in entries:
        rel = "data/tilesets/%s/hoenn_%s" % (e["kind"], e["dir"])
        s = e["sym"]
        g.append('const u32 gTilesetTiles_Hoenn%s[] = INCBIN_U32("%s/tiles.4bpp.lz");\n' % (s, rel))
        g.append("const u16 gTilesetPalettes_Hoenn%s[][16] =\n{\n" % s)
        for i in range(16):
            g.append('    INCBIN_U16("%s/palettes/%02d.gbapal"),\n' % (rel, i))
        g.append("};\n\n")
        m.append('const u16 gMetatiles_Hoenn%s[] = INCBIN_U16("%s/metatiles.bin");\n' % (s, rel))
        m.append('const u32 gMetatileAttributes_Hoenn%s[] = INCBIN_U32("%s/metatile_attributes.bin");\n\n' % (s, rel))
        h.append("const struct Tileset gTileset_Hoenn%s =\n{\n    .isCompressed = TRUE,\n    .isSecondary = TRUE,\n"
                 "    .tiles = gTilesetTiles_Hoenn%s,\n    .palettes = gTilesetPalettes_Hoenn%s,\n"
                 "    .metatiles = gMetatiles_Hoenn%s,\n    .metatileAttributes = gMetatileAttributes_Hoenn%s,\n"
                 "    .callback = NULL,\n};\n\n" % (s, s, s, s, s))
    hdr = "// GENERATED by tools_hns/legends/hoenn_legend_port.py - do not edit\n"
    for fn, body, inc in (("graphics.h", g, "hoenn_lg_graphics.h"), ("metatiles.h", m, "hoenn_lg_metatiles.h"), ("headers.h", h, "hoenn_lg_headers.h")):
        (T.GEN_DIR / inc).write_text(hdr + "".join(body))
        p = T.GEN_DIR / fn
        t = p.read_text()
        line = '#include "%s"\n' % inc
        if line not in t:
            p.write_text(t.rstrip("\n") + "\n\n" + line)


if __name__ == "__main__":
    main()
