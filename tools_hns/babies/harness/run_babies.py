"""v3-babies acceptance run: Sudowoodo battle on Route 36, Bill (no Eevee gift since beta 34), Tyrogue from Kiyo, Porygon prize. Evidence -> jt.log, results.json"""
import sys, time, json, os, re, struct
H = '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/babies'
WT = '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-babies'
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
def sv4_long(n=700):
    """gStringVar4 is 1000 bytes; jt.sv4() only reads 260, which cuts Bill's last page (the Route 37 EEVEE tip) off."""
    out = ''
    for c in peek(sym('gStringVar4'), n):
        if c == 0xFF: break
        out += jt._CM.get(c, '?')
    return out
def talk_until(done, timeout=90):
    """Mash A through a script (B at the nickname prompt) until the overworld is idle again, then evaluate done()."""
    t0 = time.time(); idle_n = 0; taps = 0
    while time.time() - t0 < timeout:
        s = S()
        if s['idle'] and not s['battle'] and taps > 3:
            idle_n += 1
            if idle_n >= 3: return done()
            time.sleep(0.3); continue
        idle_n = 0
        txt = sv4_long().lower()
        if ('obtained' in txt or 'eevee' in txt) and txt not in SEEN: SEEN.append(txt)
        tap(B if 'nickname' in txt else A, 0.15); taps += 1
    return False
def tflag(trainer):
    i = val(trainer); _TS, _TE, _TL = val('TRAINER_FLAGS_START', 'TRAINER_FLAGS_EXT_START', 'TRAINER_FLAGS_LEGACY_COUNT')
    return _TS + i if i < _TL else _TE + i - _TL

def main():
    jt.start(); log('booting...'); boot()
    command(1)
    try:
        # ---- Bill (v3 beta 34+): NO Eevee gift any more -- news only (wild Eevee tip points at Route 37); flag stays clear
        F_EEVEE = val('FLAG_JOHTO_GOT_EEVEE')
        goto('GoldenrodCity_BillsHouse', 5, 5, 'UP')
        tap(A, 0.3)
        SEEN.clear(); talk_until(lambda: True)
        check('bill_gives_no_eevee', flag(F_EEVEE) == 0 and not any('obtained' in t for t in SEEN) and any('eevee' in t for t in SEEN),
              'flag=%s texts=%r' % (flag(F_EEVEE), SEEN))
        # ---- Tyrogue from Kiyo (mark him defeated so the gift path runs; Lv56+ battle is covered by the Sudowoodo battle path)
        F_TY = val('FLAG_JOHTO_GOT_TYROGUE')
        command(4, tflag('TRAINER_KARATE_KING_KIYO'))
        goto('MtMortar_B1F', 14, 3, 'LEFT')   # Kiyo is object (13,3), faces left
        tap(A, 0.3)
        SEEN.clear(); ok = talk_until(lambda: flag(F_TY) == 1)
        check('kiyo_tyrogue_gift', ok and any('tyrogue' in t for t in SEEN), 'flag=%s message=%r' % (flag(F_TY), SEEN))
        # ---- Sudowoodo: needs the pail
        command(12, val('ITEM_WAILMER_PAIL'), 1, 1)
        goto('Route36', 39, 20, 'UP')
        tap(A, 0.3)
        t0 = time.time()
        while time.time() - t0 < 90 and not S()['battle']: tap(A, 0.2)
        time.sleep(1.5); s = S()
        check('sudowoodo_battle', s['battle'] and s['eSp'][0] == 185, 'battle=%s enemy species=%s level=%s' % (s['battle'], s['eSp'][0], s['eFirst'][0]))
        autopilot(True)
        t0 = time.time()
        while time.time() - t0 < 180:
            s = S()
            if s['magic'] == 0x4A545354 and s['idle'] and not s['battle']: break
            time.sleep(0.5)
        autopilot(False)
        for _ in range(8): tap(B, 0.2)
        command(11, val('FLAG_JOHTO_SUDOWOODO_GONE'), 0)
        check('sudowoodo_gone_after_win', S()['res'][0] == 1, 'FLAG_JOHTO_SUDOWOODO_GONE=%d' % S()['res'][0])
        # ---- Porygon prize: coins + case
        command(4, val('FLAG_GOT_COIN_CASE'))
        command(12, val('ITEM_COIN_CASE'), 1, 1)
        goto('GoldenrodCity_GameCorner', 16, 3, 'UP')
        tap(A, 0.3)
        talk_until(lambda: True)   # dialogue; no coins -> 'not enough'
        check('porygon_prize_dialogue', strvar('gStringVar1') == 'PORYGON', 'STR_VAR_1=%r (no coins: refused)' % strvar('gStringVar1'))
    finally:
        jt.stop()
    bad = [k for k, v in RES.items() if not v['ok']]
    log('DONE %d checks, %d failed %s' % (len(RES), len(bad), bad))
main()
