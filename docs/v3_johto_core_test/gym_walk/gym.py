import sys, collections, json, os, time
src = open('/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-jcore/tools_hns/jcore/harness/run_tests.py').read()
exec(src.split('def main():')[0])
sys.path.insert(0, WT + '/tools_hns/jcore')
import jcore_reach as R, jcore_beh as B
GYMS = {'ecruteak': ('EcruteakCity_Gym', 'LAYOUT_ECRUTEAK_CITY_GYM'), 'blackthorn': ('BlackthornCity_Gym', 'LAYOUT_BLACKTHORN_CITY_GYM'), 'mahogany': ('MahoganyTown_Gym', 'LAYOUT_MAHOGANY_TOWN_GYM')}
DIRS = {'UP': (0, -1, UP), 'DOWN': (0, 1, DOWN), 'LEFT': (-1, 0, LEFT), 'RIGHT': (1, 0, RIGHT)}
BLOCKED = set()
def pause(tag):
    open(H + '/ev/PAUSE', 'w').write(tag); log('PAUSE', tag)
    while os.path.exists(H + '/ev/PAUSE'): time.sleep(0.5)
def model(mname, lid):
    m, lay, grid = R.load(mname); bh = B.behaviors(lid)
    w, h = lay['width'], lay['height']
    objs = {(o['x'], o['y']) for o in m['object_events']}
    warps = {(x['x'], x['y']) for x in m['warp_events']}
    return m, w, h, grid, bh, objs, warps
def plan(mname, lid, start, goal, objs, ice):
    m, w, h, grid, bh, _, warps = model(mname, lid)
    def ok(p): return 0 <= p[0] < w and 0 <= p[1] < h and not (grid[p[1]][p[0]] >> 10) & 3 and p not in objs
    def move(p, d):
        dx, dy, _k = DIRS[d]; n = (p[0]+dx, p[1]+dy)
        IMP = {'RIGHT':0x30,'LEFT':0x31,'UP':0x32,'DOWN':0x33}; OPP = {'RIGHT':'LEFT','LEFT':'RIGHT','UP':'DOWN','DOWN':'UP'}
        if not ok(n) or (p, d) in BLOCKED: return None
        while ice and bh[n] == 0x23:
            nn = (n[0]+dx, n[1]+dy)
            if not ok(nn): break
            n = nn
        return n
    prev = {start: None}; dq = collections.deque([start])
    while dq:
        p = dq.popleft()
        if p == goal: break
        for d in DIRS:
            n = move(p, d)
            if n and n not in prev: prev[n] = (p, d); dq.append(n)
    if goal not in prev: return None
    path = []; p = goal
    while prev[p]: p, d = prev[p]; path.append((d, None)); 
    path.reverse(); return path
def settle():
    last = None; k = 0
    while True:
        s = S(); cur = (s['x'], s['y'], s['idle'])
        if cur == last and s['idle'] and not s['battle']: k += 1
        else: k = 0
        last = cur
        if k >= 4: return s
        if s['battle']: time.sleep(0.4)
        elif not s['idle']:
            log('settle: tap A', s['x'], s['y'], s['script'], script_where()); tap(A, 0.2)
        else: time.sleep(0.15)
def walk(key, goalface='UP'):
    mname, lid = GYMS[key]
    m, w, h, grid, bh, objs, warps = model(mname, lid)
    ice = key == 'mahogany'
    leader = [o for o in m['object_events'] if o['script'].endswith(('Morty','Clair','Pryce'))][0]
    goal = (leader['x'], leader['y'] + 1); ent = (m['warp_events'][0]['x'], m['warp_events'][0]['y'])
    wait_idle(); g_, n_ = mapid(mname); command(2, g_, n_, ent[0], ent[1]); time.sleep(2); s = wait_idle()
    log(key, 'entered at', (s['x'], s['y']), 'goal', goal, 'ice', ice)
    pause(key + '_entrance')
    autopilot(True)
    trace = [(s['x'], s['y'])]; replans = 0; stuck = 0
    while (s['x'], s['y']) != goal:
        p = plan(mname, lid, (s['x'], s['y']), goal, objs, ice)
        if p is None: raise RuntimeError('no path from %s' % ((s['x'], s['y']),))
        d = p[0][0]; before = (s['x'], s['y']); log('step', before, d, 'planlen', len(p))
        k = DIRS[d][2]; tap(k, 0.05)
        s = settle()
        if (s['x'], s['y']) == before:
            tap(k, 0.05); s = settle()   # first tap may only turn
        after = (s['x'], s['y'])
        if after == before:
            BLOCKED.add((before, d)); stuck += 1; log('learned blocked', before, d)
            if stuck > 12: raise RuntimeError('stuck at %s going %s (%s)' % (before, d, mapname(s['group'], s['num'])))
        else: stuck = 0; trace.append(after)
        if (s['group'], s['num']) != (g_, n_): raise RuntimeError('left gym! now %s' % mapname(s['group'], s['num']))
    log(key, 'reached goal', goal, 'steps', len(trace) - 1, 'trace', trace)
    autopilot(False)
    command(3, FACE['UP']); time.sleep(0.5)
    pause(key + '_goal')
    tap(A, 0.3)
    t0 = time.time(); bat = False
    while time.time() - t0 < 30:
        s = S()
        if s['battle']: bat = True; break
        tap(A, 0.4)
    time.sleep(1.5); s = S(); log(key, 'battle started', bat, 'enemy', s['eFirst'] if bat else None, 'badges', s['badges'])
    pause(key + '_battle')
    return bat, trace
key = sys.argv[1]
jt.start()
try:
    boot()
    try:
        bat, trace = walk(key)
        check('gym_' + key, bat, 'walked %d steps to leader front, battle started=%s' % (len(trace)-1, bat))
    except Exception as e:
        check('gym_' + key, False, repr(e)); log('script_at', script_where()); pause(key + '_FAIL')
finally:
    json.dump(RES, open(H + '/ev/gym_%s.json' % key, 'w'), indent=1); jt.stop()
