"""Adds the Rocket-arc objects / coord events to the ported Johto maps and seals the Mahogany hideout stairs. Idempotent:
objects it owns are recognised by local_id (LOCALID_RA_*) and rebuilt each run. Python 3.9."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def load(m): return json.load(open('%s/data/maps/%s/map.json' % (ROOT, m)))
def save(m, j): open('%s/data/maps/%s/map.json' % (ROOT, m), 'w').write(json.dumps(j, indent=2) + '\n')
def obj(lid, gfx, x, y, script, move='MOVEMENT_TYPE_FACE_DOWN', flag='0', trainer=None, sight=0):
    return {'local_id': 'LOCALID_RA_' + lid, 'graphics_id': gfx, 'x': x, 'y': y, 'elevation': 0, 'movement_type': move,
            'movement_range_x': 0, 'movement_range_y': 0, 'trainer_type': 'TRAINER_TYPE_NORMAL' if trainer else 'TRAINER_TYPE_NONE',
            'trainer_sight_or_berry_tree_id': str(sight), 'script': script, 'flag': flag}
def trig(x, y, var, val, script): return {'type': 'trigger', 'x': x, 'y': y, 'elevation': 0, 'var': var, 'var_value': str(val), 'script': script}
F = lambda d: 'MOVEMENT_TYPE_FACE_' + d
def apply(m, objs=(), coords=(), drop_warp=None):
    j = load(m)
    j['object_events'] = [o for o in j['object_events'] if not str(o.get('local_id', '')).startswith('LOCALID_RA_')] + list(objs)
    j['coord_events'] = [c for c in j['coord_events'] if not c['script'].startswith('RA_')] + list(coords)
    if drop_warp is not None:
        j['warp_events'] = [w for w in j['warp_events'] if (w['x'], w['y']) != drop_warp]
    save(m, j)

G = 'OBJ_EVENT_GFX_'
apply('LakeOfRage', [
    obj('LAKE_LANCE', G + 'LANCE', 30, 37, 'LakeOfRage_EventScript_Lance', F('DOWN'), 'FLAG_HIDE_LAKE_RAGE_LANCE'),
    obj('LAKE_GIO', G + 'OLD_MAN_2', 28, 37, 'LakeOfRage_EventScript_Gio', F('RIGHT'), 'FLAG_HIDE_LAKE_RAGE_GIOVANNI'),
    obj('LAKE_GYARADOS', G + 'SHINY_GYARADOS', 32, 28, 'LakeOfRage_EventScript_RedGyarados', F('DOWN'), 'FLAG_HIDE_LAKE_RAGE_GYARADOS'),
    obj('LAKE_GRAMPS', G + 'OLD_MAN_1', 32, 35, 'LakeOfRage_EventScript_Gramps', F('LEFT')),
])
apply('MahoganyTown_Shop', [
    obj('SHOP_GRANNY', G + 'OLD_WOMAN', 2, 5, 'MahoganyTown_Shop_EventScript_Granny', F('DOWN')),
    obj('SHOP_LANCE', G + 'LANCE', 5, 7, 'MahoganyTown_Shop_EventScript_LanceIdle', F('DOWN'), 'FLAG_HIDE_MAHOGANY_SHOP_LANCE'),
    obj('SHOP_ARIANA', G + 'ROCKET_F', 8, 4, 'MahoganyTown_Shop_EventScript_ArianaIdle', F('DOWN'), 'FLAG_HIDE_MAHOGANY_SHOP_ARIANA'),
    obj('SHOP_GUARD', G + 'WORKER_M', 8, 5, 'MahoganyTown_Shop_EventScript_Guard', F('UP'), 'FLAG_HIDE_MAHOGANY_SHOP_GUARD'),
], [trig(5, 9, 'VAR_ROCKET_ARC', 2, 'RA_MahoganyTown_Shop_EventScript_LanceScene')], drop_warp=(8, 4))
# the hideout's own exit now leads back to the shop door instead of the (removed) stairs warp
hj = load('MahoganyHideout_B1F')
for w in hj['warp_events']:
    if w['dest_map'] == 'MAP_MAHOGANY_TOWN_SHOP': w['dest_warp_id'] = '0'
save('MahoganyHideout_B1F', hj)

R = 'RT_'
def gr(lid, gfx, x, y, face, sight, script):
    return obj(lid, gfx, x, y, script, F(face), 'FLAG_HIDE_RADIO_TOWER_ROCKETS', True, sight)
apply('GoldenrodCity_RadioTower_1F', [gr('RT1_GRUNT', G + 'ROCKET_M', 14, 7, 'RIGHT', 4, 'GoldenrodCity_RadioTower_1F_EventScript_Grunt')])
apply('GoldenrodCity_RadioTower_2F', [gr('RT2_GRUNT_M', G + 'ROCKET_M', 19, 7, 'LEFT', 3, 'GoldenrodCity_RadioTower_2F_EventScript_GruntM'),
                                      gr('RT2_GRUNT_F', G + 'ROCKET_F', 12, 9, 'RIGHT', 3, 'GoldenrodCity_RadioTower_2F_EventScript_GruntF')])
apply('GoldenrodCity_RadioTower_3F', [gr('RT3_GRUNT_A', G + 'ROCKET_M', 13, 7, 'RIGHT', 3, 'GoldenrodCity_RadioTower_3F_EventScript_GruntA'),
                                      gr('RT3_GRUNT_B', G + 'ROCKET_M', 24, 10, 'LEFT', 4, 'GoldenrodCity_RadioTower_3F_EventScript_GruntB')],
      [trig(29, 6, 'VAR_ROCKET_ARC', 3, 'RA_GoldenrodCity_RadioTower_3F_EventScript_CardReader')])
apply('GoldenrodCity_RadioTower_4F', [gr('RT4_GRUNT_M', G + 'ROCKET_M', 11, 11, 'UP', 3, 'GoldenrodCity_RadioTower_4F_EventScript_GruntM'),
                                      gr('RT4_EXEC', G + 'ROCKET_M', 16, 8, 'LEFT', 3, 'GoldenrodCity_RadioTower_4F_EventScript_Executive'),
                                      gr('RT4_GRUNT_F', G + 'ROCKET_F', 28, 9, 'UP', 4, 'GoldenrodCity_RadioTower_4F_EventScript_GruntF')])
apply('GoldenrodCity_RadioTower_5F', [
    obj('RT5_FAKE_DIRECTOR', G + 'GENTLEMAN', 11, 9, 'GoldenrodCity_RadioTower_5F_EventScript_FakeDirector', F('DOWN'), 'FLAG_HIDE_RADIO_TOWER_ROCKETS'),
    obj('RT5_DIRECTOR', G + 'GENTLEMAN', 11, 9, 'GoldenrodCity_RadioTower_5F_EventScript_Director', F('DOWN'), 'FLAG_HIDE_RADIO_TOWER_DIRECTOR'),
    obj('RT5_ARIANA', G + 'ROCKET_F', 28, 10, 'GoldenrodCity_RadioTower_5F_EventScript_Ariana', F('UP'), 'FLAG_HIDE_RADIO_TOWER_ROCKETS', True, 4),
    obj('RT5_ARCHER', G + 'ROCKET_M', 25, 12, 'GoldenrodCity_RadioTower_5F_EventScript_Archer', F('UP'), 'FLAG_HIDE_RADIO_TOWER_ROCKETS'),
    obj('RT5_GIOVANNI', G + 'GIOVANNI', 28, 12, 'GoldenrodCity_RadioTower_5F_EventScript_GiovanniIdle', F('LEFT'), 'FLAG_HIDE_RADIO_TOWER_GIOVANNI'),
])
apply('AzaleaTown_KurtsHouse', [
    obj('KURT', G + 'OLD_MAN_1', 4, 3, 'AzaleaTown_KurtsHouse_EventScript_Kurt', F('DOWN')),
    obj('KURT_GIRL', G + 'WOMAN_1', 10, 5, 'AzaleaTown_KurtsHouse_EventScript_Girl', F('DOWN')),
])
apply('AzaleaTown', [
    obj('AZ_GRAMPS', G + 'OLD_MAN_1', 44, 14, 'AzaleaTown_EventScript_Gramps', F('DOWN')),
    obj('AZ_YOUNGSTER', G + 'YOUNGSTER', 16, 23, 'AzaleaTown_EventScript_Youngster', F('DOWN')),
    obj('AZ_LASS', G + 'LASS', 27, 18, 'AzaleaTown_EventScript_Lass', F('DOWN')),
])
# Whirlpools: one 64x64 whirlpool + three invisible blockers fill each 2x2 patch of water (HnS placement).
def whirl(m, spots, pre):
    objs = []
    for i, (x, y) in enumerate(spots):
        objs.append(obj(pre + 'WP%d' % i, G + 'WHIRLPOOL', x, y, 'EventScript_Whirlpool', F('DOWN')))
        for k, (dx, dy) in enumerate([(0, -1), (1, -1), (1, 0)]):
            objs.append(obj(pre + 'WP%d_%d' % (i, k), G + 'INVISIBLE', x + dx, y + dy, 'EventScript_Whirlpool', F('DOWN')))
    return objs
apply('Route41', whirl('Route41', [(27, 66), (17, 42), (42, 46), (52, 53), (58, 76), (7, 41)], 'R41_'))
apply('DragonsDen_Cavern', whirl('DragonsDen_Cavern', [(24, 22), (15, 39)], 'DD_'))
