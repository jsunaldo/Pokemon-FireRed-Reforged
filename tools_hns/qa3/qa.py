"""QA helpers on top of jt.py (mailbox commands in frl_jtest.c). Import: from qa import *"""
import sys, os, time, json
H = '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/qa3/harness'
sys.path.insert(0, H)
import jt
from jt import *
from consts import val
R, L = 256, 512
RES = {}
def check(name, ok, detail=''):
    RES[name] = {'ok': bool(ok), 'detail': detail}
    log('%s %s %s' % ('PASS' if ok else 'FAIL', name, detail))
    json.dump(RES, open(H + '/results.json', 'w'), indent=1)
def fl(*n): return val(*n)
def setflag(f): command(4, f if isinstance(f, int) else val(f))
def clrflag(f): command(5, f if isinstance(f, int) else val(f))
def setvar(v, x): command(12, v if isinstance(v, int) else val(v), x)
def watch(flag1=0, flag2=0, var1=0, var2=0):
    ids = [x if isinstance(x, int) else val(x) for x in (flag1, flag2)] + [x if isinstance(x, int) else val(x) for x in (var1, var2)]
    import struct as _s
    poke(GJT + 120, _s.pack('<4H', *ids))
def wres():
    b = peek(GJT + 128, 8); return [u(b, 2 * i, 2) for i in range(4)]
def getflag(f):
    watch(f); time.sleep(0.5); return wres()[0]
def getvar(v):
    watch(0, 0, v); time.sleep(0.5); return wres()[2]
def additem(i, n=1): command(17, i if isinstance(i, int) else val(i), n, 1)
def forget(trn): command(14, trn if isinstance(trn, int) else val(trn))
def caps(trn=0):
    command(15, trn if isinstance(trn, int) else val(trn)); r = S()['res']
    return dict(kanto=r[0], levelcap=r[1], trainerflag=r[2], progress=r[3], johto=r[4], hoenn=r[5])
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
def runscript(label):
    a = sym(label); wait_idle(); command(18, a & 0xFFFF, a >> 16)
def shotn(n): p = jt.shot(n); log('shot', p); return p
def in_field():
    t1 = S()['tick']; time.sleep(0.5); st = S()
    return st['tick'] != t1 and st['idle'] and not st['battle'] and st['magic'] == 0x4A545354
def to_field(maxtries=14):
    for k in range(maxtries):
        if in_field(): return S()
        jt.tap(B if k % 3 != 1 else A, 0.8); time.sleep(1.4)
    raise RuntimeError('could not get back to the overworld')
def finish_battle(maxt=200):
    autopilot(True)
    t0 = time.time()
    while time.time() - t0 < maxt:
        s = S()
        if s['magic'] == 0x4A545354 and s['idle'] and not s['battle']: break
        if s['magic'] == 0x4A545354 and not s['battle'] and not s['idle']:
            autopilot(False); tap(A, 0.4); autopilot(True)
        time.sleep(0.5)
    autopilot(False)
    for _ in range(4): tap(B, 0.2)
    wait_idle(timeout=90)
def talk(face_dir=None):
    if face_dir: command(3, FACE[face_dir])
    tap(A, 0.3)
def mash_until(done, key=A, timeout=90, gap=0.3):
    t0 = time.time()
    while time.time() - t0 < timeout:
        s = S()
        if done(s): return s
        tap(key, gap)
    raise RuntimeError('mash timeout')

def sv4full(n=1000):
    out = ''
    for c in peek(sym('gStringVar4'), n):
        if c == 0xFF: break
        out += jt._CM.get(c, '?') if c not in (0xFE, 0xFB, 0xFA) else {0xFE: '\\n', 0xFB: '\\p', 0xFA: '\\l'}[c]
    return out
def party():
    command(24); r = S()['res']; return r[:6], r[6]
def count_species(sp):
    command(23, sp); r = S()['res']; return r[0], r[1]
def coins():
    command(20); return S()['res'][2]

def count(item):
    item = item if isinstance(item, int) else val(item)
    poke(GJT + 112, item.to_bytes(2, 'little')); time.sleep(0.5); return S()['item']
def mash_idle(timeout=200, battles=True):
    """Advance text / auto-win battles until the field is idle for 4 polls."""
    t0 = time.time(); k = 0
    while time.time() - t0 < timeout:
        s = S()
        if s['battle'] and battles:
            autopilot(True); k = 0; time.sleep(0.5); continue
        autopilot(False)
        if s['idle'] and not s['battle']:
            k += 1
            if k >= 4: return s
            time.sleep(0.25); continue
        k = 0; tap(A, 0.12)
    raise RuntimeError('mash_idle timeout')
def hold(key, secs):
    poke(GKEYS, key.to_bytes(2, 'little')); time.sleep(secs); poke(GKEYS, b'\0\0')
def pos(): s = S(); return (mapname(s['group'], s['num']), s['x'], s['y'])

def menu_visible():
    """True when the battle action menu (FIGHT/BAG/POKeMON/RUN box, light) is on screen."""
    from PIL import Image
    p = jt.shot('_menu_probe', scale=3)
    im = Image.open(p).convert('RGB')
    return im.getpixel((640, 440))[0] > 200 and im.getpixel((300, 440))[0] < 120
def battle_to_menu(timeout=40):
    t0 = time.time()
    while time.time() - t0 < timeout:
        if menu_visible(): return True
        tap(A, 0.2); time.sleep(0.6)
    return False

def npc_responds(mapname_, pos_, face, secs=2.5):
    """Stand at pos_ facing `face`, press A: True when a script or battle starts (an NPC/legendary is still there)."""
    goto(mapname_, pos_[0], pos_[1], face); tap(A, 0.3)
    t0 = time.time(); hit = False
    while time.time() - t0 < secs:
        s = S()
        if s['battle'] or s['script']: hit = True; break
        time.sleep(0.15)
    return hit

def loc():
    """(mapGroup, mapNum) name from gSaveBlock1Ptr->location: valid even while the overworld callback is not running (HoF screen)."""
    p = u(peek(sym('gSaveBlock1Ptr'), 4), 0, 4); b = peek(p + 4, 2); return mapname(b[0], b[1])
