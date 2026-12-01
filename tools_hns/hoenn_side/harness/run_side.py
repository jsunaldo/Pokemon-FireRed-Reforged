"""Hoenn side acceptance (private mGBA, port 2348): REED + gate, closed-door blockers, leader/League rematch tier.
Usage: python3 run_side.py [reed gate blockers rematch league]   (test ROM built by make_clone.sh)"""
import sys, time, json, os
H = '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/hside'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ht import *
import jt, atexit
atexit.register(jt.stop)
WHICH = sys.argv[1:] or ['reed', 'gate', 'blockers', 'rematch', 'league']
RES_P = H + '/results.json'
RES = {}
def check(name, ok, detail=''):
    RES[name] = {'ok': bool(ok), 'detail': detail}
    log('%s %s %s' % ('PASS' if ok else 'FAIL', name, detail))
    json.dump(RES, open(RES_P, 'w'), indent=1)
def var(v): command(11, 0, val(v)); return S()['res'][1]
def park(): goto('OldaleTown_PokemonCenter_1F', 7, 5)
def run_battle(timeout=1500):
    keys_on(); t0 = time.time(); lv = None; seen = False
    while time.time() - t0 < timeout:
        s = S()
        if s['battle'] and not seen:
            seen = True; lv = [l for l in s['eFirst'] if l]
        if seen and not s['battle'] and s['idle']:
            keys_off(); return lv
        tap(A, 0.15)
    keys_off(); return lv
def mash_idle(timeout=90, key=A):
    t0 = time.time()
    while time.time() - t0 < timeout:
        s = S()
        if s['idle'] and not s['battle'] and not s['script']: return True
        tap(key, 0.15)
    return False
def wait_flag(f, timeout=60):
    """the post-battle script resumes a few frames after the field first reports idle: poll (A advances the defeat text)"""
    t0 = time.time()
    while time.time() - t0 < timeout:
        if flag(f): return True
        tap(A, 0.3)
    return False
def where(): s = S(); return mname(s), (s['x'], s['y'])
def league_flags(on):
    for f in ('FLAG_SYS_GAME_CLEAR', 'FLAG_E4_ROUND2_CLEARED', 'FLAG_HOENN_LEAGUE_CLEARED', 'FLAG_E4_TIER3_CLEARED'):
        (setflag if on else clrflag)(f)
    if not on: clrflag('FLAG_HOENN_LEAGUE_CLEARED')

pid = jt.start(2348); log('mGBA pid', pid)
boot(); command(1); time.sleep(1)
set_badges(8)
for f in ('FLAG_SYS_GAME_CLEAR', 'FLAG_E4_ROUND2_CLEARED'): setflag(f)

if 'reed' in WHICH:
    clrflag('FLAG_RANGER_STAMP_HOENN'); clrflag('FLAG_HOENN_LEAGUE_CLEARED'); clrflag('FLAG_E4_TIER3_CLEARED')
    command(14, val('TRAINER_WARDEN_REED'))
    park(); goto('Route121_SafariZoneEntrance', 16, 6, 'UP'); tap(A, 0.3); mash_idle(60)
    check('REED before the League: no battle, no stamp', not flag('FLAG_RANGER_STAMP_HOENN') and where()[0] == 'Route121_SafariZoneEntrance', str(where()))
    setflag('FLAG_HOENN_LEAGUE_CLEARED'); setflag('FLAG_E4_TIER3_CLEARED')
    park(); goto('Route121_SafariZoneEntrance', 16, 6, 'UP'); tap(A, 0.3)
    lv = run_battle()
    check('REED battle: team of 6, ace at the cap (100), gaps kept', lv == [95, 96, 96, 97, 98, 100], str(lv))
    check('REED win sets FLAG_RANGER_STAMP_HOENN', wait_flag('FLAG_RANGER_STAMP_HOENN'), '')
    mash_idle(60)

