"""Seam walk: Route40<->Route41 (surfing) and Ecruteak<->Route37 (walking); records map/pos per step and gPaletteFade.active (fade) samples.
PORT=2521 python3 seam_walk.py"""
import sys, os
from ht import *
import jt, atexit
atexit.register(jt.stop)
sys.path.insert(0, '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-seam/tools_hns')
import check_map_edges as C, collections
ctx = C.Ctx()
CONN = {}
def info(n, x, y):
    W, H = ctx.size(n); l = ctx.layout(n); v = ctx.blocks(n)[y * W + x]; at = ctx.attrs.get(l, v & 0x3FF)
    return (v >> 10) & 3, ((at & 0x1FF) in C.SURF_BEHAVIORS) or ((at >> 9) & 0x1F) == 2
def step(n, x, y, d):
    """(map,x,y) after moving one tile in direction d (dx,dy), following connections; None if off-map with no connection"""
    dx, dy = d; nx, ny = x + dx, y + dy; W, H = ctx.size(n)
    if 0 <= nx < W and 0 <= ny < H: return n, nx, ny
    side = {(1, 0): 'right', (-1, 0): 'left', (0, 1): 'down', (0, -1): 'up'}[d]
    for c in ctx.maps[n].get('connections') or []:
        if c['direction'] != side: continue
        t = ctx.by_id.get(c['map']); off = int(c['offset']); tw, th = ctx.size(t)
        if side in ('up', 'down'):
            j = x - off
            if 0 <= j < tw: return t, j, (th - 1 if side == 'up' else 0)
        else:
            j = y - off
            if 0 <= j < th: return t, (tw - 1 if side == 'left' else 0), j
    return None
WARPS = {}
for _n, _m in ctx.maps.items():
    for _w in _m.get('warp_events') or []:
        _t = ctx.by_id.get(_w['dest_map'])
        if _t and ctx.maps[_t].get('map_type') in C.OUTDOOR and str(_w['dest_warp_id']).isdigit() and int(_w['dest_warp_id']) < len(ctx.maps[_t]['warp_events']):
            _d = ctx.maps[_t]['warp_events'][int(_w['dest_warp_id'])]
            WARPS[(_n, _w['x'], _w['y'])] = (_t, _d['x'], _d['y'])   # outdoor<->outdoor warps (Route 40 <-> Route 41 water seam)
def plan(start, goal_fn):
    par = {start: None}; q = collections.deque([start])
    while q:
        c = q.popleft()
        if goal_fn(c):
            p = []
            while par[c]: c0, d = par[c]; p.append(d); c = c0
            return p[::-1]
        for d in KEY:
            nx = step(c[0], c[1], c[2], d)
            if not nx or nx in par: continue
            col, wat = info(*nx)
            if col: continue
            if nx in WARPS:
                dest = WARPS[nx]
                if dest not in par: par[dest] = (c, d); q.append(dest)
                continue
            if not (wat or goal_fn(nx)): continue
            par[nx] = (c, d); q.append(nx)
    return None
SH = os.environ.get('SHOTS', H + '/shots'); os.makedirs(SH, exist_ok=True)
GPF = sym('gPaletteFade')
def fade(): return bool(peek(GPF, 8)[7] & 0x80)
TR = []
def wstep(key, tag):
    """one tap (autopilot keys on, as surf_route40.py); poll until idle, noting whether gPaletteFade ever ran"""
    s0 = S(); tap(key, 0.45); fd = fade(); seen = []; t1 = time.time()
    while time.time() - t1 < 60:
        s = S(); f = fade(); fd = fd or f
        seen.append((mname(s), s['x'], s['y'], s['idle'], f))
        if s['idle'] and not s['battle'] and not f: break
        tap(A, 0.15)
    s = S(); log('step', tag, mname(s0), (s0['x'], s0['y']), '->', mname(s), (s['x'], s['y']), 'fade', fd, 'script', s['script'], 'idle', s['idle']); TR.append((tag, mname(s0), (s0['x'], s0['y']), mname(s), (s['x'], s['y']), fd))
    return s, fd, seen
