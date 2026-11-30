"""Johto-cast acceptance run: Gold / Silver / Elm fire, ace == GetLevelCap() at 3 cap values, gaps kept, cooldown + repeat.
Evidence -> H/jt.log and H/results.json (copied to evidence.log in the repo)."""
import sys, time, json, os, re
H = '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/cast'
WT = '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-cast'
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
(F_B1, F_HARD, F_CLEAR, F_JO) = val('FLAG_BADGE01_GET', 'FLAG_HARD_MODE', 'FLAG_SYS_GAME_CLEAR', 'FLAG_BADGE_JOHTO_FIRST')
def fl(n): return val(n)
PT = open(WT + '/src/data/trainer_parties_johto_cast.h').read()
def data_levels(party):
    m = re.search(party + r'\[\] = \{(.*?)\n\};', PT, re.S)
    return [int(x) for x in re.findall(r'\.lvl = (\d+)', m.group(1))]
def set_caps(kanto, johto, hard):
    for i in range(8):
        command(4 if i < kanto else 5, F_B1 + i)
        command(4 if i < johto else 5, F_JO + i)
    command(4 if hard else 5, F_HARD)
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
def talk_until(done, timeout=60):
    t0 = time.time()
    while time.time() - t0 < timeout:
        s = S()
        if done(s): return s
        tap(A, 0.25)
    raise RuntimeError('talk timeout')
def finish_battle():
    autopilot(True)
    t0 = time.time()
    while time.time() - t0 < 180:
        s = S()
        if s['magic'] == 0x4A545354 and s['idle'] and not s['battle']: break
        time.sleep(0.5)
    autopilot(False)
    for _ in range(8): tap(B, 0.2)
    wait_idle(timeout=90)
def battle(npc, mapname, pos, face):
    """Warp next to the NPC, talk, mash A to the battle; returns the enemy levels at battle start, or None."""
    goto(mapname, pos[0], pos[1], face)
    command(3, FACE[face]); tap(A, 0.3)
    t0 = time.time(); s = S()
    while not s['battle'] and time.time() - t0 < 60:
        tap(A, 0.3); s = S()
    time.sleep(1.0); s = S()
    if not s['battle']: return None
    lv = [s['eFirst'][i] for i in range(6) if s['eSp'][i]]
    sp = [s['eSp'][i] for i in range(6) if s['eSp'][i]]
    finish_battle()
    return lv, sp
def no_battle_talk(mapname, pos, face):
    wait_idle()   # no warp here: the map's OnTransition would clear the cooldown
    command(3, FACE[face]); tap(A, 0.3)
    t0 = time.time(); seen = False
    while time.time() - t0 < 40:
        s = S()
        if s['battle']: seen = True; break
        if s['idle'] and time.time() - t0 > 3: break
        tap(A, 0.3)
    for _ in range(6): tap(B, 0.2)
    wait_idle()
    return not seen
def expected(party, cap):
    lv = data_levels(party); peak = max(lv)
    return [max(2, min(100, cap - (peak - l))) for l in lv]
NPCS = [
    ('GOLD',   'AzaleaTown',        (52, 9),  'RIGHT', 'sParty_CastGold'),
    ('SILVER', 'DragonsDen_Cavern', (30, 47), 'DOWN',  'sParty_CastSilver'),
    ('ELM',    'NewBarkTown_Lab',   (6, 4),   'UP',    'sParty_CastElm'),
]
def main():
    only = sys.argv[1:] 
    jt.start(); log('booting...'); boot()
    command(1)
    try:
        for (n, mp, pos, face, party) in NPCS:
            if only and n not in only: continue
            tid = val('TRAINER_CAST_' + n)
            command(5, fl('FLAG_CAST_%s_COOLDOWN' % n)); command(5, fl('FLAG_CAST_%s_MET' % n))
            # cap 12: Hard Mode, 0 Kanto badges
            set_caps(0, 0, True); command(15, tid); cap = S()['res'][1]
            r = battle(n, mp, pos, face)
            check('%s_fires_cap%d' % (n, cap), r is not None, 'cap %d' % cap)
            if r:
                check('%s_ace_at_cap%d' % (n, cap), r[0] == expected(party, cap) and max(r[0]) == cap, 'got %s expected %s species %s' % (r[0], expected(party, cap), r[1]))
            check('%s_met_flag' % n, (command(11, fl('FLAG_CAST_%s_MET' % n), 0) or True) and S()['res'][0] == 1, '')
            # cooldown: talking again right away must not start a battle
            check('%s_cooldown_blocks' % n, no_battle_talk(mp, pos, face), 'immediate re-talk, no battle')
            # re-entry (warp to a different tile, then back) clears the cooldown; second cap value 69 (8 Kanto + 3 Johto badges)
            set_caps(8, 3, True)
            command(15, tid); cap2 = S()['res'][1]
            r = battle(n, mp, pos, face)
            check('%s_repeat_ace_at_cap%d' % (n, cap2), r is not None and r[0] == expected(party, cap2) and max(r[0]) == cap2, 'got %s expected %s' % (r and r[0], expected(party, cap2)))
            # uncapped: ace 100
            set_caps(8, 3, False); command(15, tid); cap3 = S()['res'][1]
            r = battle(n, mp, pos, face)
            check('%s_repeat_ace_uncapped%d' % (n, cap3), r is not None and r[0] == expected(party, cap3) and max(r[0]) == 100, 'got %s expected %s' % (r and r[0], expected(party, cap3)))
    finally:
        jt.stop()
    bad = [k for k, v in RES.items() if not v['ok']]
    log('DONE %d checks, %d failed %s' % (len(RES), len(bad), bad))
main()