if 'gate' in WHICH:
    setflag('FLAG_RANGER_STAMP_HOENN')
    command(1)
    def choose(down):
        """walk onto the counter trigger (8,4) from (8,5), mash the greeting, answer the mode prompt"""
        park(); goto('Route121_SafariZoneEntrance', 8, 5, 'UP')
        tap(UP, 0.4)
        t0 = time.time()
        while time.time() - t0 < 40 and 'RANGER PASS' not in sv4(): tap(A, 0.25)
        time.sleep(1.5)
        if down: tap(DOWN, 0.3)
        tap(A, 0.4)
    # FREE ROAM
    choose(True)
    t0 = time.time()
    while time.time() - t0 < 60 and where()[0] != 'SafariZone_South': tap(A, 0.3)
    mash_idle(30)
    check('Free Roam enters the Hoenn Safari (SafariZone_South)', where()[0] == 'SafariZone_South', str(where()))
    check('Free Roam: VAR_SAFARI_WHICH=4, safari-mode flag clear', var('VAR_SAFARI_WHICH') == 4 and not flag('FLAG_SYS_SAFARI_MODE'), 'which=%d' % var('VAR_SAFARI_WHICH'))
    goto('SafariZone_South', 32, 34, 'UP'); tap(UP, 0.4); mash_idle(40)
    check('Free Roam return through the door: back at the gate, state cleared', where()[0] == 'Route121_SafariZoneEntrance' and var('VAR_SAFARI_WHICH') == 0, str(where()))
    # SAFARI GAME (pays 500)
    m0 = S()['money']
    choose(False)
    t0 = time.time()
    while time.time() - t0 < 80 and where()[0] != 'SafariZone_South': tap(A, 0.3)
    mash_idle(30)
    check('Safari Game: 500 paid, safari mode on, VAR_SAFARI_WHICH=3', where()[0] == 'SafariZone_South' and flag('FLAG_SYS_SAFARI_MODE') and var('VAR_SAFARI_WHICH') == 3 and S()['money'] == m0 - 500, 'money %d -> %d' % (m0, S()['money']))
    goto('SafariZone_South', 32, 34, 'UP'); tap(UP, 0.4)
    t0 = time.time()
    while time.time() - t0 < 30 and 'leave the' not in sv4(): tap(B, 0.3)
    tap(A, 0.4); mash_idle(60)
    check('Safari Game early exit: back at the gate, safari mode off', where()[0] == 'Route121_SafariZoneEntrance' and not flag('FLAG_SYS_SAFARI_MODE') and var('VAR_SAFARI_WHICH') == 0, str(where()))

if 'blockers' in WHICH:
    for mp, tile, key, label in (('Route111', (29, 88), UP, 'Desert Ruins (coord trigger)'), ('Route105', (9, 21), UP, 'Island Cave (coord trigger)'),
                                 ('Route120', (7, 56), UP, 'Ancient Tomb (coord trigger)')):
        park(); goto(mp, tile[0], tile[1], 'UP'); tap(key, 0.4)
        t0 = time.time(); seen = None
        while time.time() - t0 < 12:
            t = sv4()
            if t and ('sealed' in t or 'hatch' in t or 'slab' in t or 'stone' in t or 'Sand' in t): seen = t
            if S()['script'] == 0 and seen: break
            tap(A, 0.3)
        mash_idle(30); mp2, pos = where()
        check('blocker %s: message shown, still on %s, pushed back to %s' % (label, mp, tile), seen is not None and mp2 == mp and pos == tile, 'now %s %s msg=%r' % (mp2, pos, (seen or '')[:40]))
    park(); goto('FallarborTown', 8, 8, 'UP'); tap(A, 0.4)
    t = sv4(); mash_idle(20)
    check('blocker Battle Tent door sign (A at the door tile)', 'RENOVATION' in t and where()[0] == 'FallarborTown', repr(t[:50]))
    tap(UP, 0.5); mash_idle(10)
    check('blocker Battle Tent: walking into the door does nothing', where() == ('FallarborTown', (8, 8)), str(where()))

