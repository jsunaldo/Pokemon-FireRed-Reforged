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
def set_caps(kanto, johto, hard, clear=False, tier3=False):
    for i in range(8):
        command(4 if i < kanto else 5, F_B1 + i)
        command(4 if i < johto else 5, F_JO + i)
    command(4 if hard else 5, F_HARD)
    # the cast ace follows GetProgressLevelCap() (mode-independent): pre-Champion = Kanto gym ladder, Johto 1+ badges = 70+b+1 (beta 49+),
    # League cleared = 100. FLAG_SYS_GAME_CLEAR is what switches the Kanto ladder over to the Johto ladder.
    command(4 if clear else 5, val('FLAG_SYS_GAME_CLEAR'))
    command(4 if tier3 else 5, val('FLAG_E4_TIER3_CLEARED'))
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
    t0 = time.time(); last = 0
    while time.time() - t0 < 150:
        s = S()
        if s['magic'] == 0x4A545354 and s['idle'] and not s['battle']: break
        if time.time() - last > 30 and time.time() - t0 > 60:
            try:
                bm = peek(sym('gBattleMons'), 0x58 * 2); cur = u(peek(sym('gBattlescriptCurrInstr'), 4), 0, 4)
                for k in range(2):
                    o = 0x58 * k
                    log('  mon%d sp=%d hp=%d/%d moves=%s pp=%s st1=%x st2=%x' % (k, u(bm, o, 2), u(bm, o + 0x1C, 2), u(bm, o + 0x20, 2), [u(bm, o + 0xC + 2 * j, 2) for j in range(4)], list(bm[o + 0x18:o + 0x1C]), u(bm, o + 0x4C, 4), u(bm, o + 0x50, 4)))
                log('  bs at ' + where_ptr(cur))
            except Exception as e: log('  diag failed', e)
        if time.time() - last > 30:
            last = time.time(); log('  battling: battle=%s idle=%s script=%s pHp=%s eSp=%s eLv=%s' % (s['battle'], s['idle'], s['script'], s['pHp'], s['eSp'], s['eLevel'] if 'eLevel' in s else s['eFirst']))
        if s['magic'] == 0x4A545354 and not s['battle'] and not s['idle']:
            autopilot(False); tap(A, 0.4)   # post-battle text: advance it with A
        time.sleep(0.5)
    autopilot(False)
    for _ in range(8): tap(B, 0.2)
    wait_idle(timeout=90)
def battle(npc, mapname, pos, face):
    """Warp next to the NPC, talk, mash A to the battle; returns the enemy levels at battle start, or None."""
    wait_idle(); command(1)   # fresh Lv100 party: refills Ice Beam PP (it ran dry on the 3rd battle of a session)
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
    ('SILVER', 'DragonsDen_Cavern', (24, 48), 'UP',    'sParty_CastSilver'),
    ('ELM',    'NewBarkTown_Lab',   (6, 4),   'UP',    'sParty_CastElm'),
]
def main():
    only = [a for a in sys.argv[1:] if not a.startswith('p')]
    ph = ''.join(a[1:] for a in sys.argv[1:] if a.startswith('p')) or '1234'
    jt.start(); log('booting...'); boot()
    command(1)
    try:
        for (n, mp, pos, face, party) in NPCS:
            if only and n not in only: continue
            tid = val('TRAINER_CAST_' + n)
            command(5, fl('FLAG_CAST_%s_COOLDOWN' % n)); command(5, fl('FLAG_CAST_%s_MET' % n))
            # cap 12: Hard Mode, 0 Kanto badges
            if '1' in ph:
              set_caps(0, 0, True); command(15, tid); cap = S()['res'][1]
              r = battle(n, mp, pos, face)
              check('%s_fires_cap%d' % (n, cap), r is not None, 'cap %d' % cap)
              if r:
                check('%s_ace_at_cap%d' % (n, cap), r[0] == expected(party, cap) and max(r[0]) == cap, 'got %s expected %s species %s' % (r[0], expected(party, cap), r[1]))
              check('%s_met_flag' % n, (command(11, fl('FLAG_CAST_%s_MET' % n), 0) or True) and S()['res'][0] == 1, '')
              # cooldown: talking again right away must not start a battle
              check('%s_cooldown_blocks' % n, no_battle_talk(mp, pos, face), 'immediate re-talk, no battle')
            # re-entry (warp to a different tile, then back) clears the cooldown; second cap value: Champion beaten + 8 Kanto + 3 Johto badges
            # = progress cap 70 + 3 + 1 = 74 (Hard Mode, so GetLevelCap reads the same number)
            if '2' in ph:
              set_caps(8, 3, True, clear=True)
              command(15, tid); cap2 = S()['res'][1]
              r = battle(n, mp, pos, face)
              check('%s_repeat_ace_at_cap%d' % (n, cap2), r is not None and r[0] == expected(party, cap2) and max(r[0]) == cap2, 'got %s expected %s' % (r and r[0], expected(party, cap2)))
            # Normal mode: GetLevelCap is 100 but the ace still follows the progress cap (it used to jump to 100 -- stale before beta 49)
            if '3' in ph:
              set_caps(8, 3, True, clear=True); command(15, tid); capp = S()['res'][1]
              set_caps(8, 3, False, clear=True); command(15, tid); cap3 = S()['res'][1]
              r = battle(n, mp, pos, face)
              check('%s_repeat_ace_normal_mode_follows_progress_cap%d' % (n, capp), cap3 == 100 and r is not None and r[0] == expected(party, capp) and max(r[0]) == capp, 'GetLevelCap=%d got %s expected %s' % (cap3, r and r[0], expected(party, capp)))
            # Hoenn League cleared (FLAG_E4_TIER3_CLEARED): progress cap = MAX_LEVEL, ace 100
            if '4' in ph:
              set_caps(8, 8, False, clear=True, tier3=True)
              r = battle(n, mp, pos, face)
              check('%s_repeat_ace_after_league_100' % n, r is not None and r[0] == expected(party, 100) and max(r[0]) == 100, 'got %s expected %s' % (r and r[0], expected(party, 100)))
        if not only or 'SILVER' in only:
            # Silver sits on the west end of the shrine bridge: the bridge must still be enterable from the east end
            goto('DragonsDen_Cavern', 38, 47)
            poke(GKEYS, LEFT.to_bytes(2, 'little')); time.sleep(1.2); poke(GKEYS, (0).to_bytes(2, 'little')); time.sleep(0.5)
            s = S(); check('silver_bridge_east_end_open', s['x'] < 38, 'east end (38,47) pressing LEFT -> (%d,%d)' % (s['x'], s['y']))
    finally:
        jt.stop()
    bad = [k for k, v in RES.items() if not v['ok']]
    log('DONE %d checks, %d failed %s' % (len(RES), len(bad), bad))
main()
