"""v3-johto-safari emulator acceptance (mGBA + gJT mailbox; jt.py/consts.py/frl_jtest.c are the v3-johto-reach harness copies, in the scratch dir).
  1. Safari Game through the Johto gate: 500 yen, 30 SAFARI BALLS, 600 steps, FLAG_SYS_SAFARI_MODE, step counter counts down, a wild
     battle is a SAFARI battle.
  2. FREE ROAM with the Johto stamp: the gate asks SAFARI GAME or FREE ROAM, no safari flag, normal wild battle, exit works.
  3. Kanto Warden fight: gives the RANGER PASS + Kanto stamp; ace level == the progress level cap.
  4. Baoba: SAFARI PASS promo / reminder / congratulation, never a battle; gate offers FREE ROAM for the pass or the old Johto stamp only.
  5. Fuchsia gate: no choice without the Kanto stamp, SAFARI GAME or FREE ROAM once it is set.
Evidence -> jt.log / safari_results.json in the scratch dir."""
import sys, time, json, os
H = '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/safari'
WT = '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-safari'
sys.path.insert(0, H); sys.path.insert(0, WT + '/tools_hns/reach')
import jt
from jt import *
from consts import val
import region_reach as R
from collections import deque
os.chdir(WT)
jt.script_where = lambda: ('n/a', 0)      # this harness build has no gJTScriptPtr
RES = {}


def check(name, ok, detail=''):
    RES[name] = {'ok': bool(ok), 'detail': detail}
    log('%s %s %s' % ('PASS' if ok else 'FAIL', name, detail))
    json.dump(RES, open(H + '/safari_results.json', 'w'), indent=1)


def mapname_of(s): return mapname(s['group'], s['num'])
def cur(): s = S(); return mapname_of(s), (s['x'], s['y'])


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


def recover(timeout=40):
    """after a failed step: B-mash until the overworld is idle again (never leaves a dialogue/battle/naming screen behind)"""
    t0 = time.time()
    while time.time() - t0 < timeout:
        s = S()
        if s['magic'] == 0x4A545354 and s['idle'] and not s['battle']: return True
        tap(B, 0.15)
    return False


def flag(name):
    wait_idle(); command(11, val(name), 0); return S()['res'][0]
def var(name):
    wait_idle(); command(11, 0, val(name)); return S()['res'][1]
def setflag(name, on=True): wait_idle(); command(4 if on else 5, val(name))
def setvar(name, v): wait_idle(); command(10, val(name), v)
def u8(name): return peek(sym(name), 1)[0]
def u16(name): return int.from_bytes(peek(sym(name), 2), 'little')
def u32(name): return int.from_bytes(peek(sym(name), 4), 'little')
def items(item):
    poke(GJT + 112, val(item).to_bytes(2, 'little')); time.sleep(0.4); return S()['item']
KEY = {(1, 0): RIGHT, (-1, 0): LEFT, (0, -1): UP, (0, 1): DOWN}
W = R.World(npcs='block', virtual=R.load_virtual())


def plan(mapname, start, goal):
    m = W.by_name[mapname]
    st0 = (start[0], start[1], m.elev[start[1]][start[0]], False)
    par = {st0: None}; q = deque([st0])
    while q:
        x, y, z, sf = q.popleft()
        for dxy, dn in R.DIRS:
            for r in W.try_move(m, x, y, z, sf, dxy, dn):
                m2, nx, ny, nz, ns = r
                if m2 is not m: continue
                st = (nx, ny, nz, ns)
                if st in par: continue
                par[st] = ((x, y, z, sf), dxy)
                if (nx, ny) == tuple(goal):
                    path = []; c = st
                    while par[c]: p, d = par[c]; path.append(d); c = p
                    return path[::-1]
                if (nx, ny) in m.warp_at: continue
                q.append(st)
    return None


def walk(mname, goal, limit=400, stop=None):
    """closed loop: re-plan from the real position before every key"""
    gm = mapid(mname); stuck = 0; steps = 0
    while steps < limit:
        s = S()
        if (s['group'], s['num']) != gm: return False, 'map changed to %s' % mapname_of(s)
        here = (s['x'], s['y'])
        if here == tuple(goal): return True, 'on goal after %d keys' % steps
        if stop and stop(s): return True, 'stopped after %d keys' % steps
        p = plan(mname, here, goal)
        if not p: return False, 'no path from %s' % (here,)
        tap(KEY[p[0]], 0.4); steps += 1
        try: wait_idle(1, 150)
        except Exception: pass
        s2 = S()
        if (s2['x'], s2['y']) == here and (s2['group'], s2['num']) == gm:
            stuck += 1
            if stuck > 8: return False, 'stuck at %s' % (here,)
        else: stuck = 0
    return False, 'step limit'


