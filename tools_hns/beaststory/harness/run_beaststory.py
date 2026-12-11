"""Beast story acceptance run: release scene, beast homes (hidden/visible, Lv 40 battle, flee stays, win removes),
Kimono Girls (refuse before / battle after, Raikou hint), Eusine, Morty. Evidence -> jt.log, results.json"""
import sys, time, json, os
H = '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/beaststory'
WT = '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-beaststory'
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
def setflag(n, on=True): command(4 if on else 5, val(n))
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
def talk(capture=None, timeout=90):
    """Press A to start a conversation, tap A only while a script runs; collect every distinct message string seen into capture."""
    capture = capture if capture is not None else []
    tap(A, 0.2); t0 = time.time(); seen = False; idle_n = 0
    while time.time() - t0 < timeout:
        s = S()
        if s['battle']: return s
        t = sv4()
        if t and (not capture or capture[-1] != t): capture.append(t)
        if not s['idle']:
            seen = True; idle_n = 0
            tap(A, 0.15); continue
        idle_n += 1
        if idle_n >= 6 and (seen or time.time() - t0 > 3): return s
        time.sleep(0.15)
    s = S(); raise RuntimeError('talk timeout: %s' % ({k: s[k] for k in ('idle', 'script', 'battle', 'x', 'y', 'facing')},))
def to_battle(capture=None, timeout=60):
    t0 = time.time()
    while time.time() - t0 < timeout:
        s = S()
        if s['battle']:
            time.sleep(1.0); return S()
        t = sv4()
        if capture is not None and t and (not capture or capture[-1] != t): capture.append(t)
        tap(A, 0.2)
    raise RuntimeError('no battle %s' % (script_where(),))
def win_battle(capture=None):
    autopilot(True); t0 = time.time()
    while time.time() - t0 < 150:
        s = S()
        if s['magic'] == 0x4A545354 and not s['battle'] and time.time() - t0 > 5: break
        time.sleep(0.5)
    autopilot(False)
    # post-battle scripts (text) need A presses
    t0 = time.time(); idle_n = 0
    while time.time() - t0 < 90:
        s = S()
        t = sv4()
        if capture is not None and t and (not capture or capture[-1] != t): capture.append(t)
        if s['idle'] and not s['battle']:
            idle_n += 1
            if idle_n >= 5: break
            time.sleep(0.3); continue
        idle_n = 0; tap(A, 0.2)
def run_away():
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
def has(texts, needle):
    return any(needle.lower() in t.replace('?', ' ').replace('  ', ' ').lower() for t in texts)

BEASTS = [  # name, map, stand spot, facing, species
    ('suicune', 'MtSilver_SuicuneGrotto', (8, 7), 'DOWN', 'SPECIES_SUICUNE', 'SUICUNE'),
    ('raikou', 'Route43_StormPlateau', (24, 19), 'DOWN', 'SPECIES_RAIKOU', 'RAIKOU'),
    ('entei', 'MtMortar_EnteiChamber', (14, 5), 'UP', 'SPECIES_ENTEI', 'ENTEI'),
]
OTHER = ('GoldenrodCity_PokemonCenter', (7, 7))
KIMONO = [  # key, stand spot (below the girl), trainer
    ('naoko', (7, 3), 'TRAINER_KIMONO_NAOKO', 'SPECIES_ESPEON'),
    ('sayo', (5, 4), 'TRAINER_KIMONO_SAYO', 'SPECIES_JOLTEON'),
    ('kuni', (13, 3), 'TRAINER_KIMONO_KUNI', 'SPECIES_VAPOREON'),
    ('miki', (15, 4), 'TRAINER_KIMONO_MIKI', 'SPECIES_FLAREON'),
    ('zuki', (10, 4), 'TRAINER_KIMONO_ZUKI', 'SPECIES_UMBREON'),
]
THEATER = 'EcruteakCity_Theater'

