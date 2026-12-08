"""Rocket-arc acceptance run (headless mGBA). Usage: python3 run_rocket.py [phase ...]  (phases: azalea lake mahogany whirl tower).
Evidence -> H/jt.log and H/results.json; each phase boots its own emulator, so the gdb port is released between phases."""
import sys, time, json, os, struct
H = '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/rocket'
WT = '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-rocket'
sys.path.insert(0, H)
import jt
from jt import *
from consts import val
os.chdir(WT)
RES = json.load(open(H + '/results.json')) if os.path.exists(H + '/results.json') else {}
def check(name, ok, detail=''):
    RES[name] = {'ok': bool(ok), 'detail': detail}
    log('%s %s %s' % ('PASS' if ok else 'FAIL', name, detail))
    json.dump(RES, open(H + '/results.json', 'w'), indent=1)
def goto(name, x, y, face=None):
    g_, n_ = mapid(name)
    wait_idle(); command(2, g_, n_, x, y)
    t0 = time.time()
    while time.time() - t0 < 40:
        s = S()
        if s['magic'] == 0x4A545354 and s['group'] == g_ and s['num'] == n_ and s['idle'] and (s['x'], s['y']) == (x, y): break
        time.sleep(0.4)
    try:
        s = wait_idle()
    except RuntimeError as e:
        log('goto: not idle on arrival (sight trigger?) ->', str(e)[:90]); return S()
    if face: command(3, FACE[face])
    time.sleep(0.3); return s
def flag(n): wait_idle(); command(11, n, 0); return S()['res'][0]
def var(n): wait_idle(); command(11, 0, n); return S()['res'][1]
def setvar(n, v): wait_idle(); command(10, n, v)
def setflag(n): wait_idle(); command(4, n)
def clrflag(n): wait_idle(); command(5, n)
def count(item):
    wait_idle(); poke(GJT + 112, item.to_bytes(2, 'little')); time.sleep(0.6); return S()['item']
def additem(item): wait_idle(); command(12, item, 1, 1)
def talk():
    tap(A, 0.3)
def quiet(s): return s['idle'] and not s['battle']
def mash_until_idle(key=A, timeout=150, battle_ok=True):
    """Advance text / menus (and auto-win battles) until the field is free again, at least 4 consecutive polls."""
    t0 = time.time(); k = 0
    while time.time() - t0 < timeout:
        s = S()
        if s['battle']:
            autopilot(True); k = 0; time.sleep(0.5); continue
        autopilot(False)
        if quiet(s):
            k += 1
            if k >= 4: return s
            time.sleep(0.25); continue
        k = 0; tap(key, 0.12)
    raise RuntimeError('mash timeout: %s' % (script_where(),))
def hold(key, secs):
    poke(GKEYS, key.to_bytes(2, 'little')); time.sleep(secs); poke(GKEYS, b'\0\0')
def pos(): s = S(); return (mapname(s['group'], s['num']), s['x'], s['y'])
def fl(n): return val(n)
def var_safe(n):
    s = S()
    if not (s['idle'] and not s['battle']): return -1
    command(11, 0, n); return S()['res'][1]
def boot_game():
    jt.start(); log('booting...'); boot(); command(1)
    for m in ('FLAG_BADGE01_GET',): pass
    # six Johto badges so route-scaled levels are in the 60s
    F_JO = val('FLAG_BADGE_JOHTO_FIRST')
    for i in range(8): command(4 if i < 4 else 5, F_JO + i)
def end_game():
    jt.stop(); time.sleep(1)

def wait_battle(timeout):
    """wait for a trainer sight scene to reach its battle, pressing A through the 'Stop right there!' text (a bare wait never gets there)"""
    t0 = time.time()
    while time.time() - t0 < timeout and not S()['battle']:
        if S()['idle']: time.sleep(0.2)
        else: tap(A, 0.15)