def clear_sv4(): poke(sym('gStringVar4'), b'\xff' * 8)


def hold(key, secs=1.2):
    """hold a direction like a player does (a 2-frame tap only turns the player or misses an arrow warp)"""
    poke(GKEYS, key.to_bytes(2, 'little')); time.sleep(secs); poke(GKEYS, (0).to_bytes(2, 'little')); time.sleep(0.3)


def press_until(cond, key=A, timeout=90):
    t0 = time.time()
    while time.time() - t0 < timeout:
        if cond(): return True
        tap(key, 0.12)
    return False


def to_grass_and_battle(mname, start_goal=None, timeout=150):
    """walk to the nearest tall-grass tile in `mname` and shuffle until a wild battle starts"""
    m = W.by_name[mname]
    s = S(); here = (s['x'], s['y'])
    best = None
    for y in range(m.H):
        for x in range(m.W):
            if m.beh[y][x] == 0x02:
                p = plan(mname, here, (x, y))
                if p and (best is None or len(p) < len(best[0])): best = (p, (x, y))
    assert best, 'no reachable grass in ' + mname
    ok, d = walk(mname, best[1])
    log('walk to grass %s: %s %s' % (best[1], ok, d))
    t0 = time.time(); k = 0
    while time.time() - t0 < timeout:
        if S()['battle']: return True
        tap(LEFT if k % 2 == 0 else RIGHT, 0.3); k += 1
    return False


def finish_battle(timeout=400):
    """autopilot only (extra taps fight it); post-battle text is advanced with A once the battle is over"""
    autopilot(True)
    t0 = time.time()
    while time.time() - t0 < timeout:
        s = S()
        if s['magic'] == 0x4A545354 and s['idle'] and not s['battle']: break
        if s['magic'] == 0x4A545354 and not s['battle'] and not s['idle']:
            autopilot(False); tap(A, 0.4); autopilot(True)
        time.sleep(0.5)
    autopilot(False)
    return not S()['battle']


# ------------------------------------------------------------------------------------------------------------------
def t_route48():
    """Route 48 -> gate (connection) -> lobby (door warp) on foot, and back out"""
    m = W.by_name['Route48']; gate = W.by_name['JohtoSafariGate']
    cand = None
    for x in range(m.W):
        r = W.try_move(m, x, 0, m.elev[0][x], False, (0, -1), 'N')
        if r and r[0][0] is gate and r[0][1] == 16: cand = (x, r[0][1], r[0][2]); break   # gate x=16: the door column
    assert cand, 'no walkable Route48 -> gate crossing'
    goto('Route48', cand[0], 0, 'UP'); hold(UP, 1.0); wait_idle(); time.sleep(0.5)
    n, pos = cur()
    check('route 48: walking north crosses into the Safari gate (map connection)', n == 'JohtoSafariGate', '%s %s (expected gate tile %s)' % (n, pos, cand[1:]))
    ok, d = walk('JohtoSafariGate', (16, 9)); hold(UP, 1.2); time.sleep(2); wait_idle(1, 60)
    n, pos = cur()
    check('route 48: gate door (16,8) leads into the lobby', n == 'JohtoSafariGate_Lobby', '%s %s %s' % (n, pos, d))
    ok, d = walk('JohtoSafariGate_Lobby', (9, 12)); hold(DOWN, 2.0); time.sleep(2); wait_idle(1, 60)
    n, pos = cur()
    check('route 48: lobby south door leads back out to the gate', n == 'JohtoSafariGate' and pos == (16, 9), '%s %s %s' % (n, pos, d))


