from qa import *
HOOH, LUGIA = 250, 249
RAIKOU, ENTEI, SUICUNE = 243, 244, 245
def to_field_after_catch():
    t0 = time.time()
    while time.time() - t0 < 120:
        s = S()
        if s['idle'] and not s['battle']: return True
        t = sv4full()
        tap(B if 'nickname' in t.lower() else A, 0.4)
    return False
def catch_in_battle(tag):
    ok = battle_to_menu(60); log('menu visible', ok)
    shotn('c_%s_menu' % tag)
    tap(RIGHT, 0.4); tap(A, 0.4); time.sleep(2.5); shotn('c_%s_bag' % tag)
    tap(RIGHT, 0.4); time.sleep(0.8); tap(RIGHT, 0.4); time.sleep(1.0); shotn('c_%s_bag_balls' % tag)
    tap(A, 0.6); time.sleep(1.0); shotn('c_%s_bag_use' % tag)
    tap(A, 0.6)
    time.sleep(6)
    shotn('c_%s_throw' % tag)
    return to_field_after_catch()
def start_battle(face_map, pos, face):
    goto(face_map, pos[0], pos[1], face); tap(A, 0.4)
    t0 = time.time()
    while time.time() - t0 < 60 and not S()['battle']: tap(A, 0.3)
    return S()['battle']
jt.start(2352)
try:
    jt.boot(); jt.command(1)
    additem('ITEM_MASTER_BALL', 9)
    # ---- Ho-Oh: catch it
    additem('ITEM_RAINBOW_WING'); clrflag('FLAG_LEGENDS_FOUGHT_HOOH')
    c0 = count_species(HOOH)
    b = start_battle('TinTower_RoofDay', (10, 7), 'UP'); s = S()
    check('hooh_battle_starts', b and s['eSp'][0] == HOOH and s['eLv'][0] == 60, 'species %d level %d' % (s['eSp'][0], s['eLv'][0]))
    ok = catch_in_battle('hooh')
    c1 = count_species(HOOH); wait_idle(timeout=60)
    watch('FLAG_LEGENDS_FOUGHT_HOOH'); time.sleep(0.6)
    check('hooh_caught', ok and (c1[0] + c1[1]) == (c0[0] + c0[1]) + 1 and wres()[0] == 1, 'ho-oh party/pc %s -> %s, FOUGHT flag %d' % (c0, c1, wres()[0]))
    there = npc_responds('TinTower_RoofDay', (10, 7), 'UP')
    check('hooh_gone_after_catch', not there, 'pressing A facing (10,6) from (10,7): script/battle started = %s' % there)
    mash_idle(20)
    # ---- a beast: Raikou (Storm Plateau), caught with a Master Ball
    setflag('FLAG_BEASTS_RELEASED'); clrflag('FLAG_BEASTS_FOUGHT_RAIKOU')
    r0 = count_species(RAIKOU)
    b = start_battle('Route43_StormPlateau', (16, 5), 'UP'); s = S()
    check('raikou_battle_starts', b and s['eSp'][0] == RAIKOU, 'species %d level %d' % (s['eSp'][0], s['eLv'][0]))
    ok = catch_in_battle('raikou')
    r1 = count_species(RAIKOU); wait_idle(timeout=60)
    watch('FLAG_BEASTS_FOUGHT_RAIKOU'); time.sleep(0.6)
    check('raikou_caught', ok and (r1[0] + r1[1]) == (r0[0] + r0[1]) + 1 and wres()[0] == 1, 'raikou party/pc %s -> %s, FOUGHT flag %d' % (r0, r1, wres()[0]))
    shotn('c_after_raikou')
finally:
    jt.stop()
