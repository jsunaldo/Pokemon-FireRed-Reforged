"""Jirachi Wish Maker acceptance (private mGBA, port 2353): gate, Cozmo, Verdanturf, BUTLER at the cap, JIRACHI Lv 70 (flee + win), Memorial Pillar.
Usage: python3 run_jirachi.py   (test ROM built by make_clone.sh)"""
import sys, time, json, os
H = '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/jirh'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ht import *
import jt, atexit
atexit.register(jt.stop)
RES = {}
def chk(name, ok, detail=''):
    RES[name] = {'ok': bool(ok), 'detail': detail}
    log('%s %s %s' % ('PASS' if ok else 'FAIL', name, detail))
    json.dump(RES, open(H + '/results.json', 'w'), indent=1)
def var(v): command(11, 0, val(v)); return S()['res'][1]
def setvar(v, n): command(10, val(v), n)
def mash_idle(timeout=90, key=A):
    t0 = time.time()
    while time.time() - t0 < timeout:
        s = S()
        if s['idle'] and not s['battle'] and not s['script']: return True
        tap(key, 0.15)
    return False
def run_battle(timeout=1500):
    keys_on(); t0 = time.time(); seen = False; lv = None
    while time.time() - t0 < timeout:
        s = S()
        if s['battle'] and not seen:
            seen = True; lv = ([l for l in s['eFirst'] if l], [x for x in s['eSp'] if x])
        if seen and not s['battle'] and s['idle']:
            keys_off(); return lv
        tap(A, 0.15)
    keys_off(); return lv
def talk(map_, x, y, face):
    goto(map_, x, y, face); tap(A, 0.3)

pid = jt.start(2353); log('mGBA pid', pid)
boot(); command(1); time.sleep(1)
set_badges(8)
for f in ('FLAG_SYS_GAME_CLEAR', 'FLAG_E4_ROUND2_CLEARED', 'FLAG_E4_TIER3_CLEARED'): setflag(f)
clrflag('FLAG_HOENN_LEAGUE_CLEARED'); setvar('VAR_JIRACHI_STAGE', 0)
command(14, val('TRAINER_BUTLER'))
cap = hoenn_info()['cap']; log('progress cap', cap)

FAST = 'fast' in sys.argv[1:]   # skip to stage 3 (stops 1-3 take ~8 minutes, mostly the BUTLER battle)
if FAST:
    setflag('FLAG_HOENN_LEAGUE_CLEARED'); setvar('VAR_JIRACHI_STAGE', 3)
