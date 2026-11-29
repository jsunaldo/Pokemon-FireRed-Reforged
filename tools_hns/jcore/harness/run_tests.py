import sys, time, json, struct
sys.path.insert(0, '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/jcore')
import jt
from jt import *
RES = {}
ITEM = dict(POKE_BALL=4, BERRY_JUICE=44, LEFTOVERS=200, TM32=320, TM45=333, TM30=318, TM01=289)
def goto(name, x, y, face=None):
    g_, n_ = mapid(name)
    wait_idle()
    command(2, g_, n_, x, y)
    t0 = time.time()
    while time.time() - t0 < 40:
        s = S()
        if s['magic'] == 0x4A545354 and s['group'] == g_ and s['num'] == n_ and s['idle'] and (s['x'], s['y']) == (x, y):
            break
        time.sleep(0.4)
    s = wait_idle()
    if face: command(3, FACE[face])
    time.sleep(0.3)
    return s
def check(name, ok, detail=''):
    RES[name] = {'ok': bool(ok), 'detail': detail}
    log('%s %s %s' % ('PASS' if ok else 'FAIL', name, detail))
def finish_script(extra=lambda s: True, timeout=120, key=A):
    t0 = time.time()
    while time.time() - t0 < timeout:
        s = S()
        if s['idle'] and not s['battle'] and extra(s): return s
        tap(key, 0.15)
    s = S(); raise RuntimeError('script did not finish: map=%s pos=(%d,%d) idle=%s script=%s battle=%s hp=%s' % (mapname(s['group'], s['num']), s['x'], s['y'], s['idle'], s['script'], s['battle'], s['pHp'][:2]))

def t_center(name, label):
    goto(name, 7, 4, 'UP')
    command(6)       # wound party
    s = S(); wounded = s['pHp'][0] == 1
    # talk + yes
    tap(A, 0.2)
    s = finish_script(lambda s: s['pHp'][0] == s['pMax'][0] and s['pMax'][0] > 1, 90)
    check('heal_' + label, wounded and s['pHp'][0] == s['pMax'][0], 'party[0] %d/%d after nurse (was 1)' % (s['pHp'][0], s['pMax'][0]))
def t_pc(name, label):
    goto(name, 11, 2, 'UP')
    tap(A, 1.0)
    s = S()
    check('pc_' + label, s['script'] == 1 or not s['idle'], 'PC script active=%s' % (s['script'],))
    for _ in range(6): tap(B, 0.5)
    wait_idle()
def t_mart(name, label, item, downs, price_min=1):
    goto(name, *label[1], label[2]) if False else None
def buy(name, pos, face, item_name, downs):
    goto(name, pos[0], pos[1], face)
    iid = ITEM[item_name]
    poke(GJT + 112, iid.to_bytes(2, 'little'))
    time.sleep(1.0)
    m0 = S()['money']; c0 = S()['item']
    tap(A, 0.2)                 # talk to the clerk
    time.sleep(3.0)
    tap(A, 1.2)                 # BUY
    for _ in range(downs): tap(DOWN, 0.2)
    tap(A, 0.8)                 # pick item
    tap(A, 0.8)                 # quantity 1
    tap(A, 1.2)                 # YES
    time.sleep(1.5)
    for _ in range(3): tap(B, 0.6)
    s = finish_script(lambda s: True, 60, B)
    time.sleep(0.5); s = S()
    return m0, c0, s['money'], s['item']
def t_mart_one(name, pos, face, label, item_name, downs):
    m0, c0, m1, c1 = buy(name, pos, face, item_name, downs)
    check('buy_' + label, c1 == c0 + 1 and m1 < m0, '%s x%d->%d, money %d -> %d (spent %d)' % (item_name, c0, c1, m0, m1, m0 - m1))
