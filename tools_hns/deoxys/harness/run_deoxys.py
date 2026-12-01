"""Johto legendaries acceptance run (Ho-Oh, Lugia, wings, GS Ball, Kurt, Celebi shrine). Evidence -> jt.log, results.json"""
import sys, time, json, os
H = '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/deoxys_h'
WT = '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-deoxys'
sys.path.insert(0, H)
import jt
from jt import *
from consts import val
os.chdir(WT)
RES = {}
def check(name, ok, detail=''):
    RES[name] = {'ok': bool(ok), 'detail': detail}
    log('%s %s %s' % ('PASS' if ok else 'FAIL', name, detail))
    json.dump(RES, open(H + '/results.json', 'w'), indent=1)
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
def talk(stop_on_battle=False, timeout=90):
    """Press A to start a conversation, then tap A only while a script is running (never when idle, or A would re-trigger the NPC)."""
    tap(A, 0.2); t0 = time.time(); seen = False; idle_n = 0
    while time.time() - t0 < timeout:
        s = S()
        if s['battle']: return s
        if not s['idle']:
            seen = True; idle_n = 0
            tap(A, 0.15); continue
        idle_n += 1
        if idle_n >= 6 and (seen or time.time() - t0 > 3): return s
        time.sleep(0.15)
    s = S(); raise RuntimeError('talk timeout: %s' % ({k: s[k] for k in ('idle', 'script', 'battle', 'x', 'y', 'facing')},))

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
    """Select RUN (bottom right of the fight menu) until the field is idle again (A also advances the 'flew away' text)."""
    t0 = time.time(); ok = 0; time.sleep(3)
    while time.time() - t0 < 120:
        s = S()
        if s['idle'] and not s['battle']:
            ok += 1
            if ok >= 4: break
            time.sleep(0.4); continue
        ok = 0
        tap(DOWN, 0.15); tap(RIGHT, 0.15); tap(A, 0.5); time.sleep(0.5)
    log('run_away finished after %.0fs: idle=%s battle=%s' % (time.time() - t0, S()['idle'], S()['battle']))
    return S()

import subprocess, re
from jt import sym
sys.path.insert(0, WT + '/tools_hns')
import shot as SHOT
SHOTS = H + '/shots'; os.makedirs(SHOTS, exist_ok=True)
class _L: pass
def snap(name):
    SHOT.GPUBUF = int(re.search(r'^ \.bss\s+(0x[0-9a-f]+)\s+0x[0-9a-f]+ src/gpu_regs\.o$', jt.MAPTXT, re.M).group(1), 16)
    l = _L(); l.g = jt.g; p = SHOTS + '/' + name + '.png'
    SHOT.render(l, p); log('shot', p); return p

def where():
    s = S(); return mapname(s['group'], s['num']), s['x'], s['y']

