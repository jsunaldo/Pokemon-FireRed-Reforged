#!/usr/bin/env python3
"""v3.0 UI: real MAPSECs for the 217 Johto maps, Johto/Hoenn region-map section grids, Johto section data.

Run after make_region_pages.py (reads page_grids.json). Idempotent: it rewrites generated pieces from scratch.
  * src/data/region_map/region_map_sections.json : drops the 3 unused SEVII_ISLE_22..24 ids (free ids for Johto), appends
    the 49 Johto sections (name + bounding box in FR's 22x15 cell space)
  * data/maps/*/map.json : region_map_section for every Johto map, show_map_name = true on outdoor/dungeon maps
  * src/data/region_map/region_map_layout_johto.h, region_map_layout_hoenn.h, region_map_hoenn.h
"""
import json, glob, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SRC = os.path.abspath(os.path.join(ROOT, '..'))
HERE = os.path.dirname(__file__)

TOWNS = [('NEW_BARK_TOWN', 'NEW BARK TOWN'), ('CHERRYGROVE_CITY', 'CHERRYGROVE CITY'), ('VIOLET_CITY', 'VIOLET CITY'),
         ('AZALEA_TOWN', 'AZALEA TOWN'), ('GOLDENROD_CITY', 'GOLDENROD CITY'), ('ECRUTEAK_CITY', 'ECRUTEAK CITY'),
         ('OLIVINE_CITY', 'OLIVINE CITY'), ('CIANWOOD_CITY', 'CIANWOOD CITY'), ('MAHOGANY_TOWN', 'MAHOGANY TOWN'),
         ('BLACKTHORN_CITY', 'BLACKTHORN CITY')]
ROUTES = [('ROUTE_%d' % n, 'ROUTE %d' % n) for n in range(26, 49)]
LAKE = [('LAKE_OF_RAGE', 'LAKE OF RAGE')]
DUNGEONS = [('DARK_CAVE', 'DARK CAVE'), ('UNION_CAVE', 'UNION CAVE'), ('ILEX_FOREST', 'ILEX FOREST'),
            ('NATIONAL_PARK', 'NATIONAL PARK'), ('WHIRL_ISLANDS', 'WHIRL ISLANDS'), ('MT_MORTAR', 'MT. MORTAR'),
            ('ICE_PATH', 'ICE PATH'), ('MT_SILVER', 'MT. SILVER'), ('TOHJO_FALLS', 'TOHJO FALLS'),
            ('SPROUT_TOWER', 'SPROUT TOWER'), ('SLOWPOKE_WELL', 'SLOWPOKE WELL'), ('BURNED_TOWER', 'BURNED TOWER'),
            ('TIN_TOWER', 'TIN TOWER'), ('DRAGONS_DEN', "DRAGON'S DEN"), ('RUINS_OF_ALPH', 'RUINS OF ALPH')]
JOHTO = TOWNS + ROUTES + LAKE + DUNGEONS   # 49 ids, in this order after MAPSEC_WYRMSPIRE_ISLE
JOHTO_IDS = ['MAPSEC_' + k for k, _ in JOHTO]
DUNGEON_IDS = ['MAPSEC_' + k for k, _ in DUNGEONS]

HOENN_TOWNS = ['LITTLEROOT_TOWN', 'OLDALE_TOWN', 'DEWFORD_TOWN', 'LAVARIDGE_TOWN', 'FALLARBOR_TOWN', 'VERDANTURF_TOWN',
               'PACIFIDLOG_TOWN', 'PETALBURG_CITY', 'SLATEPORT_CITY', 'MAUVILLE_CITY', 'RUSTBORO_CITY', 'FORTREE_CITY',
               'LILYCOVE_CITY', 'MOSSDEEP_CITY', 'SOOTOPOLIS_CITY', 'EVER_GRANDE_CITY']

GATES = {'Gate_AzaleaTown_IlexForest': 'ILEX_FOREST', 'Gate_EcruteakCity_Route38': 'ROUTE_38', 'Gate_EcruteakCity_Route42': 'ROUTE_42',
         'Gate_GoldenrodCity_Route35': 'ROUTE_35', 'Gate_IlexForest_Route34': 'ROUTE_34', 'Gate_MahoganyTown_Route43': 'ROUTE_43',
         'Gate_NationalPark': 'NATIONAL_PARK', 'Gate_Route29_Route46': 'ROUTE_46', 'Gate_Route31_VioletCity': 'ROUTE_31',
         'Gate_Route40_TrainerHill_Courtyard': 'ROUTE_40', 'Gate_Route43': 'ROUTE_43', 'Gate_RuinsOfAlph_Route32': 'ROUTE_32',
         'Gate_RuinsOfAlph_Route36': 'ROUTE_36', 'ReceptionGate': 'ROUTE_43', 'BellchimeTrail': 'TIN_TOWER',
         'EmbeddedTower': 'TIN_TOWER', 'CliffEdgeCave': 'ROUTE_47', 'CliffEdgeGate': 'ROUTE_47'}
