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
    settle(); command(2, g_, n_, x, y)
    t0 = time.time()
    while time.time() - t0 < 40:
        s = S()
        if s['magic'] == 0x4A545354 and s['group'] == g_ and s['num'] == n_ and s['idle'] and (s['x'], s['y']) == (x, y): break
        time.sleep(0.4)
    s = settle()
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
                if m2 is not m or ns: continue          # on foot only: Surf is started from the menu, not by walking into water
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
            time.sleep(1.0); settle(60)
            if (S()['group'], S()['num']) != gm: return True, 'map changed to %s after %d keys' % (mapname_of(S()), steps)
            stuck += 1
            if stuck > 6: return False, 'final key did not leave the map at %s' % (here,)
            continue
        if steps % 10 == 0:
            command(10, val('VAR_REPEL_STEP_COUNT'), 250); log('    ... %s %s after %d keys' % (mapname, here, steps))
        p = plan(mapname, here, goal)
        if not p: return False, 'no path from %s' % (here,)
        tap(KEY[p[0]], 0.3); steps += 1
        settle()
        s2 = S()
        if (s2['x'], s2['y']) == here and (s2['group'], s2['num']) == gm:
            stuck += 1
            if stuck > 8: return False, 'stuck at %s' % (here,)
        else: stuck = 0
    return False, 'step limit'
def settle(timeout=300, need=2):
    """A/B-mash trailing dialogue and fight (autopilot) any trainer battle until the field is idle again"""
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
                autopilot(True); tap(A, 0.15)       # A only: B backs out of the move menu the autopilot opened
            else:
                tap(B if int(time.time() * 2) % 2 else A, 0.15)
    raise RuntimeError('settle timeout at %s %s' % cur())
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
        s = S(); settle()
        log('  leg %s: %s -> %s ok=%s %s now %s %s' % (cur_map, goal, dst, ok, info, mapname_of(S()), (S()['x'], S()['y'])))
        assert ok and mapname_of(S()) == dst, (cur_map, e, info, cur())
        cur_map = dst
    return cur_map, None

def defeat_trainers(mapname):
    """set the defeated flag of every single-battle trainer of a map (the walk is about reach, not about winning the battles)"""
    import re
    txt = open(WT + '/data/maps/%s/scripts.inc' % mapname).read()
    ids = sorted(set(re.findall(r'trainerbattle_\w+ (TRAINER_\w+)', txt)))
    for t in ids:
        tid = val(t)
        fl = 0x500 + tid if tid < 768 else (0x1100 + tid - 768 if tid < 1792 else 0x1500 + tid - 1792)
        command(4, fl)
    log('  flagged %d %s trainers as beaten' % (len(ids), mapname))

def mauville():
    goto('SlateportCity_Harbor', 10, 13)
    defeat_trainers('Route110')
    cm, v = follow(('MauvilleCity', 22, 6), 'SlateportCity_Harbor')
    n, xy = cur()
    check('slateport_harbor_to_mauville', n == 'MauvilleCity', 'arrived %s %s (Harbor 10,13 -> Slateport -> Route 110 -> Mauville on foot)' % (n, xy))

def cable_car():
    # Route 112 side: walk the last stretch to the station door and ride
    goto('Route112_CableCarStation', 6, 7, 'UP')
    check('cable_car_station_up', cur()[0] == 'Route112_CableCarStation', 'standing %s in front of the attendant' % (cur()[1],))
    tap(A, 0.6); time.sleep(0.8)
    mash(lambda s: mapname_of(s) == 'MtChimney_CableCarStation' and s['idle'], A, 90)   # YES is the default cursor; mash A through the text
    s = settle()
    check('cable_car_ride_up', mapname_of(s) == 'MtChimney_CableCarStation' and (s['x'], s['y']) == (6, 7), 'arrived %s (%d,%d)' % (mapname_of(s), s['x'], s['y']))
    ok, info = walk('MtChimney_CableCarStation', (6, 10), None)
    ok, info = walk('MtChimney_CableCarStation', (6, 11), None)
    s = settle()
    check('mt_chimney_exit_to_mountain', mapname_of(s) == 'MtChimney', 'left the station onto %s (%d,%d): %s' % (mapname_of(s), s['x'], s['y'], info))
    # and back down
    goto('MtChimney_CableCarStation', 6, 7, 'UP')
    tap(A, 0.6); time.sleep(0.8)
    mash(lambda s: mapname_of(s) == 'Route112_CableCarStation' and s['idle'], A, 90)
    s = settle()
    check('cable_car_ride_down', mapname_of(s) == 'Route112_CableCarStation' and (s['x'], s['y']) == (6, 7), 'arrived %s (%d,%d)' % (mapname_of(s), s['x'], s['y']))

