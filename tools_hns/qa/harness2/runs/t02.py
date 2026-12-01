from common import *
import struct
def heal_loc():
    p = u(peek(sym('gSaveBlock1Ptr'), 4), 0, 4); b = peek(p + 28, 3); return mapname(b[0], b[1]) if True else None, b[2]
jt.start(2352)
try:
    jt.boot(); post_e4()
    goto('SlateportCity_Harbor', 10, 13)
    for k in (RIGHT, DOWN, DOWN, DOWN): tap(k, 0.5); time.sleep(0.4)
    time.sleep(2.5); wait_idle(); shotn('t02_a_offdock'); log(pos())
    check('t01_walk_off_dock', pos()[0] == 'SlateportCity', str(pos()))
    # Pokemon Center via real door
    command(6)   # wound party
    log('hp', S()['pHp'], S()['pMax'])
    goto('SlateportCity', 19, 20)
    tap(UP, 0.5); time.sleep(0.15); shotn('t02_b_door_mid'); time.sleep(0.4); tap(UP, 0.5)
    time.sleep(2.5); wait_idle(); log(pos()); check('t02_enter_center', pos()[0] == 'SlateportCity_PokemonCenter_1F', str(pos()))
    time.sleep(1); log('heal loc', heal_loc())
    check('t02_respawn_set', heal_loc()[0] == 'SlateportCity', str(heal_loc()) + ' (heal loc map; Slateport PC is the Slateport heal point)')
    goto('SlateportCity_PokemonCenter_1F', 7, 4, 'UP')
    s = S(); log('before heal', s['pHp'][:3], s['pMax'][:3])
    for k in range(25):
        tap(A, 0.4)
        s = S()
        if k > 2 and s['idle'] and s['pHp'][:6] == s['pMax'][:6] and k > 8: break
    s = S(); shotn('t02_c_healed'); log('after heal', s['pHp'], s['pMax'])
    check('t02_center_heals', s['pHp'][0] == s['pMax'][0] and s['pMax'][0] > 1, '%s / %s' % (s['pHp'], s['pMax']))
    # Mart
    mm = S()['money']
    goto('SlateportCity_Mart', 1, 4, 'UP'); tap(A, 0.5); time.sleep(1.5); tap(A, 0.5); time.sleep(1.5)
    shotn('t02_d_mart1')
    for k in range(4): tap(A, 0.5); time.sleep(1)
    shotn('t02_d_mart2')
    log('script', S()['script'], script_where())
finally:
    jt.stop()