PREFIX = [('AzaleaTown', 'AZALEA_TOWN'), ('BlackthornCity', 'BLACKTHORN_CITY'), ('BurnedTower', 'BURNED_TOWER'),
          ('CherrygroveCity', 'CHERRYGROVE_CITY'), ('Cianwood', 'CIANWOOD_CITY'), ('DarkCave', 'DARK_CAVE'),
          ('DragonsDen', 'DRAGONS_DEN'), ('EcruteakCity', 'ECRUTEAK_CITY'), ('GoldenrodCity', 'GOLDENROD_CITY'),
          ('IcePath', 'ICE_PATH'), ('IlexForest', 'ILEX_FOREST'), ('LakeOfRage', 'LAKE_OF_RAGE'),
          ('Mahoganytown', 'MAHOGANY_TOWN'), ('MahoganyTown', 'MAHOGANY_TOWN'), ('MahoganyHideout', 'MAHOGANY_TOWN'),
          ('MtMortar', 'MT_MORTAR'), ('MtSilver', 'MT_SILVER'), ('NationalPark', 'NATIONAL_PARK'), ('NewBarkTown', 'NEW_BARK_TOWN'),
          ('OlivineCity', 'OLIVINE_CITY'), ('RuinsOfAlph', 'RUINS_OF_ALPH'), ('SlowpokeWell', 'SLOWPOKE_WELL'),
          ('SproutTower', 'SPROUT_TOWER'), ('TinTower', 'TIN_TOWER'), ('TohjoFalls', 'TOHJO_FALLS'), ('UnionCave', 'UNION_CAVE'),
          ('VioletCity', 'VIOLET_CITY'), ('WhirlIslands', 'WHIRL_ISLANDS')]

def mapsec_for(name):
    if name in GATES: return GATES[name]
    if name == 'JohtoOutOfRegionStub': return None
    m = re.match(r'Route(\d+)', name)
    if m: return 'ROUTE_' + m.group(1)
    for p, v in PREFIX:
        if name.startswith(p): return v
    raise SystemExit('no MAPSEC rule for ' + name)