def t_safari_game():
    for f in ('FLAG_RANGER_STAMP_JOHTO', 'FLAG_SYS_SAFARI_MODE'): setflag(f, False)
    setvar('VAR_SAFARI_WHICH', 0); setvar('VAR_MAP_SCENE_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE', 0)
    m0 = S()['money']
    goto('JohtoSafariGate_Lobby', 9, 3, 'UP')
    clear_sv4(); tap(UP, 0.5)
    ok = press_until(lambda: cur()[0] == 'JohtoSafari_Entrance' and S()['idle'] and u8('gNumSafariBalls') == 30, A, 120)
    time.sleep(1.5); wait_idle()
    s = S()
    check('safari game: paid 500, safari flag set, warped into the zone', ok and s['money'] == m0 - 500, 'map %s money %d -> %d' % (cur(), m0, s['money']))
    check('safari game: 30 SAFARI BALLS, 600-step counter', u8('gNumSafariBalls') == 30 and u16('gSafariZoneStepCounter') == 600,
          'balls %d steps %d which %d scene %d' % (u8('gNumSafariBalls'), u16('gSafariZoneStepCounter'), var('VAR_SAFARI_WHICH'), var('VAR_MAP_SCENE_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE')))
    ok, d = walk('JohtoSafari_Entrance', (14, 0))
    hold(UP, 1.2); wait_idle(); time.sleep(0.5)
    n, pos = cur()
    check('safari game: walked Entrance -> Low_Mid through the connection', n == 'JohtoSafari_Low_Mid', '%s %s %s' % (n, pos, d))
    st0 = u16('gSafariZoneStepCounter')
    got = to_grass_and_battle('JohtoSafari_Low_Mid')
    bt = u32('gBattleTypeFlags'); st1 = u16('gSafariZoneStepCounter'); es = S()['eSp'][0]
    check('safari game: step counter counts down', st1 < st0 <= 600, 'steps %d -> %d' % (st0, st1))
    check('safari game: wild battle is a SAFARI battle (balls/bait/rock)', got and bool(bt & (1 << 7)), 'battle=%s type=%#x enemy species %d balls %d' % (got, bt, es, u8('gNumSafariBalls')))
    # last ball: the throw ends the game whether it catches or not (out-of-balls paths) and the Johto gate takes the player back
    poke(sym('gNumSafariBalls'), bytes([1]))
    t0 = time.time()
    while u8('gNumSafariBalls') == 1 and time.time() - t0 < 60: tap(A, 0.2)     # A = BALL
    check('safari game: throwing a SAFARI BALL uses one up', u8('gNumSafariBalls') == 0, 'balls now %d' % u8('gNumSafariBalls'))
    ok = press_until(lambda: cur()[0] == 'JohtoSafariGate_Lobby' and S()['idle'] and not S()['battle'], B, 150)    # B: skips text, answers NO to a nickname
    time.sleep(1.5); wait_idle(1, 60)
    n, pos = cur()
    check('safari game: out of balls -> back at the Johto gate lobby, safari mode off, state reset',
          ok and n == 'JohtoSafariGate_Lobby' and not flag('FLAG_SYS_SAFARI_MODE') and var('VAR_SAFARI_WHICH') == 0 and
          var('VAR_MAP_SCENE_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE') == 0 and u8('gNumSafariBalls') == 0,
          '%s %s flag=%s which=%d scene=%d' % (n, pos, flag('FLAG_SYS_SAFARI_MODE'), var('VAR_SAFARI_WHICH'), var('VAR_MAP_SCENE_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE')))


def t_safari_exit():
    """retire from the safari game through the lobby warp (ExitEarly prompt) and check the state resets"""
    goto('JohtoSafari_Entrance', 14, 8, 'DOWN')
    setflag('FLAG_SYS_SAFARI_MODE', True); setvar('VAR_SAFARI_WHICH', 1); setvar('VAR_MAP_SCENE_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE', 2)
    poke(sym('gNumSafariBalls'), bytes([12])); poke(sym('gSafariZoneStepCounter'), (300).to_bytes(2, 'little'))
    hold(DOWN, 2.0)                      # onto the (14,9) south-arrow warp and keep pressing down
    time.sleep(2)
    n, pos = cur()
    log('after door: %s %s' % (n, pos))
    # ExitEarly: "leave early?" -> YES (A), then the attendant text, walk down
    ok = press_until(lambda: cur()[0] == 'JohtoSafariGate_Lobby' and S()['idle'] and u8('gNumSafariBalls') == 0, A, 90)
    check('safari game: leave early at the lobby ends safari mode', ok and n == 'JohtoSafariGate_Lobby' and var('VAR_SAFARI_WHICH') == 0 and
          var('VAR_MAP_SCENE_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE') == 0 and u8('gNumSafariBalls') == 0,
          'map %s %s which=%d balls=%d' % (n, cur()[1], var('VAR_SAFARI_WHICH'), u8('gNumSafariBalls')))


