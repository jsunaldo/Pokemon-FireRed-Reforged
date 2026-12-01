"""v3-hoenn-reach emulator acceptance (mGBA on port 2349 + the gJT mailbox of frl_jtest.c; jt.py / consts.py live in the scratch dir H).
  1. Slateport harbor arrival -> Route 110 -> Mauville City, on foot: legs come from the region tool's own path (res.path), each leg is walked
     key by key with a closed-loop re-plan from the real tile (same BFS rules as region_reach.py), every arrival tile verified.
  2. Route 112 cable car: the Route 112 attendant (A, YES) -> Mt. Chimney station; walk out of the station into Mt. Chimney.
  3. One previously-unreached map after its fix: Steven's Cave (Meteor Falls 1F, mouth opened by the restored OnLoad) and the Trick House exit (scroll door).
Evidence -> jt.log / results.json in H, copied to evidence_hoenn.log."""
import sys, time, json, os
H = '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/hreach'
WT = '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-hreach'
sys.path.insert(0, H); sys.path.insert(0, WT + '/tools_hns/reach')
import jt
from jt import *
from consts import val
import region_reach as R
from collections import deque
os.chdir(WT)
R.set_region('hoenn')
RES = {}
def check(name, ok, detail=''):
    RES[name] = {'ok': bool(ok), 'detail': detail}
    log('%s %s %s' % ('PASS' if ok else 'FAIL', name, detail))
    json.dump(RES, open(H + '/results.json', 'w'), indent=1)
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
ARROW = {0x62: RIGHT, 0x63: LEFT, 0x64: UP, 0x65: DOWN}
KEY = {(1, 0): RIGHT, (-1, 0): LEFT, (0, -1): UP, (0, 1): DOWN}
VIRT = R.load_virtual(True)
W = R.World(npcs='block', virtual=VIRT)
RESULT = W.run([R.START])

def plan(mapname, start, goal):
    """key list from start tile to goal tile inside one map (standing-state BFS, the region tool's own try_move)"""
    m = W.by_name[mapname]
    e = m.elev[start[1]][start[0]]
    st0 = (start[0], start[1], 3 if e in (0, 15) else e, False)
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
def walk(mapname, goal, final=None):
    """closed loop to `goal`; `final` = direction pressed once on the goal tile (door / map edge)"""
    command(10, val('VAR_REPEL_STEP_COUNT'), 250)
    gm = mapid(mapname); stuck = 0; steps = 0
    while steps < 700:
        s = S()
        if (s['group'], s['num']) != gm: return True, 'map changed to %s after %d keys' % (mapname_of(s), steps)
        here = (s['x'], s['y'])
        if here == tuple(goal):
            if final is None:
                if tuple(goal) in W.by_name[mapname].warp_at:      # a warp tile: give the transition a moment to fire
                    mb = W.by_name[mapname].beh[goal[1]][goal[0]]
                    if mb in ARROW: tap(ARROW[mb], 0.5)            # arrow warps fire on the direction key, not on arrival
                    for _ in range(12):
                        time.sleep(0.5)
                        if (S()['group'], S()['num']) != gm: return True, 'map changed to %s after %d keys' % (mapname_of(S()), steps)
                return True, 'on goal tile after %d keys' % steps
            tap(final, 0.5); steps += 1
            try: wait_idle(1, 20)
            except Exception: pass
            if (S()['group'], S()['num']) != gm: return True, 'map changed to %s after %d keys' % (mapname_of(S()), steps)
            stuck += 1
            if stuck > 6: return False, 'final key did not leave the map at %s' % (here,)
            continue
        if steps % 40 == 0: command(10, val('VAR_REPEL_STEP_COUNT'), 250)
        p = plan(mapname, here, goal)
        if not p: return False, 'no path from %s' % (here,)
        tap(KEY[p[0]], 0.45); steps += 1
        try: wait_idle(1, 150)
        except Exception: pass
        s2 = S()
        if (s2['x'], s2['y']) == here and (s2['group'], s2['num']) == gm:
            stuck += 1
            if stuck > 8: return False, 'stuck at %s' % (here,)
        else: stuck = 0
    return False, 'step limit'
def leg_exit(src, entry):
    """(goal tile, final key) in `src` for one entry of RESULT.path()"""
    m = W.by_name[src]
    if entry.startswith('warp '):
        wi = int(entry.split('#')[1].split(' ')[0]); wp = m.warps[wi]; x, y = wp['x'], wp['y']
        if m.col[y][x]: return (x, y + 1), UP        # door tile: face north into it
        return (x, y), None
    # conn A -> B(x,y): find the edge tile of A whose neighbour resolves to B(x,y)
    dst = entry.split('-> ')[1]; dn, rest = dst.split('('); bx, by = [int(v) for v in rest.rstrip(')').split(',')]
    for y in range(-1, m.H + 1):
        for x in range(-1, m.W + 1):
            if 0 <= x < m.W and 0 <= y < m.H: continue
            r = W.resolve(m, x, y)
            if r and r[0].name == dn and (r[1], r[2]) == (bx, by):
                gx, gy = min(max(x, 0), m.W - 1), min(max(y, 0), m.H - 1)
                return (gx, gy), (UP if y < 0 else DOWN if y >= m.H else LEFT if x < 0 else RIGHT)
    raise KeyError(entry)