if 'rematch' in WHICH:
    for f in ('FLAG_SYS_GAME_CLEAR', 'FLAG_E4_ROUND2_CLEARED'): setflag(f)
    set_badges(8)
    for f in ('FLAG_HOENN_GOT_TM_RAIN', 'FLAG_HOENN_GOT_TM_STONE'): setflag(f)
    command(18, val('TRAINER_HLEADER_WALLACE')); command(18, val('TRAINER_HLEADER_ROXANNE')); command(18, val('TRAINER_HG_JUAN'))
    clrflag('FLAG_HOENN_LEAGUE_CLEARED'); clrflag('FLAG_E4_TIER3_CLEARED'); clrflag('FLAG_TIER_HOENN_8_G123')
    park(); command(1); goto('SootopolisCity_Gym_1F', 8, 3, 'UP'); tap(A, 0.3); mash_idle(40)
    check('rematch not offered before the League is cleared', not flag('FLAG_TIER_HOENN_8_G123') and where()[0] == 'SootopolisCity_Gym_1F', '')
    setflag('FLAG_HOENN_LEAGUE_CLEARED'); setflag('FLAG_E4_TIER3_CLEARED'); command(14, val('TRAINER_HREMATCH_WALLACE'))
    park(); command(1); goto('SootopolisCity_Gym_1F', 8, 3, 'UP'); tap(A, 0.3)
    lv = run_battle()
    check('Wallace rematch tier: ace at cap 100, EL gaps kept (99 97 98 98 98 100)', lv == [99, 97, 98, 98, 98, 100], str(lv))
    check('Wallace rematch win sets FLAG_TIER_HOENN_8_G123 (2 pips)', wait_flag('FLAG_TIER_HOENN_8_G123'), '')
    mash_idle(40)
    command(14, val('TRAINER_HREMATCH_ROXANNE')); park(); command(1); goto('RustboroCity_Gym', 5, 3, 'UP'); tap(A, 0.3)
    lv = run_battle(); ok = wait_flag('FLAG_TIER_HOENN_1_G123'); mash_idle(40)
    check('Roxanne rematch tier: all six at 100, win sets the pip flag', lv == [100] * 6 and ok, str(lv))

if 'league' in WHICH:
    for f in ('FLAG_SYS_GAME_CLEAR', 'FLAG_E4_ROUND2_CLEARED', 'FLAG_HOENN_LEAGUE_CLEARED', 'FLAG_E4_TIER3_CLEARED'): setflag(f)
    for room, key, ace in (('EverGrandeCity_SidneysRoom', 'SIDNEY', 96), ('EverGrandeCity_DrakesRoom', 'DRAKE', 99)):
        command(10, val('VAR_HLEAGUE_STATE'), 1); clrflag('FLAG_HLEAGUE_' + key); command(14, val('TRAINER_HLEAGUE_' + key)); command(1)
        park(); goto(room, 6, 6, 'UP'); lv = run_battle(); mash_idle(60)
        check('League rematch tier %s: ace %d (cap - n)' % (key, ace), bool(lv) and max(lv) == ace, str(lv))
    clrflag('FLAG_HOENN_LEAGUE_CLEARED'); clrflag('FLAG_E4_TIER3_CLEARED')
    command(10, val('VAR_HLEAGUE_STATE'), 1); clrflag('FLAG_HLEAGUE_SIDNEY'); command(14, val('TRAINER_HLEAGUE_SIDNEY')); command(1)
    park(); goto('EverGrandeCity_SidneysRoom', 6, 6, 'UP'); lv = run_battle(); mash_idle(60)
    check('League first run unchanged: Sidney ace 89', bool(lv) and max(lv) == 89, str(lv))
log('done', json.dumps({k: v['ok'] for k, v in RES.items()}))