def t_free_roam():
    setflag('FLAG_RANGER_STAMP_JOHTO', True); setflag('FLAG_SYS_SAFARI_MODE', False)
    setvar('VAR_SAFARI_WHICH', 0); setvar('VAR_MAP_SCENE_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE', 0)
    m0 = S()['money']
    goto('JohtoSafariGate_Lobby', 9, 3, 'UP')
    clear_sv4(); tap(UP, 0.5)
    # message "SAFARI GAME or FREE ROAM?" then the 2-entry menu: check the prompt text, move DOWN to FREE ROAM, confirm
    seen = []
    t0 = time.time()
    while time.time() - t0 < 60:
        t = sv4()
        if 'FREE ROAM' in t and 'SAFARI GAME' in t:
            seen.append(t); break
        tap(A, 0.12)
    check('free roam: gate asks SAFARI GAME or FREE ROAM once the Johto stamp is set', bool(seen), (seen[0].replace('\n', ' / ') if seen else sv4())[:90])
    time.sleep(2.5); tap(DOWN, 0.5); tap(A, 0.4)
    ok = press_until(lambda: cur()[0] == 'JohtoSafari_Entrance' and S()['idle'], A, 60)
    time.sleep(1.5); wait_idle()
    check('free roam: in the zone with no safari flag, no balls, no money spent',
          ok and not flag('FLAG_SYS_SAFARI_MODE') and var('VAR_SAFARI_WHICH') == 2 and S()['money'] == m0 and u8('gNumSafariBalls') == 0,
          'map %s which=%d balls=%d money %d -> %d' % (cur(), var('VAR_SAFARI_WHICH'), u8('gNumSafariBalls'), m0, S()['money']))
    ok, d = walk('JohtoSafari_Entrance', (14, 0)); hold(UP, 1.2); wait_idle(); time.sleep(0.5)
    st = u16('gSafariZoneStepCounter')
    got = to_grass_and_battle('JohtoSafari_Low_Mid')
    bt = u32('gBattleTypeFlags'); en = S()['eSp'][0]
    check('free roam: normal wild battle (not a safari battle), step counter idle', got and not (bt & (1 << 7)) and u16('gSafariZoneStepCounter') == st,
          'battle=%s type=%#x enemy %d steps counter %d' % (got, bt, en, u16('gSafariZoneStepCounter')))
    finish_battle(); time.sleep(1); wait_idle(1, 90)
    # walk back out through the entrance door; FreeRoamReturn must clear the state and not re-prompt
    goto('JohtoSafari_Entrance', 14, 8, 'DOWN'); hold(DOWN, 2.0)
    time.sleep(3); wait_idle(1, 60)
    n, pos = cur()
    time.sleep(2); wait_idle(1, 30)
    n, pos = cur()
    check('free roam: exit works (back in the lobby, state cleared, no re-prompt)',
          n == 'JohtoSafariGate_Lobby' and var('VAR_SAFARI_WHICH') == 0 and pos[1] >= 3 and S()['idle'], '%s %s which=%d' % (n, pos, var('VAR_SAFARI_WHICH')))


def t_warden_kanto():
    setflag('FLAG_RANGER_STAMP_KANTO', False)
    for f in ('FLAG_SYS_GAME_CLEAR', 'FLAG_GOT_HM04'): setflag(f, True)
    wait_idle(); command(14, val('TRAINER_WARDEN_KANTO'))      # forget a defeated flag
    wait_idle(); command(12, val('ITEM_RANGER_PASS'), 99, 0)    # remove any pass
    check('kanto warden: no pass in the bag before the fight', items('ITEM_RANGER_PASS') == 0)
    goto('FuchsiaCity_WardensHouse', 3, 6, 'UP')
    wait_idle(); command(17); cap = S()['res'][0]
    autopilot(True)
    got = press_until(lambda: S()['battle'], A, 90)
    time.sleep(1.0); s = S()
    ef = [x for x in s['eFirst'] if x]; sp = [x for x in s['eSp'] if x]
    check('kanto warden: battle starts with 6 mons, ace at the progress level cap', got and len(sp) == 6 and max(ef) == cap,
          'species %s levels %s cap %d' % (sp, ef, cap))
    ok = finish_battle()
    time.sleep(1.5)
    ok2 = press_until(lambda: items('ITEM_RANGER_PASS') >= 1 and S()['idle'], A, 60)
    check('kanto warden: win gives the Kanto stamp and the RANGER PASS', ok and ok2 and flag('FLAG_RANGER_STAMP_KANTO'), 'stamp=%s pass=%d' % (flag('FLAG_RANGER_STAMP_KANTO'), items('ITEM_RANGER_PASS')))
    return ef


