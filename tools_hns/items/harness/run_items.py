"""v3-johto-items acceptance: item balls (pick up, bag count, gone after reload), hidden items, berry tree, rock smash. Evidence -> jt.log, results.json"""
import sys, time, json, os
H = '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/items'
WT = '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-items'
sys.path.insert(0, H)
import jt
from jt import *
from consts import val
os.chdir(WT)
RES = {}
WAIT = int(sys.argv[1]) if len(sys.argv) > 1 else 1800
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
def count(item):
    poke(GJT + 112, item.to_bytes(2, 'little')); time.sleep(0.5); return S()['item']
SEEN = []
def talk_until(timeout=60):
    t0 = time.time(); idle_n = 0; taps = 0
    while time.time() - t0 < timeout:
        s = S()
        if s['idle'] and not s['battle'] and taps > 2:
            idle_n += 1
            if idle_n >= 3: return True
            time.sleep(0.3); continue
        idle_n = 0
        txt = sv4()
        if txt and txt not in SEEN: SEEN.append(txt)
        tap(A, 0.15); taps += 1
    return False
def pickup(kind, mapn, tx, ty, stand, face, item, flagname):
    it = val(item); fl = val(flagname)
    goto(mapn, stand[0], stand[1], face)
    b0 = count(it); f0 = flag(fl)
    tap(A, 0.3); SEEN.clear(); talk_until()
    b1 = count(it); f1 = flag(fl)
    check('%s_pickup %s %s (%d,%d)' % (kind, mapn, item, tx, ty), b1 == b0 + 1 and f0 == 0 and f1 == 1, 'bag %d->%d flag %d->%d pages=%r' % (b0, b1, f0, f1, SEEN[:3]))
    # reload the map (warp to the same tile) and try again
    goto(mapn, stand[0], stand[1], face)
    tap(A, 0.3); SEEN.clear(); talk_until()
    b2 = count(it)
    check('%s_gone_after_reload %s (%d,%d)' % (kind, mapn, tx, ty), b2 == b1 and flag(fl) == 1, 'bag still %d after reload+A; flag=%d pages=%r' % (b2, flag(fl), SEEN[:2]))

def main():
    jt.start(wait=WAIT); log('booting...'); boot()
    command(1)
    try:
        pickup('ball', 'Route29', 55, 6, (55, 7), 'UP', 'ITEM_POTION', 'FLAG_JITEM_ROUTE29_01')
        pickup('ball', 'Route32', 10, 30, (10, 31), 'UP', 'ITEM_GREAT_BALL', 'FLAG_JITEM_ROUTE32_02')
        pickup('ball', 'UnionCave_1F', 7, 3, (7, 4), 'UP', 'ITEM_POTION', 'FLAG_JITEM_UNIONCAVE_1F_01')
        pickup('hidden', 'Route30', 37, 6, (37, 7), 'UP', 'ITEM_POTION', 'FLAG_JHID_ROUTE30_01')
        pickup('hidden', 'IlexForest', 25, 14, (25, 15), 'UP', 'ITEM_ETHER', 'FLAG_JHID_ILEXFOREST_01')
        pickup('tree', 'Route31', 16, 11, (16, 12), 'UP', 'ITEM_CHERI_BERRY', 'FLAG_JITEM_ROUTE31_T1')
        # rock smash with the PICKAXE: blocked before, open after
        for i in range(1, 7): command(4, val('FLAG_BADGE0%d_GET' % i))
        command(12, val('ITEM_PICKAXE'), 1, 1); time.sleep(0.5)
        goto('Route40', 16, 14, 'UP')
        tap(UP, 0.5); s = S(); blocked = (s['x'], s['y']) == (16, 14)
        tap(A, 0.3); SEEN.clear(); talk_until(90)
        goto_ok = True
        tap(UP, 0.6); s = S()
        check('rock_smash_pickaxe Route40 (16,13)', blocked and (s['x'], s['y']) == (16, 13), 'blocked_before=%s pos_after=(%d,%d) pages=%r' % (blocked, s['x'], s['y'], SEEN[:3]))
    finally:
        jt.stop()
    bad = [k for k, v in RES.items() if not v['ok']]
    log('DONE %d checks, %d failed %s' % (len(RES), len(bad), bad))
main()