def phase_azalea():
    boot_game()
    goto('AzaleaTown_KurtsHouse', 4, 4, 'UP'); talk(); time.sleep(1.2)
    w = text_read(); check('azalea_kurt_text', 'GOLD' in w, w)
    mash_until_idle(key=B)   # Kurt now ends in his ball shop (pokemart): B backs out of the shop; A would buy a Net Ball and never go idle
    for nm, (x, y, face, lab) in {'gramps': (44, 15, 'UP', 'Gramps'), 'youngster': (16, 24, 'UP', 'Youngster'), 'lass': (27, 19, 'UP', 'Lass')}.items():
        goto('AzaleaTown', x, y, face); talk(); time.sleep(1.2)
        w = text_read(); check('azalea_%s_text' % nm, 'GOLD' in w or 'ROCKET' in w, w)
        mash_until_idle()
    # Slowpoke Well maps carry no objects at all, and the data has no Rocket trainers
    for m in ('SlowpokeWell_B1F', 'SlowpokeWell_B2F'):
        d = json.load(open(WT + '/data/maps/%s/map.json' % m))
        check('well_no_rockets_' + m, not any('ROCKET' in o['graphics_id'] or 'GRUNT' in o['script'] or 'Proton' in o['script'] for o in d['object_events']) and not d['coord_events'],
              '%d objects, %d coord events' % (len(d['object_events']), len(d['coord_events'])))
    end_game()

def phase_lake():
    boot_game()
    VR = val('VAR_ROCKET_ARC')
    setvar(VR, 0)
    for f in ('FLAG_HIDE_LAKE_RAGE_LANCE', 'FLAG_HIDE_LAKE_RAGE_GIOVANNI'): setflag(val(f))
    clrflag(val('FLAG_HIDE_LAKE_RAGE_GYARADOS'))
    goto('LakeOfRage', 32, 29, 'UP')
    talk(); time.sleep(2)
    t0 = time.time()
    while time.time() - t0 < 60 and not S()['battle']: tap(A, 0.1)
    s = S(); check('lake_red_gyarados_battle', s['battle'], 'enemy %s levels %s' % (s['eSp'][:1], s['eLv'][:1]))
    check('lake_gyarados_species', s['eSp'][0] == val('SPECIES_GYARADOS') if False else s['eSp'][0] == 130, str(s['eSp'][0]))
    s = mash_until_idle()
    check('lake_gyarados_gone_state1', var(VR) == 1 and flag(val('FLAG_HIDE_LAKE_RAGE_GYARADOS')) == 1, 'VAR_ROCKET_ARC=%d' % var(VR))
    check('lake_red_scale_given', count(val('ITEM_RED_SCALE')) >= 1, 'red scales %d (beta 44+: RED SCALE key item replaced the Nugget)' % count(val('ITEM_RED_SCALE')))
    check('lake_lance_shown', flag(val('FLAG_HIDE_LAKE_RAGE_LANCE')) == 0 and flag(val('FLAG_HIDE_LAKE_RAGE_GIOVANNI')) == 0, 'hide flags clear')
    # refusal path: DOWN+A chooses NO at the yes/no
    goto('LakeOfRage', 30, 38, 'UP')
    for _ in range(40):
        tap(A, 0.2)
        if S()['script']: break
    t0 = time.time()
    while time.time() - t0 < 60:
        s = S()
        if quiet(s): break
        tap(DOWN, 0.15); tap(A, 0.2)
    check('lake_refuse_keeps_state1', var(VR) == 1 and flag(val('FLAG_ROCKET_LANCE_REFUSED')) == 1, 'VAR=%d refused=%d' % (var(VR), flag(val('FLAG_ROCKET_LANCE_REFUSED'))))
    # accept path
    goto('LakeOfRage', 30, 38, 'UP'); talk()
    mash_until_idle()
    check('lake_accept_state2', var(VR) == 2 and flag(val('FLAG_HIDE_LAKE_RAGE_LANCE')) == 1, 'VAR=%d' % var(VR))
    end_game()

def phase_mahogany():
    boot_game()
    VR = val('VAR_ROCKET_ARC')
    setvar(VR, 2)
    goto('MahoganyTown_Shop', 5, 10, 'UP')
    hold(UP, 0.35)
    t0 = time.time()
    s = mash_until_idle(timeout=240)
    check('mahogany_scene_state3', var(VR) == 3, 'VAR=%d pos=%s' % (var(VR), pos()))
    check('mahogany_paddle_given', count(val('ITEM_WHIRL_PADDLE')) == 1 and flag(val('FLAG_GOT_WHIRL_PADDLE')) == 1, 'paddle=%d' % count(val('ITEM_WHIRL_PADDLE')))
    # sealed: walking onto the old stairs tile (8,4) must not warp
    goto('MahoganyTown_Shop', 7, 4, 'RIGHT')
    hold(RIGHT, 0.6)
    check('mahogany_stairs_sealed', pos()[0] == 'MahoganyTown_Shop', 'pos after stepping on (8,4): %s' % (pos(),))
    # guard in front of the stairs talks
    goto('MahoganyTown_Shop', 8, 6, 'UP'); talk(); time.sleep(1.2)
    w = text_read(); check('mahogany_guard_text', 'sealed' in w, w)
    mash_until_idle()
    end_game()