def main():
    # ---- sections json
    jp = ROOT + '/src/data/region_map/region_map_sections.json'
    d = json.load(open(jp))
    secs = [x for x in d['map_sections'] if x['id'] not in ('MAPSEC_SEVII_ISLE_22', 'MAPSEC_SEVII_ISLE_23', 'MAPSEC_SEVII_ISLE_24')
            and x['id'] not in JOHTO_IDS]
    grids = json.load(open(HERE + '/page_grids.json'))
    jgrid = grids['johto_grid']
    # grid cells in my id space (anything not one of my Johto ids -> NONE)
    cells = [[('MAPSEC_NONE' if c not in JOHTO_IDS else c) for c in row] for row in jgrid]
    box = {}
    for y, row in enumerate(cells):
        for x, c in enumerate(row):
            if c == 'MAPSEC_NONE': continue
            b = box.setdefault(c, [x, y, x, y])
            b[0] = min(b[0], x); b[1] = min(b[1], y); b[2] = max(b[2], x); b[3] = max(b[3], y)
    missing = [i for i in JOHTO_IDS if i not in box]
    print('Johto ids not on the HnS grid (named but no cell):', missing)
    for k, nm in JOHTO:
        i = 'MAPSEC_' + k
        if i in box: b = box[i]; ent = {'id': i, 'name': nm, 'x': b[0], 'y': b[1], 'width': b[2] - b[0] + 1, 'height': b[3] - b[1] + 1}
        else: ent = {'id': i, 'name': nm, 'x': 0, 'y': 0, 'width': 1, 'height': 1}
        secs.append(ent)
    d['map_sections'] = secs
    open(jp, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
    print('sections', len(secs), '-> MAPSEC_NONE =', len(secs))

    # ---- Johto layout header
    def fmt(row): return '        {' + ', '.join(row) + '},\n'
    out = ['// Generated by tools_hns/ui/johto_mapsecs.py from Pokemon Heart & Soul\'s Johto section layout (see CREDITS_HNS.md).\n',
           '// Cells are in FireRed\'s 22x15 region map space (HnS\'s 28 columns minus 6 empty/plain ones).\n',
           'static const u8 sRegionMapSections_Johto[LAYER_COUNT][MAP_HEIGHT][MAP_WIDTH] = {\n    [LAYER_MAP] =\n    {\n']
    for row in cells:
        out.append(fmt([c if (c != 'MAPSEC_NONE' and c not in DUNGEON_IDS) else 'MAPSEC_NONE' for c in row]))
    out.append('    },\n    [LAYER_DUNGEON] =\n    {\n')
    # one dungeon cell (the top-left one) per dungeon: every dungeon cell gets its own icon sprite, and HnS's dungeons span 2-4 cells
    seen = set(); dcells = [['MAPSEC_NONE'] * len(row) for row in cells]
    for y, row in enumerate(cells):
        for x, c in enumerate(row):
            if c in DUNGEON_IDS and c not in seen:
                seen.add(c); dcells[y][x] = c
    for row in dcells:
        out.append(fmt(row))
    out.append('    },\n};\n')
    open(ROOT + '/src/data/region_map/region_map_layout_johto.h', 'w').write(''.join(out))

    # ---- Hoenn: grid + placeholder table (ids < KANTO_MAPSEC_START, names/positions from Emerald's json)
    em = json.load(open(SRC + '/pokeemerald/src/data/region_map/region_map_sections.json'))['map_sections']
    emby = {x['id']: x for x in em}
    fr_ids = [x['id'] for x in secs]
    hgrid = grids['hoenn_grid']
    hids = set(c for r in hgrid for c in r if c != 'MAPSEC_NONE')
    # only ids that exist as FR placeholders with the same value (first 88 FR ids are Emerald's order)
    valid = set(i for i in hids if i in fr_ids[:88])
    hcells = [[(c if c in valid else 'MAPSEC_NONE') for c in row] for row in hgrid]
    hbox = {}
    for y, row in enumerate(hcells):
        for x, c in enumerate(row):
            if c == 'MAPSEC_NONE': continue
            b = hbox.setdefault(c, [x, y, x, y])
            b[0] = min(b[0], x); b[1] = min(b[1], y); b[2] = max(b[2], x); b[3] = max(b[3], y)
    out = ['// Generated by tools_hns/ui/johto_mapsecs.py: PLACEHOLDER Hoenn page (Emerald art, resampled to 22 cells wide).\n',
           'static const u8 sRegionMapSections_Hoenn[LAYER_COUNT][MAP_HEIGHT][MAP_WIDTH] = {\n    [LAYER_MAP] =\n    {\n']
    for row in hcells: out.append(fmt(row))
    out.append('    },\n    [LAYER_DUNGEON] =\n    {\n')
    for row in hcells: out.append(fmt(['MAPSEC_NONE'] * len(row)))
    out.append('    },\n};\n')
    open(ROOT + '/src/data/region_map/region_map_layout_hoenn.h', 'w').write(''.join(out))
    ids = sorted(hbox, key=lambda i: fr_ids.index(i))
    out = ['// Generated by tools_hns/ui/johto_mapsecs.py. Hoenn MAPSEC ids (0..87, Emerald order) have no entry in the Kanto-based\n',
           '// name/position tables, so the placeholder Hoenn page keeps its own small table.\n',
           'struct HoennMapsecInfo { u8 id; u8 x; u8 y; u8 width; u8 height; const u8 *name; };\n']
    for i in ids:
        out.append('static const u8 sHoennName_%s[] = _("%s");\n' % (i[len('MAPSEC_'):], emby[i]['name']))
    out.append('static const struct HoennMapsecInfo sHoennMapsecs[] = {\n')
    for i in ids:
        b = hbox[i]
        out.append('    {%s, %d, %d, %d, %d, sHoennName_%s},\n' % (i, b[0], b[1], b[2] - b[0] + 1, b[3] - b[1] + 1, i[len('MAPSEC_'):]))
    out.append('};\n\n// Hoenn towns that can be Fly destinations; bit n of VAR_UI_HOENN_FLY.\nstatic const u8 sHoennFlyTowns[] = {\n')
    for t in HOENN_TOWNS: out.append('    MAPSEC_%s,\n' % t)
    out.append('};\n')
    open(ROOT + '/src/data/region_map/region_map_hoenn.h', 'w').write(''.join(out))
    missing_h = [t for t in HOENN_TOWNS if 'MAPSEC_' + t not in hbox]
    print('Hoenn sections on page:', len(ids), 'towns not on grid:', missing_h)

    # ---- maps
    n = 0; popups = 0
    for f in sorted(glob.glob(ROOT + '/data/maps/*/map.json')):
        j = json.load(open(f))
        if j.get('region_map_section') not in ('MAPSEC_NONE',) and not j['id'].startswith(('MAP_NEW_BARK', 'MAP_ROUTE')):
            pass
        name = j['name']
        # only touch Johto maps: those still MAPSEC_NONE, or already assigned by this script
        is_johto_new = j.get('region_map_section') == 'MAPSEC_NONE' or j.get('region_map_section') in JOHTO_IDS
        if not is_johto_new: continue
        sec = mapsec_for(name)
        j['region_map_section'] = 'MAPSEC_' + sec if sec else 'MAPSEC_NONE'
        outdoor_or_dungeon = j['map_type'] in ('MAP_TYPE_CITY', 'MAP_TYPE_TOWN', 'MAP_TYPE_ROUTE', 'MAP_TYPE_UNDERGROUND', 'MAP_TYPE_OCEAN_ROUTE')
        j['show_map_name'] = bool(sec) and outdoor_or_dungeon
        popups += j['show_map_name']
        open(f, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')
        n += 1
    print('maps updated', n, 'with name popups', popups)

if __name__ == '__main__':
    main()