else:
    # --- gate: Cozmo hidden before the League
    goto('FallarborTown_CozmosHouse', 4, 7)
    chk('gate: Cozmo hidden before the Hoenn League', (6, 4) not in live_objs(), str(sorted(live_objs())))
    setflag('FLAG_HOENN_LEAGUE_CLEARED')
    goto('LavaridgeTown', 12, 12)
    chk('gate: Butler/fan hidden at stage 0', (12, 10) not in live_objs() and (10, 10) not in live_objs(), str(sorted(live_objs())))
    goto('VerdanturfTown', 12, 12)
    chk('gate: stagehand hidden at stage 0', (12, 9) not in live_objs(), str(sorted(live_objs())))
    goto('Route114', 9, 68)
    chk('gate: Jirachi hidden at stage 0', (10, 65) not in live_objs(), str(sorted(live_objs())))

    # --- stop 1: Cozmo
    goto('FallarborTown_CozmosHouse', 4, 7)
    chk('Cozmo visible after the League', (6, 4) in live_objs(), str(sorted(live_objs())))
    talk('FallarborTown_CozmosHouse', 6, 5, 'UP'); mash_idle(60)
    chk('Cozmo tip sets stage 1', var('VAR_JIRACHI_STAGE') == 1, str(var('VAR_JIRACHI_STAGE')))

    # --- stop 2: Verdanturf stagehand
    goto('VerdanturfTown', 12, 12)
    chk('stagehand visible at stage 1', (12, 9) in live_objs(), str(sorted(live_objs())))
    talk('VerdanturfTown', 12, 10, 'UP'); mash_idle(60)
    chk('stagehand sets stage 2', var('VAR_JIRACHI_STAGE') == 2, str(var('VAR_JIRACHI_STAGE')))

    # --- stop 3: BUTLER at Lavaridge
    goto('LavaridgeTown', 12, 12)
    chk('Butler + fan visible at stage 2', (12, 10) in live_objs() and (10, 10) in live_objs(), str(sorted(live_objs())))
    goto('LavaridgeTown', 12, 11, 'UP'); tap(A, 0.3)
    lv = run_battle()
    exp = [cap - 4, cap - 3, cap - 3, cap - 2, cap - 2, cap]
    chk('BUTLER battle: 6 mons, Claydol ace at the cap, gaps kept', lv and lv[0] == exp, 'levels %s species %s expected %s' % (lv and lv[0], lv and lv[1], exp))
    mash_idle(90)
    t0 = time.time()
    while var('VAR_JIRACHI_STAGE') != 3 and time.time() - t0 < 90: tap(A, 0.3)
    chk('BUTLER win sets stage 3 and the show leaves', var('VAR_JIRACHI_STAGE') == 3 and (12, 10) not in live_objs(), str(sorted(live_objs())))
    mash_idle(60)
    goto('LavaridgeTown', 12, 12)
    chk('Butler stays gone after re-entry', (12, 10) not in live_objs() and (10, 10) not in live_objs(), '')

    # --- Cozmo after the hatch
    talk('FallarborTown_CozmosHouse', 6, 5, 'UP'); mash_idle(60)
    chk('Cozmo stage-3 line runs', var('VAR_JIRACHI_STAGE') == 3, '')

# --- stop 4: JIRACHI
goto('Route114', 9, 68)
chk('Jirachi visible at stage 3', (10, 65) in live_objs(), str(sorted(live_objs())))
# flee first
goto('Route114', 10, 66, 'UP'); tap(A, 0.3)
keys_off(); t0 = time.time(); seen = False
while time.time() - t0 < 120:
    s = S()
    if s['battle']:
        seen = True; break
    tap(A, 0.15)
lvj = [l for l in S()['eFirst'] if l]; spj = [x for x in S()['eSp'] if x]
chk('Jirachi battle: Lv 70 Jirachi', seen and lvj == [70] and spj == [val('SPECIES_JIRACHI')], '%s %s' % (lvj, spj))
def btxt():
    out = ''
    for c in peek(sym('gDisplayedStringBattle'), 120):
        if c == 0xFF: break
        out += jt._CM.get(c, '?')
    return out
t0 = time.time(); outc = None
while S()['battle'] and time.time() - t0 < 150:
    if 'What will' in btxt():
        tap(RIGHT, 0.4); tap(DOWN, 0.4); tap(A, 0.4)
    else:
        tap(A, 0.3)
    outc = peek(sym('gBattleOutcome'), 1)[0]
log('battle outcome byte', outc, '(B_OUTCOME_RAN = 4)')
mash_idle(90)
chk('Fled: outcome RAN, Jirachi stays, stage still 3', outc == 4 and var('VAR_JIRACHI_STAGE') == 3 and (10, 65) in live_objs(), '%s %s' % (var('VAR_JIRACHI_STAGE'), sorted(live_objs())))
# fight to the end
goto('Route114', 10, 66, 'UP'); tap(A, 0.3)
run_battle(); mash_idle(90)
t0 = time.time()
while var('VAR_JIRACHI_STAGE') != 4 and time.time() - t0 < 90: tap(A, 0.3)
chk('Won: stage 4, Jirachi gone', var('VAR_JIRACHI_STAGE') == 4 and (10, 65) not in live_objs(), str(sorted(live_objs())))
mash_idle(60)
goto('Route114', 9, 68)
chk('Jirachi stays gone after re-entry', (10, 65) not in live_objs(), '')
goto('FiveIsland_MemorialPillar', 12, 44)
chk('Memorial Pillar: no Jirachi object', (12, 42) not in live_objs(), str(sorted(live_objs())))
log('DONE', json.dumps({k: v['ok'] for k, v in RES.items()}))