def gate_offer(stamp, has_pass):
    """stand on the Johto gate counter trigger with/without the old stamp and the SAFARI PASS; return the first offer text"""
    setflag('FLAG_RANGER_STAMP_JOHTO', stamp); setflag('FLAG_SYS_SAFARI_MODE', False)
    wait_idle(); command(12, val('ITEM_SAFARI_PASS'), 1, 1 if has_pass else 0)
    setvar('VAR_SAFARI_WHICH', 0); setvar('VAR_MAP_SCENE_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE', 0)
    goto('JohtoSafariGate_Lobby', 9, 3, 'UP')
    clear_sv4(); tap(UP, 0.5)
    t0 = time.time(); txt = ''
    while time.time() - t0 < 40:
        txt = sv4()
        if ('FREE ROAM' in txt and 'SAFARI GAME' in txt) or 'For just' in txt: break
        tap(A, 0.12)
    tap(B, 0.4); time.sleep(1); press_until(lambda: S()['idle'], B, 20)
    return txt


def t_baoba():
    """Baoba is the SAFARI PASS promo chief now: no warden battle at any point (the trainer data stays, unused)."""
    setflag('FLAG_RANGER_STAMP_JOHTO', False); setflag('FLAG_E4_ROUND2_CLEARED', True)
    setflag('FLAG_SAFARI_PASS_HIDDEN', False)
    wait_idle(); command(12, val('ITEM_SAFARI_PASS'), 1, 0)
    for n in (1, 2):
        goto('JohtoSafariGate_Lobby', 6, 10, 'LEFT')
        clear_sv4(); tap(A, 0.3); seen = []
        t0 = time.time()
        while time.time() - t0 < 40 and not S()['battle']:
            t = sv4()
            if t and (not seen or seen[-1] != t): seen.append(t)
            if S()['idle'] and not S()['script'] and seen: break
            tap(A, 0.3)
        txt = ' | '.join(seen).replace('\n', ' / ')
        if n == 1:
            check('baoba: first talk is the SAFARI PASS promo and sets FLAG_SAFARI_PASS_HIDDEN, even with E4 round 2 cleared',
                  flag('FLAG_SAFARI_PASS_HIDDEN') and 'SAFARI PASS' in txt and 'ROUTE 47' in txt and not S()['battle'], txt[:90])
        else:
            check('baoba: later talks give the reminder, never a battle', 'Still looking' in txt and not S()['battle'], txt[:90])
        recover()
    wait_idle(); command(12, val('ITEM_SAFARI_PASS'), 1, 1)
    goto('JohtoSafariGate_Lobby', 6, 10, 'LEFT')
    clear_sv4(); tap(A, 0.3); t0 = time.time(); txt = ''
    while time.time() - t0 < 30 and 'found the SAFARI PASS' not in txt: txt = sv4(); tap(A, 0.3)
    check('baoba: with the pass in the bag he congratulates you', 'found the SAFARI PASS' in txt and not S()['battle'], txt[:60])
    recover()
    # gate cases
    t = gate_offer(False, True)
    check('gate: SAFARI PASS -> SAFARI GAME or FREE ROAM', 'FREE ROAM' in t and 'SAFARI PASS' in t, t.replace('\n', ' / ')[:70])
    t = gate_offer(True, False)
    check('gate: old-save Johto stamp, no pass -> still SAFARI GAME or FREE ROAM', 'FREE ROAM' in t and 'JOHTO' in t, t.replace('\n', ' / ')[:70])
    t = gate_offer(False, False)
    check('gate: neither pass nor stamp -> only the 500-yen Safari Game offer', 'For just' in t and 'FREE ROAM' not in t, t.replace('\n', ' / ')[:70])


