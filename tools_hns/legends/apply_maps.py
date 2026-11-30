"""Idempotent map.json edits for the Johto legendaries (v3-legends). Run from the worktree root."""
import json, os
def load(m): return json.load(open('data/maps/%s/map.json' % m))
def save(m, d): open('data/maps/%s/map.json' % m, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
def obj(gfx, x, y, script, flag='0', local_id=None, move='MOVEMENT_TYPE_FACE_DOWN'):
    o = {}
    if local_id: o['local_id'] = local_id
    o.update({'graphics_id': gfx, 'x': x, 'y': y, 'elevation': 0, 'movement_type': move, 'movement_range_x': 0, 'movement_range_y': 0,
              'trainer_type': 'TRAINER_TYPE_NONE', 'trainer_sight_or_berry_tree_id': '0', 'script': script, 'flag': flag})
    return o
def add_obj(m, o):
    d = load(m)
    if not any(e['script'] == o['script'] and e['x'] == o['x'] and e['y'] == o['y'] for e in d['object_events']):
        d['object_events'].append(o); save(m, d)
def add_bg(m, b):
    d = load(m)
    if not any(e.get('script') == b['script'] for e in d['bg_events']):
        d['bg_events'].append(b); save(m, d)
add_obj('TinTower_RoofDay', obj('OBJ_EVENT_GFX_HO_OH', 10, 6, 'Legends_HoOh', 'FLAG_LEGENDS_HIDE_HOOH', 'LOCALID_LEGENDS_HOOH'))
add_obj('WhirlIslands_LugiaChamber', obj('OBJ_EVENT_GFX_LUGIA', 29, 12, 'Legends_Lugia', 'FLAG_LEGENDS_HIDE_LUGIA', 'LOCALID_LEGENDS_LUGIA'))
add_obj('TinTower_1F', obj('OBJ_EVENT_GFX_OLD_MAN_2', 7, 15, 'Legends_TinTowerSage', '0', 'LOCALID_LEGENDS_SAGE', 'MOVEMENT_TYPE_FACE_RIGHT'))
add_obj('PewterCity', obj('OBJ_EVENT_GFX_OLD_MAN_1', 27, 20, 'Legends_PewterOldMan', '0', 'LOCALID_LEGENDS_OLD_MAN'))
add_obj('GoldenrodCity_PokemonCenter', obj('OBJ_EVENT_GFX_CABLE_CLUB_RECEPTIONIST', 12, 4, 'Legends_GoldenrodGSBall', '0', 'LOCALID_LEGENDS_RECEPTIONIST'))
add_obj('AzaleaTown_KurtsHouse', obj('OBJ_EVENT_GFX_OLD_MAN_1', 4, 3, 'AzaleaTown_KurtsHouse_EventScript_Kurt', '0', 'LOCALID_LEGENDS_KURT'))
add_obj('IlexForest', obj('OBJ_EVENT_GFX_CELEBI', 28, 37, 'NULL', 'FLAG_LEGENDS_HIDE_CELEBI', 'LOCALID_LEGENDS_CELEBI'))
add_bg('IlexForest', {'type': 'sign', 'x': 32, 'y': 36, 'elevation': 0, 'player_facing_dir': 'BG_EVENT_PLAYER_FACING_ANY', 'script': 'Legends_IlexShrine'})
