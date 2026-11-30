"""Johto legendaries event run (wings, GS Ball, Kurt, Celebi shrine). Evidence -> jt.log, results_events.json"""
import sys, time, json, os
H = '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/legends'
WT = '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-legends'
sys.path.insert(0, H)
import jt
from jt import *
from consts import val
os.chdir(WT)
RES = {}
def check(name, ok, detail=''):
    RES[name] = {'ok': bool(ok), 'detail': detail}
    log('%s %s %s' % ('PASS' if ok else 'FAIL', name, detail))
    json.dump(RES, open(H + '/results_events.json', 'w'), indent=1)
def flag(n):
    command(11, val(n), 0); return S()['res'][0]
def var(n):
    command(11, 0, val(n)); return S()['res'][1]
def setflag(n, on=True): command(4 if on else 5, val(n))
def setvar(n, v): command(10, val(n), v)
def give(item, on=True): command(12, val(item), 1, 1 if on else 0)
def count(item):
    poke(GJT + 112, val(item).to_bytes(2, 'little')); time.sleep(0.4); return S()['item']
def goto(name, x, y, face=None):
    g_, n_ = mapid(name)
    wait_idle(); command(2, g_, n_, x, y)
    t0 = time.time()
    while time.time() - t0 < 40:
        s = S()
        if s['magic'] == 0x4A545354 and s['group'] == g_ and s['num'] == n_ and s['idle'] and (s['x'], s['y']) == (x, y): break
        time.sleep(0.4)
    s = wait_idle()
    if face: command(3, FACE[face])
    time.sleep(0.3); return s
def talk(stop_on_battle=False, timeout=60):
    """Tap A until the script finishes (idle) or a battle starts."""
    tap(A, 0.2); t0 = time.time()
    while time.time() - t0 < timeout:
        s = S()
        if s['battle']: return s
        if s['idle']:
            time.sleep(0.5); s = S()
            if s['idle'] and not s['battle']: return s
        tap(A, 0.15)
    raise RuntimeError('talk timeout %s' % (script_where(),))
def to_battle(timeout=60):
    t0 = time.time()
    while time.time() - t0 < timeout:
        s = S()
        if s['battle']:
            time.sleep(1.0); return S()
        tap(A, 0.2)
    raise RuntimeError('no battle %s' % (script_where(),))
def win_battle():
    autopilot(True); t0 = time.time()
    while time.time() - t0 < 150:
        s = S()
        if s['magic'] == 0x4A545354 and s['idle'] and not s['battle']: break
        time.sleep(0.5)
    autopilot(False)
    for _ in range(4): tap(B, 0.2)
    wait_idle(timeout=90)
def run_away():
    """Select RUN (bottom right of the fight menu) until the battle ends."""
    t0 = time.time(); time.sleep(4)
    while time.time() - t0 < 90 and S()['battle']:
        tap(DOWN, 0.15); tap(RIGHT, 0.15); tap(A, 0.4); time.sleep(0.6)
    for _ in range(6): tap(B, 0.2)
    return wait_idle(timeout=90)


GATE = 'FLAG_LEGENDS_JOHTO_LEAGUE_CLEARED'
def giver(label, map_, spot, face, item, got_flag):
    log('=== %s' % label)
    setflag(GATE, False); setflag(got_flag, False); give(item, False)
    goto(map_, *spot, face); talk()
    check(label + '_nothing_before_gate', count(item) == 0 and flag(got_flag) == 0, 'item count %d, got flag %d' % (count(item), flag(got_flag)))
    setflag(GATE, True)
    goto(map_, *spot, face); talk()
    check(label + '_given_after_gate', count(item) == 1 and flag(got_flag) == 1, 'item count %d, got flag %d' % (count(item), flag(got_flag)))
    goto(map_, *spot, face); talk()
    check(label + '_only_once', count(item) == 1, 'item count %d after a second talk' % count(item))