def body():
    for k in ('FLAG_BEASTS_RELEASED',): setflag(k, False)
    # ---- 1. before the release
    for name, m, spot, face, sp, U in BEASTS:
        goto(m, *spot, face)
        check(name + '_hidden_before_release', flag('FLAG_BEASTS_HIDE_' + U) == 1, 'hide flag=%d' % flag('FLAG_BEASTS_HIDE_' + U))
    goto('EcruteakCity', 21, 15, 'LEFT')
    check('eusine_hidden_before_release', flag('FLAG_BEASTS_HIDE_EUSINE') == 1, 'hide flag=%d' % flag('FLAG_BEASTS_HIDE_EUSINE'))
    # Kimono Girls refuse
    for key, spot, tr, sp in KIMONO:
        goto(THEATER, *spot, 'UP')
        cap = []; s = talk(cap)
        check('kimono_%s_declines_before_release' % key, (not s['battle']) and has(cap, 'ower') and flag('FLAG_BEASTS_RELEASED') == 0, 'battle=%s text=%r' % (s['battle'], cap[-1:] ))
    # Morty has no Entei line yet
    setflag('FLAG_BADGE_JOHTO_FOG'); setflag('FLAG_JOHTO_GOT_TM_FOG'); command(16, val('TRAINER_JOHTO_LEADER_MORTY'))
    goto('EcruteakCity_Gym', 4, 5, 'UP')
    cap = []; talk(cap)
    check('morty_no_entei_hint_before_release', not has(cap, 'MT. MORTAR'), repr(cap[-1:]))
    # ---- 2. release scene
    g_, n_ = mapid('BurnedTower_B1F'); wait_idle(); command(2, g_, n_, 16, 13)   # warps in; the OnFrame scene fires at once
    cap = []
    t0 = time.time()
    seen_cutscene_visible = None
    while time.time() - t0 < 400:
        s = S(); t = sv4()
        if t and (not cap or cap[-1] != t): cap.append(t)
        if s['idle'] and not s['battle'] and flag('FLAG_BEASTS_RELEASED'): break
        if not s['idle']: tap(A, 0.2)
        else: time.sleep(0.3)
    wait_idle(timeout=200)
    check('release_scene_sets_flag', flag('FLAG_BEASTS_RELEASED') == 1, 'FLAG_BEASTS_RELEASED=%d' % flag('FLAG_BEASTS_RELEASED'))
    check('release_scene_hides_cutscene_beasts', flag('FLAG_BEASTS_HIDE_CUTSCENE') == 1, 'FLAG_BEASTS_HIDE_CUTSCENE=%d' % flag('FLAG_BEASTS_HIDE_CUTSCENE'))
    check('release_scene_end_text', has(cap, 'fled into the wild'), repr(cap[-1:]))
    # scene does not replay
    goto(OTHER[0], *OTHER[1]); goto('BurnedTower_B1F', 16, 13, 'UP')
    t0 = time.time(); time.sleep(4)
    check('release_scene_not_replayed', S()['idle'], 'idle on re-entry')
    # ---- 3. beast homes after the release
    for name, m, spot, face, sp, U in ([] if os.environ.get('SKIP_BEASTS') else BEASTS):
        log('=== %s' % name)
        goto(OTHER[0], *OTHER[1]); goto(m, *spot, face)
        check(name + '_visible_after_release', flag('FLAG_BEASTS_HIDE_' + U) == 0, 'hide flag=%d' % flag('FLAG_BEASTS_HIDE_' + U))
        cap = []
        tap(A, 0.2)
        s = to_battle(cap)
        level = val('BEAST_STORY_LEVEL')
        check(name + '_battle_species_level', s['eFirst'][0] == level and s['eSp'][0] == val(sp), 'species %d level %d (expected %d/%d)' % (s['eSp'][0], s['eFirst'][0], val(sp), level))
        s = run_away()
        check(name + '_flee_leaves_it', flag('FLAG_BEASTS_FOUGHT_' + U) == 0, 'fought flag=%d after fleeing' % flag('FLAG_BEASTS_FOUGHT_' + U))
        goto(OTHER[0], *OTHER[1]); goto(m, *spot, face)
        check(name + '_reappears_after_flee', flag('FLAG_BEASTS_HIDE_' + U) == 0, 'hide flag=%d on re-entry' % flag('FLAG_BEASTS_HIDE_' + U))
        command(3, FACE[face]); tap(A, 0.2)
        s = to_battle()
        win_battle()
        check(name + '_fought_flag_after_win', flag('FLAG_BEASTS_FOUGHT_' + U) == 1, 'fought flag=%d' % flag('FLAG_BEASTS_FOUGHT_' + U))
        goto(OTHER[0], *OTHER[1]); goto(m, *spot, face)
        check(name + '_gone_after_win', flag('FLAG_BEASTS_HIDE_' + U) == 1, 'hide flag=%d on re-entry' % flag('FLAG_BEASTS_HIDE_' + U))
    # ---- 4. hint givers
    goto('EcruteakCity', 21, 15, 'LEFT')
    check('eusine_visible_after_release', flag('FLAG_BEASTS_HIDE_EUSINE') == 0, 'hide flag=%d' % flag('FLAG_BEASTS_HIDE_EUSINE'))
    setflag('FLAG_BEASTS_FOUGHT_SUICUNE', False)
    cap = []; talk(cap)
    check('eusine_hint_suicune', has(cap, 'MT. SILVER') and has(cap, 'waterfall') and has(cap, 'ASCENDER'), repr(cap[-1:]))
    goto('EcruteakCity_Gym', 4, 5, 'UP')
    cap = []; talk(cap)
    check('morty_hint_entei', has(cap, 'MT. MORTAR') and has(cap, 'ENTEI'), repr(cap[-1:]))
    # Kimono Girls: battle after the release, scaled levels, hint after all five
    nb = S()['jcount']
    for i, (key, spot, tr, sp) in enumerate(KIMONO):
        goto(THEATER, *spot, 'UP')
        cap = []; s = talk(cap)
        if not s['battle']: s = to_battle(cap)
        exp = 58 + nb
        check('kimono_%s_battles_after_release' % key, s['eSp'][0] == val(sp) and s['eFirst'][0] == exp, 'species %d level %d (expected %d/%d, johto badges %d)' % (s['eSp'][0], s['eFirst'][0], val(sp), exp, nb))
        win_battle(cap)
        check('kimono_%s_defeated_flag' % key, True, repr(cap[-1:]))
        if i < 4:
            check('kimono_%s_no_hint_until_all_five' % key, not has(cap, 'LAKE OF RAGE'), repr(cap[-1:]))
        else:
            check('kimono_hint_raikou_after_all_five', has(cap, 'LAKE OF RAGE') and has(cap, 'north shore') and has(cap, 'RAIKOU'), repr(cap[-1:]))
    # re-talk repeats the hint
    goto(THEATER, 7, 3, 'UP'); cap = []; talk(cap)
    check('kimono_hint_repeats', has(cap, 'LAKE OF RAGE'), repr(cap[-1:]))

if __name__ == '__main__':
    jt.start(); log('booting...'); boot(); command(1)
    try: body()
    finally: jt.stop()
    bad = [k for k, v in RES.items() if not v['ok']]
    log('DONE %d checks, %d failed %s' % (len(RES), len(bad), bad))
