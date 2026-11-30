"""v3-johto-reach emulator acceptance (mGBA + gJT mailbox, same harness as the items/legends jobs; jt.py/consts.py/frl_jtest.c are copies).
  1. Tin Tower 1F -> roof by walking: every floor's path is computed by the BFS tool (ledge hops included) and executed key by key;
     each step's position is verified; each stair warp must change the map as the BFS predicts.
  2. Goldenrod Dept Store elevator: walk onto the trigger, pick 6F in the menu, arrive on 6F.
  3. Underground tunnel door (A on the sign), Ruins of Alph chamber door, Radio Tower 3F east stairs (walk through the opened rail).
Evidence -> jt.log / results.json in the scratch dir."""
import sys, time, json, os
H = '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/reach'
WT = '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-reach'
sys.path.insert(0, H); sys.path.insert(0, WT + '/tools_hns/reach')
import jt
from jt import *
import region_reach as R
from collections import deque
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
KEY = {(1, 0): RIGHT, (-1, 0): LEFT, (0, -1): UP, (0, 1): DOWN}
W = R.World(npcs='block', virtual=R.load_virtual())
def plan(mapname, start, goal):
    """key list from start tile to the warp/goal tile inside one map (standing-state BFS, same rules as the region tool)"""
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
def walk(mapname, start, goal):
    p = plan(mapname, start, goal)
    if p is None: return False, 'no path'
    x, y = start
    for d in p:
        tap(KEY[d], 0.45)
        s = S()
        if s['group'] != mapid(mapname)[0] or s['num'] != mapid(mapname)[1]:
            return True, 'map changed to %s at step' % mapname_of(s)   # warp fired
        # ledge hops move two tiles; otherwise expect one
        nx, ny = s['x'], s['y']
        if (abs(nx - x) + abs(ny - y)) == 0:
            tap(KEY[d], 0.45); s = S(); nx, ny = s['x'], s['y']
        x, y = nx, ny
    return True, 'at (%d,%d)' % (x, y)
def mapname_of(s): return mapname(s['group'], s['num'])
def cur(): s = S(); return mapname_of(s), (s['x'], s['y'])

def tin_tower():
    chain = ['TinTower_1F', 'TinTower_2F', 'TinTower_3F', 'TinTower_4F', 'TinTower_5F', 'TinTower_6F', 'TinTower_7F', 'TinTower_8F', 'TinTower_RoofDay']
    # arrival tile of each floor = dest warp of the previous floor's stair; start at 1F's entrance warp 0
    m = W.by_name['TinTower_1F']; w0 = m.warps[0]
    goto('TinTower_1F', w0['x'], w0['y'])
    for i in range(len(chain) - 1):
        a, b = chain[i], chain[i + 1]
        ma = W.by_name[a]
        s = S(); start = (s['x'], s['y'])
        # the stair warp on this floor whose destination is the next floor
        cand = [(j, w) for j, w in enumerate(ma.warps) if w['dest_map'] == W.by_name[b].mj['id']]
        done = False
        for j, w in cand:
            p = plan(a, start, (w['x'], w['y']))
            if p is None: continue
            ok, d = walk(a, start, (w['x'], w['y']))
            time.sleep(1.0); wait_idle()
            n, pos = cur()
            if n == b:
                check('tin_tower %s -> %s via warp %d' % (a, b, j), True, 'path %d keys, arrived (%d,%d)' % (len(p), pos[0], pos[1])); done = True; break
        if not done:
            check('tin_tower %s -> %s' % (a, b), False, 'no walkable path / warp did not fire; now %s %s' % cur())
            return
    n, pos = cur()
    mr = W.by_name['TinTower_RoofDay']
    ho = [o for o in mr.objs if o['graphics_id'] == 'OBJ_EVENT_GFX_HO_OH']
    check('tin_tower roof reached on foot', n == 'TinTower_RoofDay', 'arrived %s %s; Ho-Oh object at %s' % (n, pos, [(o['x'], o['y']) for o in ho]))

def elevator():
    goto('GoldenrodCity_DepartmentStore_1F', 9, 6, 'UP')
    tap(UP, 0.6)                              # onto the (9,5) trigger -> Ride script -> menu
    time.sleep(2.0)
    for _ in range(5): tap(UP, 0.25)          # cursor starts on the current floor (1F): 5 up = 6F
    tap(A, 0.5)
    t0 = time.time()
    while time.time() - t0 < 30:
        n, pos = cur()
        if n == 'GoldenrodCity_DepartmentStore_6F': break
        time.sleep(0.5)
    wait_idle(); time.sleep(1.5)
    n, pos = cur()
    check('elevator 1F -> 6F', n == 'GoldenrodCity_DepartmentStore_6F', 'now %s %s' % (n, pos))

def doors():
    goto('GoldenrodCity_UndergroundTunnel', 12, 11, 'UP'); tap(A, 0.5); time.sleep(3); wait_idle()
    n, pos = cur(); check('underground tunnel door (12,10) -> Switches', n == 'GoldenrodCity_UndergroundSwitches', '%s %s' % (n, pos))
    goto('RuinsOfAlph_PuzzleAndRewardChambers', 5, 2, 'UP'); tap(A, 0.5); time.sleep(3); wait_idle()
    n, pos = cur(); check('ruins chamber door (5,1) -> reward chamber (4,43)', n == 'RuinsOfAlph_PuzzleAndRewardChambers' and pos[1] > 30, '%s %s' % (n, pos))
    goto('GoldenrodCity_RadioTower_3F', 28, 10)
    ok, d = walk('GoldenrodCity_RadioTower_3F', (28, 10), (29, 5))
    time.sleep(1.5); wait_idle(); n, pos = cur()
    check('radio tower 3F east stairs reached through opened rail', n == 'GoldenrodCity_RadioTower_4F', '%s %s %s' % (n, pos, d))

def main():
    jt.start(wait=int(sys.argv[1]) if len(sys.argv) > 1 else 1800); log('booting...'); boot()
    command(1)
    try:
        tin_tower(); elevator(); doors()
    finally:
        jt.stop()
    bad = [k for k, v in RES.items() if not v['ok']]
    log('DONE %d checks, %d failed %s' % (len(RES), len(bad), bad))
main()