def stevens_cave():
    command(4, val('FLAG_SYS_GAME_CLEAR'))
    goto('MeteorFalls_1F_2R', 10, 3)       # not the target map: re-enter 1F through its warp so OnLoad runs
    s = settle()
    ok, info = walk('MeteorFalls_1F_2R', (10, 3), None)
    # 1F_2R warp 0 returns to 1F_1R (10,3); step out and back to trigger the OnLoad of 1F_1R
    goto('MeteorFalls_1F_1R', 4, 4)
    time.sleep(1.0)
    ok, info = walk('MeteorFalls_1F_1R', (4, 3), None)
    s = S()
    tap(UP, 0.5); settle(30)
    s = settle()
    check('stevens_cave_mouth_open', mapname_of(s) == 'MeteorFalls_StevensCave', 'walked north from (4,3): now %s (%d,%d)' % (mapname_of(s), s['x'], s['y']))

def trick_house():
    defeat_trainers('Route110_TrickHousePuzzle1')
    goto('Route110_TrickHousePuzzle1', 3, 17, 'UP')                     # the scroll sign is at (3,16)
    tap(A, 0.6); mash(lambda s: s['idle'] and not s['script'], A, 40)
    settle()
    command(11, 0, val('VAR_TRICK_HOUSE_SCROLL'))          # v3-trick-house: VAR_TRICK_HOUSE_SCROLL replaced FLAG_HREACH_TRICK1_OPEN
    check('trick_house_scroll_flag', S()['res'][1] == 1, 'scroll read: VAR_TRICK_HOUSE_SCROLL = 1')
    goto('Route110_TrickHousePuzzle1', 13, 2, 'UP')                     # the maze itself is Cut-tree work: walk the last tile
    tap(UP, 0.5); time.sleep(1.0); settle(30)
    s = settle()
    check('trick_house_door', mapname_of(s) == 'Route110_TrickHouseEnd', 'scroll read, stood at (13,2), north: now %s (%d,%d)' % (mapname_of(s), s['x'], s['y']))
    # and the entrance door sign from the other side
    goto('Route110_TrickHouseEntrance', 5, 2, 'UP')
    tap(A, 0.6); time.sleep(0.8)
    mash(lambda s: mapname_of(s) == 'Route110_TrickHousePuzzle1' and s['idle'], A, 60)
    s = settle()
    check('trick_house_entrance_door', mapname_of(s) == 'Route110_TrickHousePuzzle1', 'door sign (5,1) from (5,2), YES: now %s (%d,%d)' % (mapname_of(s), s['x'], s['y']))

def shoal_exit():
    goto('ShoalCave_LowTideEntranceRoom', 20, 29)
    tap(DOWN, 0.5); time.sleep(1.0)
    s = settle(30)
    check('shoal_cave_exit', mapname_of(s) == 'Route125', 'stepped down onto the (20,30) exit tile: now %s (%d,%d)' % (mapname_of(s), s['x'], s['y']))

def new_mauville():
    goto('NewMauville_Inside', 24, 36)
    for _ in range(3): tap(LEFT, 0.5)
    closed_x = S()['x']                                                    # blue barrier shut: the x=23 column is a wall
    goto('NewMauville_Inside', 30, 37)
    tap(DOWN, 0.5); time.sleep(0.8); settle(30)                             # blue button (30,38) -> blue barriers open, green shut
    ok, info = walk('NewMauville_Inside', (24, 36), None)                   # (closed-state plan is fine on the east side)
    for _ in range(3): tap(LEFT, 0.5)
    open_x = S()['x']
    check('new_mauville_button_opens_barrier', closed_x == 24 and open_x < 23, 'barrier shut: stuck at x=%d; after the blue button (30,38): walked west through the x=23 gap to x=%d (%s)' % (closed_x, open_x, info))