def main():
    jt.start(); log('booting...'); boot()
    command(1)
    try:
        giver('rainbow_wing', 'TinTower_1F', (8, 15), 'LEFT', 'ITEM_RAINBOW_WING', 'FLAG_LEGENDS_GOT_RAINBOW_WING')
        giver('silver_wing', 'PewterCity', (27, 21), 'UP', 'ITEM_SILVER_WING', 'FLAG_LEGENDS_GOT_SILVER_WING')
        setvar('VAR_LEGENDS_GS_STATE', 0)
        giver('gs_ball', 'GoldenrodCity_PokemonCenter', (12, 5), 'UP', 'ITEM_GS_BALL', 'FLAG_LEGENDS_GOT_GS_BALL')
        check('gs_ball_state_1', var('VAR_LEGENDS_GS_STATE') == 1, 'state %d' % var('VAR_LEGENDS_GS_STATE'))
        # Kurt: state 1 + ball -> studies it, returns it, state 2
        goto('AzaleaTown_KurtsHouse', 4, 4, 'UP'); talk()
        check('kurt_advances', var('VAR_LEGENDS_GS_STATE') == 2 and count('ITEM_GS_BALL') == 1, 'state %d, ball count %d' % (var('VAR_LEGENDS_GS_STATE'), count('ITEM_GS_BALL')))
        goto('AzaleaTown_KurtsHouse', 4, 4, 'UP'); talk()
        check('kurt_reminder_keeps_state', var('VAR_LEGENDS_GS_STATE') == 2, 'state %d' % var('VAR_LEGENDS_GS_STATE'))
        # shrine without the event: plain text, no battle
        setvar('VAR_LEGENDS_GS_STATE', 0); setflag('FLAG_LEGENDS_CELEBI_DONE', False)
        goto('IlexForest', 32, 37, 'UP'); s = talk()
        check('shrine_plain_before_event', not s['battle'] and var('VAR_LEGENDS_GS_STATE') == 0, 'battle=%s' % s['battle'])
        # shrine live: ball -> Celebi battle Lv40; flee leaves state 2, win finishes
        setvar('VAR_LEGENDS_GS_STATE', 2)
        goto('IlexForest', 32, 37, 'UP'); tap(A, 0.2)
        s = to_battle()
        check('celebi_battle_species_level', s['eSp'][0] == val('SPECIES_CELEBI') and s['eFirst'][0] == 40, 'species %d level %d' % (s['eSp'][0], s['eFirst'][0]))
        run_away()
        check('celebi_flee_retry_allowed', var('VAR_LEGENDS_GS_STATE') == 2 and flag('FLAG_LEGENDS_CELEBI_DONE') == 0, 'state %d done %d' % (var('VAR_LEGENDS_GS_STATE'), flag('FLAG_LEGENDS_CELEBI_DONE')))
        goto('IlexForest', 32, 37, 'UP'); tap(A, 0.2)
        s = to_battle(); win_battle()
        check('celebi_done_after_win', var('VAR_LEGENDS_GS_STATE') == 3 and flag('FLAG_LEGENDS_CELEBI_DONE') == 1, 'state %d done %d' % (var('VAR_LEGENDS_GS_STATE'), flag('FLAG_LEGENDS_CELEBI_DONE')))
        goto('IlexForest', 32, 37, 'UP'); s = talk()
        check('shrine_plain_after_event', not s['battle'], 'battle=%s' % s['battle'])
        goto('AzaleaTown_KurtsHouse', 4, 4, 'UP'); talk()
        check('kurt_normal_after_event', var('VAR_LEGENDS_GS_STATE') == 3, 'state %d' % var('VAR_LEGENDS_GS_STATE'))
    finally:
        jt.stop()
    bad = [k for k, v in RES.items() if not v['ok']]
    log('DONE %d checks, %d failed %s' % (len(RES), len(bad), bad))
main()