def body():
    # A. gate closed: the scientist only explains
    setflag('FLAG_DEOXYS_GATE', False); setflag('FLAG_SPACE_SEEN_LAUNCH_INTRO', False)
    goto('MossdeepCity_SpaceCenter_1F', 7, 3, 'UP')
    talk()
    m = where()
    check('gate_closed_no_launch', m[0] == 'MossdeepCity_SpaceCenter_1F', 'after talk: %s' % (m,))
    # B. gate open: intro, YES, launch
    setflag('FLAG_DEOXYS_GATE', True)
    goto('MossdeepCity_SpaceCenter_1F', 7, 3, 'UP')
    tap(A, 0.3); t0 = time.time()
    while time.time() - t0 < 90:
        s = S()
        if mapname(s['group'], s['num']) == 'SpaceAsteroid' and s['idle']: break
        tap(A, 0.25)
    m = where()
    snap('asteroid_arrival')
    check('launch_reaches_asteroid', m == ('SpaceAsteroid', 27, 31), 'at %s' % (m,))
    check('intro_flag_set', flag('FLAG_SPACE_SEEN_LAUNCH_INTRO') == 1)
    time.sleep(1.0)
    # C. Deoxys: flee leaves it
    goto('SpaceAsteroid', 12, 12, 'UP'); time.sleep(0.5); snap('summit_approach')
    goto('SpaceAsteroid', 12, 10, 'UP')
    tap(A, 0.2)
    s = to_battle()
    time.sleep(2.0); snap('deoxys_battle')
    check('deoxys_species_level', s['eSp'][0] == val('SPECIES_DEOXYS') and s['eFirst'][0] == 80, 'species %d level %d' % (s['eSp'][0], s['eFirst'][0]))
    run_away()
    check('flee_leaves_deoxys', flag('FLAG_SPACE_FOUGHT_DEOXYS') == 0 and flag('FLAG_SPACE_HIDE_DEOXYS') == 0)
    # D. win: gone for good
    goto('SpaceAsteroid', 12, 10, 'UP')
    tap(A, 0.2); s = to_battle(); win_battle()
    check('win_sets_fought', flag('FLAG_SPACE_FOUGHT_DEOXYS') == 1)
    goto('MossdeepCity_SpaceCenter_1F', 7, 3); goto('SpaceAsteroid', 12, 10, 'UP')
    check('gone_after_win', flag('FLAG_SPACE_HIDE_DEOXYS') == 1)
    # E. capsule returns
    goto('SpaceAsteroid', 27, 31, 'UP')
    tap(A, 0.3); t0 = time.time()
    while time.time() - t0 < 60:
        s = S()
        if mapname(s['group'], s['num']) == 'MossdeepCity_SpaceCenter_1F' and s['idle']: break
        tap(A, 0.25)
    m = where()
    check('capsule_returns', m == ('MossdeepCity_SpaceCenter_1F', 7, 3), 'at %s' % (m,))
    # F. blocker part of the hull also returns (talk from the side)
    goto('SpaceAsteroid', 25, 30, 'RIGHT')
    tap(A, 0.3); t0 = time.time()
    while time.time() - t0 < 60:
        s = S()
        if mapname(s['group'], s['num']) == 'MossdeepCity_SpaceCenter_1F' and s['idle']: break
        tap(A, 0.25)
    check('capsule_hull_returns', where()[0] == 'MossdeepCity_SpaceCenter_1F', 'at %s' % (where(),))
    # G. tickets: Hall of Fame gives nothing / ferry refuses (checked via flags + script result)
    give('ITEM_AURORA_TICKET', True); give('ITEM_MYSTIC_TICKET', True)
    setflag('FLAG_ENABLE_SHIP_BIRTH_ISLAND', True); setflag('FLAG_ENABLE_SHIP_NAVEL_ROCK', True)
    for scr in ('VermilionCity_EventScript_CheckHasAuroraTicket', 'VermilionCity_EventScript_CheckHasMysticTicket'):
        a = sym(scr); setvar('VAR_RESULT', 7); command(13, a & 0xFFFF, a >> 16); time.sleep(1.0)
        check('ticket_refused_' + scr.split('_')[-1], var('VAR_RESULT') == 0, 'VAR_RESULT=%d' % var('VAR_RESULT'))
    # back on the asteroid for the screenshot
    setflag('FLAG_SPACE_HIDE_DEOXYS', False); setflag('FLAG_SPACE_FOUGHT_DEOXYS', False)
    goto('SpaceAsteroid', 12, 13, 'UP'); time.sleep(0.8); snap('deoxys_in_view')
    goto('SpaceAsteroid', 18, 18, 'LEFT'); time.sleep(0.8); snap('top_band')
    goto('SpaceAsteroid', 22, 31, 'RIGHT'); time.sleep(0.8); snap('capsule_dock')

if __name__ == '__main__':
    jt.start(); log('booting...'); boot(); command(1)
    try:
        body()
        log('ready for screenshot'); open(H + '/READY', 'w').write('1')
        t0 = time.time()
        while time.time() - t0 < float(os.environ.get('HOLD', '0')) and not os.path.exists(H + '/DONE'): time.sleep(1)
    finally: jt.stop()
    bad = [k for k, v in RES.items() if not v['ok']]
    log('DONE %d checks, %d failed %s' % (len(RES), len(bad), bad))