def run():
    jt.start(int(os.environ.get('PORT', '2521')))
    for _ in range(200):
        if S()['magic'] == 0x4A545354: break
        tap(A, 0.05); time.sleep(5.0)
    settle(); command(1)
    for f in range(1, 6): setflag('FLAG_BADGE0%d_GET' % f)
    command(43, val('SPECIES_LAPRAS'), 0, 0, 0, 0, 0); command(44, 0, val('MOVE_SURF'), val('MOVE_ICE_BEAM'), 0, 0)
    command(12, val('ITEM_TOOL_CASE'), 1, 0); command(41, 0)
    for t in ('ELAINE','SIMON','PAULA','RANDALL'): setflag(val('TRAINER_FLAGS_START + TRAINER_JR_%s' % t))
    # ---- Route 40 <-> 41 (surf)
    keys_on()
    goto('Route40', 14, 22, 'DOWN'); tap(A, 0.6); time.sleep(0.8); t0 = time.time()
    surfing = lambda: bool(peek(sym('gPlayerAvatar'), 1)[0] & 0x08)
    while not surfing() and time.time() - t0 < 40: tap(A, 0.3); time.sleep(0.4)
    keys_off(); settle(); shot(SH + '/dbg_pre_repel.png')
    for _k in range(6):
        try: command(10, val('VAR_REPEL_STEP_COUNT'), 250); break
        except RuntimeError as e: log('retry', e); shot(SH + '/dbg_stuck_%d.png' % _k); tap(B, 0.3); settle()
    keys_on()
    check('surf started on Route40', surfing(), str((S()['x'], S()['y']))); shot(SH + '/dbg_surf.png')
    # teleport-free: walk DOWN along x=14..; first get on the straight column. surf from (14,23) down column 14
    keys_on()
    s = S(); log('start', mname(s), s['x'], s['y'])
    crossed = None; n = 0; goal41 = lambda c: c[0] == 'Route41' and c[2] >= 6
    while n < 80:
        s = S(); cur = (mname(s), s['x'], s['y'])
        if goal41(cur): break
        p = plan(cur, goal41)
        if not p: log('no plan', cur); break
        s, fd, seen = wstep(KEY[p[0]], 'dn'); n += 1
        if TR[-1][1] != TR[-1][3]: crossed = TR[-1]; log('CROSS 40->41', TR[-1]); shot(SH + '/route40_to_41_after.png')
        if cur[0] == 'Route40' and cur[2] == 46: shot(SH + '/route40_near_seam.png')
    s = S(); shot(SH + '/route41_inside.png')
    check('Route40->Route41 crossing happened', crossed is not None, str(crossed))
    check('Route40->Route41 no fade', crossed is not None and not crossed[5], str([t for t in TR if t[1] != t[3]]))
    check('Route40->Route41 position continuous (x+25, y 51->0)', crossed is not None and crossed[4][1] == 0 and crossed[4][0] == crossed[2][0] + 25 and crossed[2][1] == 51, str(crossed))
    n = 0; back = None; goal40 = lambda c: c[0] == 'Route40' and c[2] <= 46
    while n < 60:
        s = S(); cur = (mname(s), s['x'], s['y'])
        if goal40(cur): break
        p = plan(cur, goal40)
        if not p: log('no plan back', cur); break
        s, fd, seen = wstep(KEY[p[0]], 'up'); n += 1
        if TR[-1][1] != TR[-1][3]: back = TR[-1]; log('CROSS 41->40', TR[-1]); shot(SH + '/route41_to_40_after.png')
    shot(SH + '/route40_back.png')
    check('Route41->Route40 crossing, no fade, continuous', back is not None and not back[5] and back[2][1] == 0 and back[4][1] == 51 and back[4][0] == back[2][0] - 25, str(back))
    log('TRACE', TR)
    # ---- Ecruteak <-> Route37 (walk)
    del TR[:]
    command(10, val('VAR_REPEL_STEP_COUNT'), 250); goto('EcruteakCity', 33, 50, 'DOWN'); keys_on(); shot(SH + '/ecruteak_before_arch.png')
    n = 0; cross = None
    while n < 30:
        s = S()
        if mname(s) == 'Route37' and s['y'] >= 3: break
        s, fd, seen = wstep(DOWN, 'dn'); n += 1
        if TR[-1][1] != TR[-1][3]: cross = TR[-1]; log('CROSS Ec->37', TR[-1]); shot(SH + '/ecruteak_to_37_after.png')
        if n == 3: shot(SH + '/ecruteak_arch.png')
        if TR[-1][2] == TR[-1][4]: log('blocked', TR[-1]); break
    shot(SH + '/route37_inside.png')
    check('Ecruteak->Route37 crossing, no fade, continuous', cross is not None and not cross[5] and cross[2][1] == 55 and cross[4][1] == 0 and cross[4][0] == cross[2][0] - 16, str(cross))
    n = 0; back = None
    while n < 30:
        s = S()
        if mname(s) == 'EcruteakCity' and s['y'] <= 52: break
        s, fd, seen = wstep(UP, 'up'); n += 1
        if TR[-1][1] != TR[-1][3]: back = TR[-1]; log('CROSS 37->Ec', TR[-1]); shot(SH + '/route37_to_ecruteak_after.png')
        if TR[-1][2] == TR[-1][4]:
            s, fd, seen = wstep(UP, 'up-retry')
            if TR[-1][1] != TR[-1][3]: back = TR[-1]; log('CROSS 37->Ec', TR[-1]); shot(SH + '/route37_to_ecruteak_after.png')
            if TR[-1][2] == TR[-1][4]: log('blocked', TR[-1]); break
    shot(SH + '/ecruteak_back.png')
    check('Route37->Ecruteak crossing, no fade, continuous', back is not None and not back[5] and back[2][1] == 0 and back[4][1] == 55 and back[4][0] == back[2][0] + 16, str(back))
    log('TRACE2', TR)
    # ---- control: a real warp must show a fade (validates the detector)
    del TR[:]
    goto('EcruteakCity', 39, 49, 'UP'); keys_on()
    for _ in range(4):
        s, fd, seen = wstep(UP, 'door'); log('control', TR[-1])
        if TR[-1][1] != TR[-1][3]: break
    check('control: Pokemon Center door warp shows fade (detector works)', TR[-1][5] and TR[-1][3] != 'EcruteakCity', str(TR[-1]))
if __name__ == '__main__':
    run()