def phase_whirl():
    boot_game()
    # without the paddle: message only
    goto('Route41', 41, 46, 'RIGHT'); talk(); time.sleep(1.2)
    w = text_read(); check('whirl_no_paddle_blocked', 'swirling' in w, w)
    mash_until_idle()
    check('whirl_no_paddle_stays', pos()[1] == 41, str(pos()))
    additem(val('ITEM_WHIRL_PADDLE'))
    goto('Route41', 41, 46, 'RIGHT'); talk(); time.sleep(1.5)
    mash_until_idle()
    p = pos(); check('whirl_with_paddle_crosses', p[1] == 44 and p[2] == 46, str(p))
    end_game()

def phase_tower():
    boot_game()
    VR = val('VAR_ROCKET_ARC'); setvar(VR, 3)
    goto('GoldenrodCity_RadioTower_1F', 9, 7, 'RIGHT')   # grunt at (14,7) faces west, sight 4
    hold(RIGHT, 0.6)
    wait_battle(30)     # the sight scene stops at the grunt's intro text: A must be pressed to reach the battle
    time.sleep(1.5); s = S(); check('tower_1f_grunt_sight', s['battle'], 'pos %s enemy %s levels %s' % (pos(), s['eSp'][:3], s['eLv'][:3]))
    mash_until_idle()
    if not s['battle']:
        goto('GoldenrodCity_RadioTower_1F', 13, 7, 'RIGHT'); talk(); time.sleep(2)
        check('tower_1f_grunt_talk', S()['script'] or S()['battle'], 'pos %s script %s' % (pos(), S()['script']))
        mash_until_idle()
    # card reader: stepping up to (29,6) on 3F pushes you back without the card
    goto('GoldenrodCity_RadioTower_3F', 29, 7, 'UP')
    hold(UP, 0.3); time.sleep(1.5); mash_until_idle()
    check('tower_3f_card_reader_blocks', pos() == ('GoldenrodCity_RadioTower_3F', 29, 7), str(pos()))
    # fake director on 5F west -> card
    goto('GoldenrodCity_RadioTower_5F', 11, 8, 'DOWN'); talk()
    s = mash_until_idle(timeout=240)
    check('tower_5f_card_key', var(VR) == 4 and count(val('ITEM_RADIO_CARD_KEY')) == 1, 'VAR=%d card=%d' % (var(VR), count(val('ITEM_RADIO_CARD_KEY'))))
    # with the card the reader no longer fires
    goto('GoldenrodCity_RadioTower_3F', 29, 7, 'UP')
    hold(UP, 0.6); time.sleep(1.5)
    check('tower_3f_card_reader_open', pos()[0] != 'GoldenrodCity_RadioTower_3F' or pos()[2] <= 6, str(pos()))
    # Ariana sight battle (28,10) facing up sight 4
    goto('GoldenrodCity_RadioTower_5F', 28, 7, 'DOWN'); hold(DOWN, 0.2)
    wait_battle(30)
    time.sleep(1.5); s = S(); check('tower_5f_ariana_battle', s['battle'] and s['eSp'][0] == 24, 'enemy %s levels %s' % (s['eSp'][:5], s['eLv'][:5]))
    mash_until_idle()
    # Archer then Giovanni then disband (battle species sampled one poll after the battle flag rises, to avoid stale data)
    wait_idle(); command(1)   # refill the Lv100 party's PP: after the Fake Director/Ariana/grunt fights the autopilot's slot-1 move is dry and the Archer battle never ends
    goto('GoldenrodCity_RadioTower_5F', 25, 13, 'UP'); talk()
    seen = []
    t0 = time.time()
    while time.time() - t0 < 1500 and var_safe(VR) != 6:
        s = S()
        if s['battle']:
            time.sleep(1.5); s = S()
            if not seen or seen[-1][0] != s['eSp'][0] or seen[-1][2] != s['eLv'][0] and False: seen.append((s['eSp'][0], list(s['eFirst'][:5]), s['eLv'][0]))
            autopilot(True); time.sleep(0.5); continue
        autopilot(False)
        if quiet(s):
            time.sleep(1.0)
            continue
        tap(A, 0.12)
    log('battles seen', seen)
    check('tower_archer_giovanni_battles', len(seen) >= 2, str(seen))
    check('tower_disbanded_state6', var(VR) == 6, 'VAR=%d' % var(VR))
    check('tower_rockets_hidden', flag(val('FLAG_HIDE_RADIO_TOWER_ROCKETS')) == 1, '')
    goto('GoldenrodCity_RadioTower_5F', 11, 8, 'DOWN'); talk(); time.sleep(1.2)
    w = text_read(); check('tower_real_director', 'DIRECTOR' in w, w)
    mash_until_idle()
    end_game()

