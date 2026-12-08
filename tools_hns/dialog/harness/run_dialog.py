"""v3-dialog acceptance run: Bill news (no gift), Squirtbottle without badge, Day-Care Man Togepi egg (party-full then success) + shared Route 34 / Route 117 Day Care scripts. Evidence -> jt.log, results.json"""
import sys, time, json, os, re, struct
H = '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/dialog'
WT = '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-dialog'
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
def flag(f): command(11, f, 0); return S()['res'][0]
def strvar(name):
    out = ''
    for c in peek(sym(name), 20):
        if c == 0xFF: break
        out += jt._CM.get(c, '?')
    return out
SEEN = []
def talk_until(done, timeout=90):
    """Mash A through a script until the overworld is idle again, recording every distinct text page."""
    t0 = time.time(); idle_n = 0; taps = 0
    while time.time() - t0 < timeout:
        s = S()
        if s['idle'] and not s['battle'] and taps > 3:
            idle_n += 1
            if idle_n >= 3: return done()
            time.sleep(0.3); continue
        idle_n = 0
        txt = sv4()
        if txt and txt not in SEEN: SEEN.append(txt)
        tap(B if 'nickname' in txt.lower() else A, 0.15); taps += 1
    return False
def wait_map(prefix, timeout=8):
    t0 = time.time(); s = S()
    while time.time() - t0 < timeout:
        s = S()
        if mapname(s['group'], s['num']).startswith(prefix): break
        time.sleep(0.3)
    return s
def has(word): return any(word.lower() in t.lower() for t in SEEN)
def pcount(): return peek(sym('gPlayerPartyCount'), 1)[0]

def main():
    jt.start(); log('booting...'); boot()
    command(1)
    try:
        # ---- Bill: no gift, news about the PC link and Route 37 Eevee
        F_EEVEE = val('FLAG_JOHTO_GOT_EEVEE')
        goto('GoldenrodCity_BillsHouse', 5, 5, 'UP')
        tap(A, 0.3)
        SEEN.clear(); ok = talk_until(lambda: True)
        check('bill_text', has('STORAGE') and has('CERULEAN') and not has('obtained') and flag(F_EEVEE) == 0,
              'EEVEE flag=%s pages=%r' % (flag(F_EEVEE), SEEN))
        # ---- Flower shop: SQUIRTBOTTLE with no Plain Badge
        F_CAN = val('FLAG_JOHTO_GOT_WATERING_CAN'); F_PLAIN = val('FLAG_BADGE_JOHTO_PLAIN'); ITEM = val('ITEM_WAILMER_PAIL')
        command(5, F_PLAIN); command(7, F_CAN); command(12, ITEM, 99, 0)
        poke(GJT + 112, ITEM.to_bytes(2, 'little')); time.sleep(0.5)
        before = S()['item']
        goto('GoldenrodCity_FlowerShop', 2, 5, 'UP')
        tap(A, 0.3)
        SEEN.clear(); ok = talk_until(lambda: flag(F_CAN) == 1)
        poke(GJT + 112, ITEM.to_bytes(2, 'little')); time.sleep(0.5)
        check('squirtbottle_no_badge', ok and flag(F_PLAIN) == 0 and S()['item'] == 1 and has('SQUIRTBOTTLE') and not has('WHITNEY'),
              'badge=%s can_flag=%s bag count %s->%s pages=%r' % (flag(F_PLAIN), flag(F_CAN), before, S()['item'], SEEN))
        # ---- Day-Care Man (Route 34). Since c0f8f7051 the Day Care is OPEN again: he stands at (31,34) off the door approach, gives the
        # one-time Togepi egg, then runs the shared Four Island day care script. (Older runs: closed Day Care, man blocking (30,30).)
        F_EGG = val('FLAG_JOHTO_GOT_TOGEPI_EGG')
        goto('Route34', 30, 30, 'RIGHT')       # the door at (31,30) faces west; the man used to stand on (30,30) and block it
        tap(RIGHT, 0.5); tap(RIGHT, 0.5); s = wait_map('Route34_DayCare')   # (31,30) is MB_EAST_ARROW_WARP: step on, then press RIGHT again
        check('daycare_door_reachable', mapname(s['group'], s['num']).startswith('Route34_DayCare'), 'RIGHT,RIGHT from (30,30): map=%s pos=(%d,%d)' % (mapname(s['group'], s['num']), s['x'], s['y']))
        goto('Route34', 32, 34, 'LEFT')
        tap(A, 0.3)
        SEEN.clear(); talk_until(lambda: True)
        check('egg_party_full', has('TOGEPI EGG') and has('party is full') and flag(F_EGG) == 0 and pcount() == 6, 'flag=%s party=%d pages=%r' % (flag(F_EGG), pcount(), SEEN))
        command(16)
        goto('Route34', 32, 34, 'LEFT')
        tap(A, 0.3)
        SEEN.clear(); ok = talk_until(lambda: flag(F_EGG) == 1)
        check('egg_given', ok and has('received an EGG') and pcount() == 6, 'flag=%s party=%d pages=%r' % (flag(F_EGG), pcount(), SEEN))
        goto('Route34', 32, 34, 'LEFT')
        tap(A, 0.3)
        SEEN.clear(); talk_until(lambda: True)
        check('egg_after_shared_daycare_text', has('the DAY-CARE MAN') and has('my wife') and not has('closed'), 'pages=%r' % SEEN)
        # ---- Route 117 Day Care (Hoenn) shares the same Four Island scripts: old man outside at (47,4), door at (51,5)
        goto('Route117', 47, 5, 'UP')
        tap(A, 0.3)
        SEEN.clear(); talk_until(lambda: True)
        check('route117_daycare_man_shared_text', has('the DAY-CARE MAN') and has('my wife'), 'pages=%r' % SEEN)
        goto('Route117', 51, 6, 'UP')
        tap(UP, 0.6); s = wait_map('Route117_PokemonDayCare')
        check('route117_daycare_door_open', mapname(s['group'], s['num']).startswith('Route117_PokemonDayCare'), 'map=%s pos=(%d,%d)' % (mapname(s['group'], s['num']), s['x'], s['y']))
        goto('Route117_PokemonDayCare', 3, 8, 'DOWN') if False else None
    finally:
        jt.stop()
    bad = [k for k, v in RES.items() if not v['ok']]
    log('DONE %d checks, %d failed %s' % (len(RES), len(bad), bad))
main()
