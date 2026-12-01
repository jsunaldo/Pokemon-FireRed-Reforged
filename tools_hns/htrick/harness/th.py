"""Trick House emulator helpers (private mGBA on port 2349 + the gJT mailbox of the reach harness: tools_hns/reach/harness/frl_jtest.c).
The scratch dir H (jt.py / consts.py / base.sav / clone build) is made by make_clone.sh like the other harnesses; see run_trick.py."""
import sys, time, json, os, re
H = os.environ.get('TRICK_H', '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/trick')
WT = '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-trick'
sys.path.insert(0, H)
import jt
from jt import *
from consts import val
os.chdir(WT)
KEY = {'u': UP, 'd': DOWN, 'l': LEFT, 'r': RIGHT}
RES = {}

def check(name, ok, detail=''):
    RES[name] = {'ok': bool(ok), 'detail': detail}
    log('%s %s %s' % ('PASS' if ok else 'FAIL', name, detail))
    json.dump(RES, open(H + '/results.json', 'w'), indent=1)

def mapname_of(s): return mapname(s['group'], s['num'])
def cur(): s = S(); return mapname_of(s), (s['x'], s['y'])

def settle(timeout=300, need=2):
    t0 = time.time(); k = 0
    while time.time() - t0 < timeout:
        s = S()
        if s['magic'] == 0x4A545354 and s['idle'] and not s['battle']:
            k += 1
            if k >= need: autopilot(False); return s
            time.sleep(0.2)
        else:
            k = 0
            if s['battle']:
                autopilot(True); tap(A, 0.15)
            else:
                tap(B if int(time.time() * 2) % 2 else A, 0.15)
    raise RuntimeError('settle timeout at %s %s' % cur())

def goto(name, x, y, face=None):
    g_, n_ = mapid(name)
    settle(); command(2, g_, n_, x, y)
    t0 = time.time()
    while time.time() - t0 < 40:
        s = S()
        if s['magic'] == 0x4A545354 and s['group'] == g_ and s['num'] == n_ and s['idle'] and (s['x'], s['y']) == (x, y): break
        time.sleep(0.4)
    s = settle()
    if face: command(3, FACE[face])
    time.sleep(0.3); return s

def flag(name): command(11, val(name), 0); return S()['res'][0] == 1
def var(name): command(11, 0, val(name)); return S()['res'][1]
def setvar(name, v): command(10, val(name), v)
def setflag(name): command(4, val(name))

def defeat_trainers(mapname_):
    txt = open(WT + '/data/maps/%s/scripts.inc' % mapname_).read()
    for t in sorted(set(re.findall(r'trainerbattle_\w+ (TRAINER_\w+)', txt))):
        tid = val(t)
        command(4, 0x500 + tid if tid < 768 else (0x1100 + tid - 768 if tid < 1792 else 0x1500 + tid - 1792))

def keys(seq, mapname_=None, wait=0.3):
    """press a string of u/d/l/r (one tap each, settle between); stops early when the map changes"""
    g0 = S()['group'], S()['num']
    for i, k in enumerate(seq):
        s0 = S()
        tap(KEY[k], wait); settle()
        s = S()
        if (s['group'], s['num']) != g0: return i + 1
    return len(seq)