def phase_archer():
    boot_game()
    VR = val('VAR_ROCKET_ARC'); setvar(VR, 4)
    goto('GoldenrodCity_RadioTower_5F', 25, 13, 'UP'); talk()
    seen = []; t0 = time.time(); last = 0
    while time.time() - t0 < 1500 and var_safe(VR) != 6:
        s = S()
        if time.time() - last > 20:
            last = time.time(); log('dbg t=%d battle=%d enemy=%s lv=%s ehp?=- pHp=%s script=%s' % (time.time() - t0, s['battle'], s['eSp'][:5], s['eLv'][:5], s['pHp'][:3], script_where()))
        if s['battle']:
            time.sleep(1.5); s = S()
            if not seen or seen[-1][0] != s['eSp'][0]: seen.append((s['eSp'][0], list(s['eLv'][:5])))
            autopilot(True); time.sleep(0.5); continue
        autopilot(False)
        if quiet(s):
            time.sleep(1.0); continue
        tap(A, 0.12)
    log('battles seen', seen)
    check('archer_giovanni_battles', len(seen) >= 2, str(seen))
    check('archer_disbanded_state6', var_safe(VR) == 6, 'VAR=%s' % var_safe(VR))
    end_game()

def phase_final():
    boot_game()
    VR = val('VAR_ROCKET_ARC')
    setvar(VR, 3)
    goto('GoldenrodCity_RadioTower_5F', 28, 7, 'DOWN'); hold(DOWN, 0.2)
    t0 = time.time(); ok = False
    while time.time() - t0 < 40:
        s = S()
        if s['battle'] and s['eSp'][0] == 24: ok = True; break
        if s['battle']: autopilot(False)
        else: tap(A, 0.15)
        time.sleep(0.3)
    s = S(); check('tower_5f_ariana_battle', ok, 'enemy %s levels %s' % (s['eSp'][:5], s['eLv'][:5]))
    mash_until_idle(timeout=400)
    goto('GoldenrodCity_RadioTower_1F', 10, 7, 'RIGHT')
    t0 = time.time()
    while time.time() - t0 < 25 and not S()['battle']:
        if S()['idle']: hold(RIGHT, 0.3)
        else: tap(A, 0.15)
        time.sleep(0.3)
    time.sleep(2.5); s = S(); check('tower_1f_grunt_sight', s['battle'], 'pos %s enemy %s levels %s' % (pos(), s['eSp'][:3], s['eLv'][:3]))
    mash_until_idle(timeout=400)
    # after the disbanding: rockets hidden, real director in the west office
    setvar(VR, 6)
    goto('GoldenrodCity_RadioTower_5F', 11, 8, 'DOWN')
    check('tower_rockets_hidden', flag(val('FLAG_HIDE_RADIO_TOWER_ROCKETS')) == 1 and flag(val('FLAG_HIDE_RADIO_TOWER_DIRECTOR')) == 0, 'hide rockets set, director shown')
    talk(); time.sleep(1.5)
    w = text_read(); check('tower_real_director', 'DIRECTOR' in w, w[:120])
    mash_until_idle()
    end_game()

if __name__ == '__main__':
    ph = sys.argv[1:] or ['azalea', 'lake', 'mahogany', 'whirl', 'tower']
    for p in ph:
        try:
            globals()['phase_' + p]()
        except Exception as e:
            check('phase_%s_crashed' % p, False, repr(e)); end_game()
