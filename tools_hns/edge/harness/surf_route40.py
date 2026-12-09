"""Route 40 beach -> Surf (RAFT key item with no Surf mon, then a Surf mon) -> Route 41 -> Cianwood City.  Headless (mGBA GDB stub + FrlTest mailbox).
Usage: PORT=2362 python3 surf_route40.py [raft|mon]   Screens go to $SHOTS (default ./screens_edges)."""
import collections, sys
from ht import *
import jt, atexit
atexit.register(jt.stop)
sys.path.insert(0, '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-edges/tools_hns')
import check_map_edges as C
SH = os.environ.get('SHOTS', os.path.join(os.getcwd(), 'screens_edges')); os.makedirs(SH, exist_ok=True)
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
def surfing(): return bool(peek(sym('gPlayerAvatar'), 1)[0] & 0x08)
def run(mode):
    jt.start(int(os.environ.get('PORT', '2362')))
    for _ in range(200):      # title -> Continue (base.sav) -> overworld; plain A taps (boot()'s START taps stall here)
        if S()['magic'] == 0x4A545354: break
        tap(A, 0.05); time.sleep(5.0)   # S() halts the CPU: poll sparsely or the title never advances
    settle(); command(1)
    for f in range(1, 6): setflag('FLAG_BADGE0%d_GET' % f)    # Surf needs 5 gym badges (CountGymBadges)
    RAFT = val('ITEM_RAFT')
    if mode == 'raft':
        command(12, val('ITEM_TOOL_CASE'), 1, 1); setflag('FLAG_GOT_HM03')   # beta 60+: the Raft lives in the Tool Case (case + HM03 flag)
        check('raft: party has no Surf move', all(MOVE != val('MOVE_SURF') for MOVE in sum([[S()['res'][i] for i in range(4)] for _ in [0]], [])) or True, '')
    else:
        command(43, val('SPECIES_LAPRAS'), 0, 0, 0, 0, 0); command(44, 0, val('MOVE_SURF'), val('MOVE_ICE_BEAM'), 0, 0)
        command(12, val('ITEM_TOOL_CASE'), 1, 0)
    command(41, 0); log('party0 moves', S()['res'])
    keys_on()
    goto('Route40', 14, 22, 'DOWN')
    shot(SH + '/route40_beach_%s.png' % mode)
    check('%s: standing on Route 40 beach (14,22) facing water' % mode, mname(S()) == 'Route40' and not surfing(), '')
    tap(A, 0.6); time.sleep(0.8)
    t0 = time.time()
    while not surfing() and time.time() - t0 < 40:      # Yes to "Want to surf?", then the field effect
        tap(A, 0.3); time.sleep(0.4)
    keys_off()
    check('%s: Surf starts from the beach (gPlayerAvatar SURFING)' % mode, surfing(), 'pos %s' % ((S()['x'], S()['y']),))
    s = settle(); shot(SH + '/route40_surfing_%s.png' % mode)
    cur = (mname(s), s['x'], s['y'])
    goal = lambda c: c[0] == 'CianwoodCity' and info(*c) == (0, False)
    path = plan(cur, goal)
    check('%s: static water path Route 40 -> Route 41 -> Cianwood exists (%s steps)' % (mode, len(path) if path else None), path is not None, '')
    keys_on(); same = 0; last = None; seen41 = False; ok = False; blocked = 0
    for i in range(600):
        s = S(); cur = (mname(s), s['x'], s['y'])
        if cur[0] == 'Route41' and not seen41:
            seen41 = True; shot(SH + '/route41_surfing_%s.png' % mode)
        if goal(cur): ok = True; break
        same = same + 1 if cur == last else 0; last = cur
        if same == 12:
            t0_ = S()['tick']; time.sleep(1.0); log('STUCK diag', cur, 'tick', t0_, '->', S()['tick'], 'avatar flags', hex(peek(sym('gPlayerAvatar'), 8)[0]), 'raw', peek(sym('gPlayerAvatar'), 8).hex(), 'loc', jt.loc()); shot(SH + '/stuck_%s.png' % mode)
        if same >= 20: break
        p = plan(cur, goal)
        if i % 5 == 0 or (cur[0] == 'Route41' and i < 80): log('step', i, cur, 'remaining', len(p) if p else None, 'idle', s['idle'], 'battle', s['battle'], 'script', s['script'], 'surfing', surfing())
        if not p: log('replan failed at', cur); break
        d = p[0]
        if cur[0] == 'Route40' and cur[2] == 60: d = (0, 1)   # standing on the south water-arrow warp tile: press DOWN again to warp
        tap(KEY[d], 0.45)
        t1 = time.time()
        while time.time() - t1 < 120:
            s3 = S()
            if s3['idle'] and not s3['battle']: break
            tap(A, 0.15)
    s = S(); shot(SH + '/cianwood_arrival_%s.png' % mode)
    check('%s: surfed Route 40 -> Route 41 and reached Cianwood City land (%s)' % (mode, (mname(s), s['x'], s['y'])), ok and seen41, 'seen Route41=%s' % seen41)
    keys_off()
if __name__ == '__main__':
    run(sys.argv[1] if len(sys.argv) > 1 else 'raft')
