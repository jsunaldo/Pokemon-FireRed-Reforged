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
from consts import val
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
    """closed loop: re-plan from the real position before every key (a swallowed key or a battle cannot desync the path)"""
    command(10, val('VAR_REPEL_STEP_COUNT'), 250)    # repel: no wild battles on the 0x0B indoor-encounter floors (party is Lv100)
    gm = mapid(mapname)
    stuck = 0; steps = 0; last = None
    while steps < 600:
        s = S()
        if (s['group'], s['num']) != gm:
            return True, 'map changed to %s after %d keys' % (mapname_of(s), steps)
        here = (s['x'], s['y'])
        if here == tuple(goal):
            return True, 'on goal tile after %d keys' % steps
        if steps % 40 == 0: command(10, val('VAR_REPEL_STEP_COUNT'), 250)
        p = plan(mapname, here, goal)
        if not p: return False, 'no path from %s' % (here,)
        tap(KEY[p[0]], 0.45); steps += 1
        try: wait_idle(1, 150)
        except Exception: pass
        s2 = S()
        if (s2['x'], s2['y']) == here and (s2['group'], s2['num']) == gm:
            stuck += 1                     # first press of a new direction only turns the player
            if stuck > 8: return False, 'stuck at %s' % (here,)
        else: stuck = 0
    return False, 'step limit'
def mapname_of(s): return mapname(s['group'], s['num'])
def cur(): s = S(); return mapname_of(s), (s['x'], s['y'])

ROUTE = {'TinTower_1F': 1, 'TinTower_2F': 1, 'TinTower_3F': 0, 'TinTower_4F': 1, 'TinTower_5F': 2, 'TinTower_6F': 1, 'TinTower_7F': 3, 'TinTower_8F': 7}
ARROW = {0x62: RIGHT, 0x63: LEFT, 0x64: UP, 0x65: DOWN}
def arrow_step(mapname, tile):
    m = W.by_name[mapname]
    if cur()[0] == mapname and m.beh[tile[1]][tile[0]] in ARROW:
        tap(ARROW[m.beh[tile[1]][tile[0]]], 0.6)

def reach_warps(name, start):
    """warp indices of map `name` that can be stepped on when starting at tile `start` (standing-state BFS, same rules as the region tool)"""
    m = W.by_name[name]
    st0 = (start[0], start[1], m.elev[start[1]][start[0]], False); seen = {st0}; q = deque([st0]); hit = set()
    while q:
        x, y, z, sf = q.popleft()
        for dxy, dn in R.DIRS:
            for r in W.try_move(m, x, y, z, sf, dxy, dn):
                m2, nx, ny, nz, ns = r
                if m2 is not m: continue
                if (nx, ny) in m.warp_at: hit.add(m.warp_at[(nx, ny)]); continue
                st = (nx, ny, nz, ns)
                if st not in seen: seen.add(st); q.append(st)
    return hit
def tin_route():
    """shortest chain of stair/panel warps from the 1F entrance to the roof: nodes = (map, arrival warp)"""
    def tower(n): return n.startswith('TinTower')
    start = ('TinTower_1F', 0)
    par = {start: None}; q = deque([start])
    while q:
        node = q.popleft(); mn, aw = node
        m = W.by_name[mn]; wp = m.warps[aw]
        for i in sorted(reach_warps(mn, (wp['x'], wp['y']))):
            w = m.warps[i]; dm = W.by_id.get(w['dest_map'])
            if dm is None or not tower(dm.name): continue
            nxt = (dm.name, int(w['dest_warp_id']))
            if nxt in par: continue
            par[nxt] = (node, i)
            if dm.name == 'TinTower_RoofDay': 
                path = []; c = nxt
                while par[c]: p, i2 = par[c]; path.append((p[0], i2, c)); c = p
                return path[::-1]
            q.append(nxt)
    return None

def tin_tower():
    route = tin_route()
    log('tin tower route (BFS over stair/panel warps): %s' % ' | '.join('%s w%d->%s w%d' % (a, j, c[0], c[1]) for a, j, c in route))
    m = W.by_name['TinTower_1F']; w0 = m.warps[0]
    goto('TinTower_1F', w0['x'], w0['y'])
    for (a, j, c) in route:
        ma = W.by_name[a]; w = ma.warps[j]
        wait_idle(); time.sleep(1.5)
        s = S(); assert mapname_of(s) == a, (mapname_of(s), a)
        ok = False
        for attempt in range(3):
            s = S()
            if mapname_of(s) != a: break
            walk(a, (s['x'], s['y']), (w['x'], w['y']))
            arrow_step(a, (w['x'], w['y']))
            time.sleep(1.0); wait_idle()
            if cur()[0] != a or cur()[1] != (s['x'], s['y']) and False: break
            if cur()[0] != a or (cur()[0] == a and cur()[1] != (w['x'], w['y'])): break
        n, pos = cur(); dw = W.by_name[c[0]].warps[c[1]]
        ok = (n == c[0] and pos == (dw['x'], dw['y'])) or (n == c[0] and c[0] == a)
        check('tin_tower %s warp %d -> %s (%d,%d)' % (a, j, c[0], dw['x'], dw['y']), n == c[0] and pos == (dw['x'], dw['y']), 'now %s %s' % (n, pos))
        if not (n == c[0]): return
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
    arrow_step('GoldenrodCity_RadioTower_3F', (29, 5))     # (29,5) is an east-arrow warp: press right
    time.sleep(1.5); wait_idle(); n, pos = cur()
    check('radio tower 3F east stairs reached through opened rail', n == 'GoldenrodCity_RadioTower_4F', '%s %s %s' % (n, pos, d))

def main():
    jt.start(wait=int(sys.argv[1]) if len(sys.argv) > 1 else 1800); log('booting...'); boot()
    command(1)
    autopilot(True)      # auto-fight any wild/trainer battle the walk triggers (party is Lv100)
    try:
        tin_tower()
        if not os.environ.get('ONLY_TIN'): elevator(); doors()
    finally:
        jt.stop()
    bad = [k for k, v in RES.items() if not v['ok']]
    log('DONE %d checks, %d failed %s' % (len(RES), len(bad), bad))
main()