def t_elevator():
    goto('GoldenrodCity_DepartmentStore_1F', 9, 6, 'UP')
    tap(UP, 0.5)     # step onto the trigger tile (9,5)
    time.sleep(3.0)
    s = S(); check('elevator_menu_open', s['script'] == 1 and (s['group'], s['num']) == mapid('GoldenrodCity_DepartmentStore_1F'), 'script=%s pos=(%d,%d)' % (s['script'], s['x'], s['y']))
    tap(UP, 0.3); tap(UP, 0.3); tap(A, 0.5)    # 1F -> 3F (cursor starts on 1F)
    t0 = time.time()
    while time.time() - t0 < 60:
        s = S()
        if s['idle'] and (s['group'], s['num']) == mapid('GoldenrodCity_DepartmentStore_3F'): break
        time.sleep(0.5)
    time.sleep(2.0); s = wait_idle()
    check('elevator_to_3F', (s['group'], s['num']) == mapid('GoldenrodCity_DepartmentStore_3F') and (s['x'], s['y']) == (9, 6), 'map=%s pos=(%d,%d)' % (mapname(s['group'], s['num']), s['x'], s['y']))
    tap(UP, 0.5); time.sleep(3.0)
    for _ in range(3): tap(DOWN, 0.3)   # 3F row3 -> row6 = B1F
    tap(A, 0.5)
    t0 = time.time()
    while time.time() - t0 < 60:
        s = S()
        if s['idle'] and (s['group'], s['num']) == mapid('GoldenrodCity_DepartmentStoreBasement'): break
        time.sleep(0.5)
    time.sleep(2.0); s = wait_idle()
    check('elevator_to_B1F', (s['group'], s['num']) == mapid('GoldenrodCity_DepartmentStoreBasement'), 'map=%s pos=(%d,%d)' % (mapname(s['group'], s['num']), s['x'], s['y']))
def fight(label, name, pos, face, want_badge_bit=None, tm=None):
    goto(name, pos[0], pos[1], face)
    if tm: poke(GJT + 112, ITEM[tm].to_bytes(2, 'little'))
    autopilot(True)
    tap(A, 0.3)
    first = None; t0 = time.time()
    while time.time() - t0 < 400:
        s = S()
        if s['battle'] and first is None:
            time.sleep(0.5); s = S(); first = [(sp, lv) for sp, lv in zip(s['eFirst'], s['eFirst']) ]
            first = list(s['eFirst'])
        if want_badge_bit is not None:
            if (s['badges'] >> want_badge_bit) & 1 and s['idle'] and not s['battle']: break
        elif first is not None and s['idle'] and not s['battle']: break
        if not s['battle']: tap(A, 0.2)
        else: time.sleep(0.3)
    autopilot(False)
    s = wait_idle()
    return first, s

def main():
    jt.start()
    log('booting new game...')
    boot()
    import os
    if not os.path.exists(H + '/base.sav'):
        command(1)          # SETUP
        savebase()
    else:
        log('continuing from base.sav')
    log('setup done', S()['badges'])
    try:
        # centers
        for nm, lb in [('VioletCity_PokemonCenter', 'Violet'), ('GoldenrodCity_PokemonCenter', 'Goldenrod'), ('CianwoodPokecenter', 'Cianwood')]:
            try: t_center(nm, lb)
            except Exception as e: check('heal_' + lb, False, repr(e))
        try: t_pc('VioletCity_PokemonCenter', 'Violet')
        except Exception as e: check('pc_Violet', False, repr(e))
        # marts
        for nm, pos, face, lb, it, downs in [('VioletCity_Mart', (4, 3), 'LEFT', 'Violet', 'POKE_BALL', 0),
                                              ('CherrygroveCity_Mart', (4, 3), 'LEFT', 'Cherrygrove', 'POKE_BALL', 0),
                                              ('CianwoodShop', (8, 9), 'UP', 'Cianwood_Leftovers', 'LEFTOVERS', 12)]:
            try: t_mart_one(nm, pos, face, lb, it, downs)
            except Exception as e: check('buy_' + lb, False, repr(e))
        try: t_elevator()
        except Exception as e: check('elevator', False, repr(e))
        # gyms: Abe (gym trainer, 0 badges), Falkner, Whitney
        s0 = S(); check('johto_badges_start_0', s0['badges'] == 0 and s0['jcount'] == 0, 'mask=%x' % s0['badges'])
        first, s = fight('abe', 'VioletCity_Gym', (11, 9), 'RIGHT', None) if False else (None, None)
        first, s = fight('falkner', 'VioletCity_Gym', (9, 5), 'UP', 0, 'TM32')
        check('falkner_ace_66', max(first) == 66, 'levels at battle start %s' % first)
        check('badge_zephyr_set', s['badges'] & 1 == 1 and s['jcount'] == 1, 'mask=%x count=%d tm32=%d' % (s['badges'], s['jcount'], s['item']))
        first, s = fight('whitney', 'GoldenrodCity_Gym', (15, 9), 'UP', 2, 'TM45')
        check('whitney_ace_67', max(first) == 67, 'levels at battle start %s' % first)
        check('badge_plain_set', (s['badges'] >> 2) & 1 == 1 and s['jcount'] == 2, 'mask=%x count=%d tm45=%d' % (s['badges'], s['jcount'], s['item']))
    finally:
        json.dump(RES, open(H + '/results.json', 'w'), indent=1)
        jt.stop()
main()