def surf_bridge():
    """Route 110: surf from the Slateport sea, across the flat bridge strip (x=25..28, elevation 15, walkable) into the east cove, land at (33,25) -
    the New Mauville door route. The key list is the region tool's own standing-state chain (res.par), so the tool's surf-over-flat rule is what is tested."""
    m = W.by_name['Route110']
    key = next(k for k in RESULT.par if k[0] == m.i and (k[1], k[2]) == (34, 26))
    chain = []
    while key is not None: chain.append(key); key = RESULT.par[key][0]
    chain = [k for k in chain[::-1] if k[0] == m.i]
    i0 = next(i for i, k in enumerate(chain) if k[4])
    start = chain[i0 - 1]
    for it in (251 - 0,):
        pass
    command(12, val('ITEM_LANTERN') + 4, 1, 1)           # the Raft (field tool for Surf)
    for n in range(1, 9): command(4, val('FLAG_BADGE0%d_GET' % n)) if n <= 5 else None
    defeat_trainers('Route110')
    goto('Route110', start[1], start[2])
    seq = chain[i0 - 1:]
    surfing = False; ok = True; log_ = []
    for a, b in zip(seq, seq[1:]):
        d = (b[1] - a[1], b[2] - a[2])
        if abs(d[0]) + abs(d[1]) != 1: continue
        if b[4] and not a[4] and not surfing:
            tap(KEY[d], 0.4); tap(A, 0.6); time.sleep(0.8)
            mash(lambda s: s['idle'] and not s['script'], A, 120)      # Want to surf? YES, the animation
            surfing = True
            s = S(); log_.append('surfing at %s' % ((s['x'], s['y']),))
            continue
        for _ in range(4):                                  # a first press in a new direction only turns the player
            tap(KEY[d], 0.4); settle(20)
            s = S()
            if (s['x'], s['y']) == (b[1], b[2]): break
        if (s['x'], s['y']) != (b[1], b[2]):
            ok = False; log_.append('stopped at %s wanted %s' % ((s['x'], s['y']), (b[1], b[2]))); break
    s = S()
    check('route110_surf_over_flat_bridge', ok and (s['x'], s['y']) == (34, 26), 'ended %s %s; %s' % (mapname_of(s), (s['x'], s['y']), '; '.join(log_)))

def flagset(name):
    command(11, val(name), 0); return S()['res'][0] == 1

def try_warp(name, wi, approach, key):
    """step onto warp `wi` of `name` from the neighbouring tile `approach` with `key`: on a plain tile it must NOT warp (FR's IsWarpMetatileBehavior)"""
    goto(name, approach[0], approach[1])
    tap(key, 0.5); time.sleep(1.0)
    try: settle(20)
    except Exception: pass
    n = mapname_of(S())
    check('plain_warp_tile_is_dead_%s_%d' % (name, wi), n == name, 'stepped %s onto the plain-tile warp %d of %s from %s: still on %s (confirms the strict warp model)' % ('key', wi, name, approach, n))

def plain_warps():
    """warps whose tile behaviour is 0x0 / 0x8 (not a door / arrow / ladder / cave-door): in the real engine they do not fire, so the tool must not count them"""
    try_warp('Route110_TrickHouseEntrance', 2, (5, 3), UP)
    try_warp('MtPyre_1F', 5, (19, 9), RIGHT)
    try_warp('EverGrandeCity_Hall1', 0, (5, 11), DOWN)

if __name__ == '__main__':
    only = sys.argv[1:] or ['mauville', 'cable_car', 'stevens_cave', 'trick_house']
    log('== v3-hoenn-reach emulator acceptance =='); jt.start(2349); boot()
    for n in only:
        try: globals()[n]()
        except Exception as ex:
            check(n + '_exception', False, repr(ex)[:300])
    log('RESULTS', json.dumps({k: v['ok'] for k, v in RES.items()}))
    jt.stop()