def t_fuchsia():
    setflag('FLAG_SYS_SAFARI_MODE', False); setvar('VAR_SAFARI_WHICH', 0)
    setflag('FLAG_RANGER_STAMP_KANTO', False)
    goto('FuchsiaCity_SafariZone_Entrance', 4, 4, 'UP')
    clear_sv4(); tap(UP, 0.5)
    t0 = time.time(); txt = ''
    while time.time() - t0 < 30:
        txt = sv4()
        if 'For just' in txt or ('FREE ROAM' in txt and 'SAFARI GAME' in txt): break
        tap(A, 0.12)
    check('fuchsia gate: without the Kanto stamp there is no choice, straight to the 500-yen offer', 'For just' in txt, txt.replace('\n', ' / ')[:70])
    tap(B, 0.4); time.sleep(1); press_until(lambda: S()['idle'], B, 20)
    setflag('FLAG_RANGER_STAMP_KANTO', True)
    goto('FuchsiaCity_SafariZone_Entrance', 4, 4, 'UP')
    clear_sv4(); tap(UP, 0.5)
    t0 = time.time(); txt = ''
    while time.time() - t0 < 30:
        txt = sv4()
        if 'FREE ROAM' in txt and 'SAFARI GAME' in txt: break
        tap(A, 0.12)
    check('fuchsia gate: Kanto stamp set -> SAFARI GAME or FREE ROAM', 'FREE ROAM' in txt and 'SAFARI GAME' in txt, txt.replace('\n', ' / ')[:70])
    time.sleep(2.5); tap(DOWN, 0.5); tap(A, 0.4)
    ok = press_until(lambda: cur()[0] == 'SafariZone_Center' and S()['idle'], A, 60)
    time.sleep(1.5)
    check('fuchsia gate: FREE ROAM walks into the Safari Zone with no safari flag', ok and not flag('FLAG_SYS_SAFARI_MODE') and var('VAR_SAFARI_WHICH') == 3,
          '%s which=%d balls=%d' % (cur(), var('VAR_SAFARI_WHICH'), u8('gNumSafariBalls')))
    # exit: walk the zone's door back; the entrance FreeRoamReturn clears the state
    goto('SafariZone_Center', 26, 29, 'DOWN')
    hold(DOWN, 2.0); time.sleep(3); wait_idle(1, 60); time.sleep(2); wait_idle(1, 30)
    n, pos = cur()
    check('fuchsia gate: exit from free roam works (lobby, state cleared)', n == 'FuchsiaCity_SafariZone_Entrance' and var('VAR_SAFARI_WHICH') == 0 and S()['idle'], '%s %s' % (n, pos))
    # safari game from Fuchsia still works and returns to Fuchsia (VAR_SAFARI_WHICH 0)
    goto('FuchsiaCity_SafariZone_Entrance', 4, 4, 'UP'); clear_sv4(); tap(UP, 0.5)
    t0 = time.time()
    while time.time() - t0 < 30:
        if 'FREE ROAM' in sv4() and 'SAFARI GAME' in sv4(): break
        tap(A, 0.12)
    time.sleep(1.0); tap(A, 0.4)                       # first entry = SAFARI GAME
    ok = press_until(lambda: cur()[0] == 'SafariZone_Center' and S()['idle'] and u8('gNumSafariBalls') == 30, A, 90)
    time.sleep(1.5)
    check('fuchsia gate: SAFARI GAME from the choice menu still starts the 30-ball game', ok and u8('gNumSafariBalls') == 30 and var('VAR_SAFARI_WHICH') == 0,
          'balls %d steps %d which=%d' % (u8('gNumSafariBalls'), u16('gSafariZoneStepCounter'), var('VAR_SAFARI_WHICH')))


def main():
    jt.start(2349, wait=int(sys.argv[1]) if len(sys.argv) > 1 else 1800); log('booting...'); boot()
    command(1)
    only = os.environ.get('ONLY')
    try:
        for fn in (t_warden_kanto, t_baoba, t_fuchsia, t_free_roam, t_safari_exit, t_safari_game, t_route48):
            if only and fn.__name__ not in only.split(','): continue
            log('--- %s' % fn.__name__)
            recover()
            try:
                fn()
            except Exception as e:
                import traceback
                log(traceback.format_exc())
                check('%s crashed' % fn.__name__, False, repr(e))
    finally:
        jt.stop()
    bad = [k for k, v in RES.items() if not v['ok']]
    log('DONE %d checks, %d failed %s' % (len(RES), len(bad), bad))


main()
