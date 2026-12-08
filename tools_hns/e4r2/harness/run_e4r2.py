"""E4 round 2 acceptance run. Evidence -> jt.log / results.json (scratch dir), copied to evidence.log by the caller."""
import sys, time, json, os, re, struct
H = '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/e4r2'
WT = '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-e4r2'
sys.path.insert(0, H)
import jt
from jt import *
from consts import val
os.chdir(WT)
# Ladder numbers come from the game source (beta 49+ ladder: Johto 70+badges+1, Hoenn 85+badges+1), not hard-coded.
import re as _re
_JC = open(WT + '/src/johto_core.c').read()
JOHTO_ACE_BASE = int(_re.search(r'#define JOHTO_ACE_BASE\s+(\d+)', _JC).group(1))
HOENN_ACE_BASE = int(_re.search(r'#define HOENN_ACE_BASE\s+(\d+)', _JC).group(1))
L = json.load(open(WT + '/data/layouts/layouts.json'))['layouts']
RES = {}
def check(name, ok, detail=''):
    RES[name] = {'ok': bool(ok), 'detail': detail}
    log('%s %s %s' % ('PASS' if ok else 'FAIL', name, detail))
    json.dump(RES, open(H + '/results.json', 'w'), indent=1)
FL = lambda n: val(n)
_TS, _TE, _TL = val('TRAINER_FLAGS_START', 'TRAINER_FLAGS_EXT_START', 'TRAINER_FLAGS_LEGACY_COUNT')
def tflag(trainer):
    i = val(trainer); return _TS + i if i < _TL else _TE + i - _TL
def setf(n, on=True): command(4 if on else 5, FL(n) if isinstance(n, str) else n)
def getf(n):
    command(11, FL(n) if isinstance(n, str) else n, 0); return S()['res'][0]
def caps():
    command(16); r = S()['res']; return dict(progress=r[0], cap=r[1], hoenn=r[2], four=r[3])
def stage(kanto=8, johto=0, hoenn=0, clear=True, hard=False, e4r2=False, tier3=False, four=False):
    for i in range(8):
        setf(('FLAG_BADGE0%d_GET' % (i + 1)), i < kanto)
        setf(val('FLAG_BADGE_JOHTO_FIRST') + i, i < johto)
        setf(val('FLAG_BADGE_HOENN_FIRST') + i, i < hoenn)
    setf('FLAG_SYS_GAME_CLEAR', clear); setf('FLAG_HARD_MODE', hard)
    setf('FLAG_E4_ROUND2_CLEARED', e4r2); setf('FLAG_E4_TIER3_CLEARED', tier3)
    for t in ('TRAINER_E4R2_WILL', 'TRAINER_E4R2_KOGA', 'TRAINER_E4R2_BRUNO', 'TRAINER_E4R2_KAREN'):
        setf(tflag(t), four)
def goto(name, x, y, face=None):
    g_, n_ = mapid(name)
    try: wait_idle()
    except RuntimeError as e:
        log('goto: not idle before warp (%s); mashing A/B' % e)
        for _ in range(30): tap(A, 0.3); tap(B, 0.3)
        wait_idle()
    command(2, g_, n_, x, y)
    t0 = time.time()
    while time.time() - t0 < 40:
        s = S()
        if s['magic'] == 0x4A545354 and s['group'] == g_ and s['num'] == n_ and s['idle'] and (s['x'], s['y']) == (x, y): break
        time.sleep(0.4)
    try: s = wait_idle()
    except RuntimeError as e:
        log('goto: not idle after arrival (%s) text=%r; mashing A/B' % (e, sv4()[:80]))
        for _ in range(25): tap(A, 0.3)
        s = wait_idle(timeout=30)
    if face: command(3, FACE[face])
    time.sleep(0.3); return s
def objs(mapname):
    return json.load(open(WT + '/data/maps/%s/map.json' % mapname))['object_events']
def fight_npc(mapname, x, y, face='UP', trainer=None, mashes=40):
    """Stand at (x,y) facing `face`, talk, mash A (YESNO default = YES) until a battle starts; return enemy species/levels at battle start."""
    if trainer: setf(tflag(trainer), False)
    goto(mapname, x, y, face)
    s = S(); log('fight_npc', mapname, 'at', s['x'], s['y'], 'facing', s['facing'], 'idle', s['idle'])
    tap(A, 0.3)
    t0 = time.time(); n = 0
    while time.time() - t0 < 60 and not S()['battle']:
        tap(A, 0.3); n += 1
    s = S(); log('fight_npc taps', n, 'battle', s['battle'], 'idle', s['idle'], 'script', s['script'], repr(sv4()[:40]))
    if not s['battle']:
        return None
    time.sleep(1.0); s = S()
    sp = [v for v in s['eSp'] if v]; lv = [s['eFirst'][i] for i in range(len(sp))]
    return sp, lv
def finish_battle(timeout=240):
    autopilot(True)
    t0 = time.time()
    while time.time() - t0 < timeout:
        s = S()
        if not s['battle'] and time.time() - t0 > 3: break
        time.sleep(0.5)
    autopilot(False)
    t0 = time.time()
    while time.time() - t0 < 90:
        s = S()
        if s['idle'] and not s['battle']: return s
        tap(A, 0.2)
    return S()
def peak(r): return max(r[1]) if r else None