def follow(target, start_map):
    path = RESULT.path(*target)
    cur_map = start_map
    for e in path:
        if e.startswith('virtual '): return cur_map, e
        goal, fin = leg_exit(cur_map, e)
        ok, info = walk(cur_map, goal, fin)
        dst = e.split('-> ')[1].split('(')[0]
        s = S(); wait_idle()
        log('  leg %s: %s -> %s ok=%s %s now %s %s' % (cur_map, goal, dst, ok, info, mapname_of(S()), (S()['x'], S()['y'])))
        assert ok and mapname_of(S()) == dst, (cur_map, e, info, cur())
        cur_map = dst
    return cur_map, None

def mauville():
    goto('SlateportCity_Harbor', 10, 13)
    cm, v = follow(('MauvilleCity', 22, 6), 'SlateportCity_Harbor')
    n, xy = cur()
    check('slateport_harbor_to_mauville', n == 'MauvilleCity', 'arrived %s %s (Harbor 10,13 -> Slateport -> Route 110 -> Mauville on foot)' % (n, xy))

def cable_car():
    # Route 112 side: walk the last stretch to the station door and ride
    goto('Route112_CableCarStation', 6, 7, 'UP')
    check('cable_car_station_up', cur()[0] == 'Route112_CableCarStation', 'standing %s in front of the attendant' % (cur()[1],))
    tap(A, 0.6); time.sleep(0.8)
    mash(lambda s: mapname_of(s) == 'MtChimney_CableCarStation' and s['idle'], A, 90)   # YES is the default cursor; mash A through the text
    s = wait_idle()
    check('cable_car_ride_up', mapname_of(s) == 'MtChimney_CableCarStation' and (s['x'], s['y']) == (6, 7), 'arrived %s (%d,%d)' % (mapname_of(s), s['x'], s['y']))
    ok, info = walk('MtChimney_CableCarStation', (6, 10), None)
    ok, info = walk('MtChimney_CableCarStation', (6, 11), None)
    s = wait_idle()
    check('mt_chimney_exit_to_mountain', mapname_of(s) == 'MtChimney', 'left the station onto %s (%d,%d): %s' % (mapname_of(s), s['x'], s['y'], info))
    # and back down
    goto('MtChimney_CableCarStation', 6, 7, 'UP')
    tap(A, 0.6); time.sleep(0.8)
    mash(lambda s: mapname_of(s) == 'Route112_CableCarStation' and s['idle'], A, 90)
    s = wait_idle()
    check('cable_car_ride_down', mapname_of(s) == 'Route112_CableCarStation' and (s['x'], s['y']) == (6, 7), 'arrived %s (%d,%d)' % (mapname_of(s), s['x'], s['y']))

def stevens_cave():
    command(4, val('FLAG_SYS_GAME_CLEAR'))
    goto('MeteorFalls_1F_2R', 10, 3)       # not the target map: re-enter 1F through its warp so OnLoad runs
    s = wait_idle()
    ok, info = walk('MeteorFalls_1F_2R', (10, 3), None)
    # 1F_2R warp 0 returns to 1F_1R (10,3); step out and back to trigger the OnLoad of 1F_1R
    goto('MeteorFalls_1F_1R', 4, 4)
    time.sleep(1.0)
    ok, info = walk('MeteorFalls_1F_1R', (4, 3), None)
    s = S()
    tap(UP, 0.5); wait_idle(2, 30)
    s = wait_idle()
    check('stevens_cave_mouth_open', mapname_of(s) == 'MeteorFalls_StevensCave', 'walked north from (4,3): now %s (%d,%d)' % (mapname_of(s), s['x'], s['y']))

def trick_house():
    goto('Route110_TrickHousePuzzle1', 3, 17, 'UP')                     # the scroll sign is at (3,16)
    tap(A, 0.6); mash(lambda s: s['idle'] and not s['script'], A, 40)
    wait_idle()
    ok, info = walk('Route110_TrickHousePuzzle1', (13, 2), None)
    tap(UP, 0.5); wait_idle(2, 30)
    s = wait_idle()
    check('trick_house_door', mapname_of(s) == 'Route110_TrickHouseEnd', 'read the scroll, walked to (13,2) and north: now %s (%d,%d); walk: %s' % (mapname_of(s), s['x'], s['y'], info))

def try_warp(name, wi, approach, key, expect):
    """step onto warp `wi` of `name` from the neighbouring tile `approach` with `key`; the map must change to `expect`"""
    goto(name, approach[0], approach[1])
    tap(key, 0.5); time.sleep(1.0)
    try: wait_idle(2, 20)
    except Exception: pass
    n = mapname_of(S())
    check('step_on_warp_%s_%d' % (name, wi), n == expect, 'stepped %s onto %s warp %d from %s: now %s' % (key, name, wi, approach, n))

def plain_warps():
    """warps whose tile behaviour is 0x0 / 0x8 (not a door / arrow / ladder / cave-door): does stepping on them warp in the real engine?"""
    try_warp('Route110_TrickHouseEntrance', 2, (5, 3), UP, 'Route110_TrickHousePuzzle1')
    try_warp('MtPyre_1F', 5, (19, 9), RIGHT, 'MtPyre_2F')
    try_warp('EverGrandeCity_Hall1', 0, (5, 11), DOWN, 'EverGrandeCity_SidneysRoom')

if __name__ == '__main__':
    only = sys.argv[1:] or ['mauville', 'cable_car', 'stevens_cave', 'trick_house']
    log('== v3-hoenn-reach emulator acceptance =='); jt.start(2349); boot()
    for n in only:
        try: globals()[n]()
        except Exception as ex:
            check(n + '_exception', False, repr(ex)[:300])
    log('RESULTS', json.dumps({k: v['ok'] for k, v in RES.items()}))
    jt.stop()
