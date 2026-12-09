"""Trainer Hill acceptance run (headless mGBA through the gJT hook).  Usage: python3 run_thill.py [walk run lose elev levels shots]  (default all)
Evidence: H/results_thill.json, H/jt.log, screenshots in <worktree>/screens_thill/."""
import re, json, glob, collections, struct
from ht import *
import jt, atexit
atexit.register(jt.stop)
SRC = '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-thill'
SHOTS = SRC + '/screens_thill'; os.makedirs(SHOTS, exist_ok=True)
os.environ['TAG'] = 'thill'
WHICH = sys.argv[1:] or ['walk', 'run', 'elev', 'lose', 'levels']
V = lambda n: val(n)
ST, LO, HI, BEST, LAST, FROMEL = [V(n) for n in ('VAR_THILL_STATE', 'VAR_THILL_START_LO', 'VAR_THILL_START_HI', 'VAR_THILL_BEST', 'VAR_THILL_LAST', 'VAR_THILL_FROM_ELEVATOR')]
def var(v): command(11, 0, v); return S()['res'][1]
def setvar(v, x): command(10, v, x)
def bag(item):
    poke(GJT + 114, item.to_bytes(2, 'little')); time.sleep(0.4); return S()['item']
FIRST = V('TRAINER_THILL_FIRST'); IDS = list(range(FIRST, V('TRAINER_THILL_LAST') + 1))
def clear_trainers():
    for t in IDS: command(14, t)
def shot_(name): time.sleep(0.5); return shot(SHOTS + '/' + name + '.png')
def texts_during(secs=20, done=None):
    seen = []; t0 = time.time()
    while time.time() - t0 < secs:
        try:
            tx = text_read()
            if tx and (not seen or seen[-1] != tx): seen.append(tx)
        except Exception: pass
        if done and done(): break
        tap(A, 0.15)
    return seen
def face_and_talk(name, npc, secs=25):
    """walk next to npc tile, face it, press A, return seen texts"""
    nx, ny = npc
    cands = {(nx, ny + 1): 'UP', (nx, ny - 1): 'DOWN', (nx - 1, ny): 'RIGHT', (nx + 1, ny): 'LEFT'}
    ok, info = walk_to(name, set(cands), blocked={npc} | live_objs())
    s = S(); f = cands[(s['x'], s['y'])]
    command(3, FACE[f]); time.sleep(0.3); tap(A, 0.2)
    return texts_during(secs, lambda: S()['idle'] and not S()['script'])

jt.start(2481); jt.boot(); command(1); keys_on()
for i in range(8): setflag(V('FLAG_BADGE_JOHTO_FIRST') + i)
setflag(V('FLAG_SYS_GAME_CLEAR'))
def route_north_goal():
    g_ = grid(); return {(x, 0) for x in range(9, 14) if passable(g_, x, 0)}
def enter(floor_from=None): pass

if 'walk' in WHICH:
    goto('Route40', 11, 15); settle()
    ok, info = walk_to('Route40', {(11, 13)}); settle()
    check('walk: Route40 south gate door -> gate', mname(S()) == 'Gate_Route40_TrainerHill_Courtyard', mname(S()))
    ok, info = walk_to('Gate_Route40_TrainerHill_Courtyard', {(7, 1)}); settle()
    check('walk: gate north door -> Route40 north part', mname(S()) == 'Route40' and S()['y'] <= 6, '%s (%d,%d)' % (mname(S()), S()['x'], S()['y']))
    gs = route_north_goal(); log('route40 north candidates', sorted(gs))
    ok, info = walk_to('Route40', gs); check('walk: reach Route40 north edge', ok, info)
    s = S(); tap(UP, 0.6); settle(); s = S()
    check('walk: Route40 up connection -> courtyard', mname(s) == 'TrainerHill_Courtyard', '%s (%d,%d)' % (mname(s), s['x'], s['y']))
    shot_('courtyard')
    ok, info = walk_to('TrainerHill_Courtyard', {(12, 10)}); settle()
    s = S(); check('walk: courtyard door -> Entrance', mname(s) == 'TrainerHill_Entrance', mname(s)); shot_('entrance')
    # back out and in again through the real door
    ok, info = walk_to('TrainerHill_Entrance', {(9, 12)}); tap(UP, 0.4)
    ok, info = walk_to('TrainerHill_Entrance', {(9, 16), (10, 16)}); tap(DOWN, 0.6); settle()
    check('walk: Entrance exit -> courtyard', mname(S()) == 'TrainerHill_Courtyard', '%s %s (%d,%d)' % (mname(S()), info, S()['x'], S()['y']))
    # courtyard south edge goes back to Route 40
    ok, info = walk_to('TrainerHill_Courtyard', {(x, 45) for x in range(46)}); tap(DOWN, 0.6); settle()
    check('walk: courtyard south -> Route40', mname(S()) == 'Route40', mname(S()))

def start_run():
    goto('TrainerHill_Entrance', 9, 10); settle()
    ok, info = walk_to('TrainerHill_Entrance', {(9, 6)}, blocked=live_objs())
    texts = texts_during(40, lambda: var(ST) == 1)
    settle()
    return texts

ATTR = open(SRC + '/data/tilesets/secondary/hns_trainer_hill/metatile_attributes.bin', 'rb').read()
def is_ledge(g_, x, y):
    mid = blk(g_, x, y) & 0x3FF
    return 640 <= mid < 640 + len(ATTR) // 4 and (struct.unpack_from('<I', ATTR, (mid - 640) * 4)[0] & 0xFF) == 0x3B
def fbfs(g_, start, goals, blocked):
    par = {start: None}; q = collections.deque([start])
    while q:
        c = q.popleft()
        if c in goals:
            path = []
            while par[c]: p, d = par[c]; path.append(d); c = p
            return path[::-1]
        for d in KEY:
            n = (c[0] + d[0], c[1] + d[1])
            if is_ledge(g_, n[0], n[1]):
                if d == (0, 1):
                    n2 = (n[0], n[1] + 1)
                    if n2 not in par and n2 not in blocked and passable(g_, n2[0], n2[1]): par[n2] = (c, d); q.append(n2)
                continue
            if n in par or n in blocked: continue
            if n in goals or passable(g_, n[0], n[1]): par[n] = (c, d); q.append(n)
    return None
def walk_floor(name, goal, maxsteps=300):
    gm = mapid(name); steps = 0; stuck = 0; goals = set(goal)
    command(10, val('VAR_REPEL_STEP_COUNT'), 250)
    t_start = time.time()
    while steps < maxsteps and time.time() - t_start < 600:
        s = S()
        if (s['group'], s['num']) != gm: return True, 'left map -> %s' % mname(s)
        here = (s['x'], s['y'])
        p = fbfs(grid(), here, goals, live_objs() - {here})
        if not p: return False, 'no path from %s' % (here,)
        tap(KEY[p[0]], 0.4); steps += 1
        t1 = time.time()
        while time.time() - t1 < 150:
            s3 = S()
            if s3['idle'] and not s3['battle']: break
            tap(A, 0.15)
        time.sleep(0.25)
        s2 = S()
        if (s2['x'], s2['y']) == here and (s2['group'], s2['num']) == gm:
            stuck += 1
            if stuck > 8: return False, 'stuck at %s' % (here,)
        else: stuck = 0
    return False, 'step limit'

def climb(floor):
    """walk the current floor to the up stairs at (12,1) with forced wins; returns map after"""
    nm = 'TrainerHill_%dF' % floor
    for attempt in range(4):
        ok, info = walk_floor(nm, {(12, 1)})
        settle()
        if mname(S()) != nm: return mname(S())
    return mname(S())

if 'run' in WHICH:
    clear_trainers(); setvar(ST, 0); setvar(BEST, 0); setvar(LAST, 0)
    for f in ('FLAG_THILL_PRIZE_DONE', 'FLAG_THILL_PRIZE_RARE_CANDY', 'FLAG_THILL_PRIZE_PP_MAX', 'FLAG_THILL_PRIZE_SUN_STONE'): clrflag(f)
    # decline first
    goto('TrainerHill_Entrance', 9, 10); settle()
    ok, info = walk_to('TrainerHill_Entrance', {(9, 6)}, blocked=live_objs())
    time.sleep(1.0)
    for _ in range(60):
        tx = ''
        try: tx = text_read()
        except Exception: pass
        if 'fully healed' in tx.lower(): break
        tap(A, 0.3)
    time.sleep(1.5); tap(A, 0.3); time.sleep(2.5)
    time.sleep(0.5); tap(DOWN, 0.4); tap(A, 0.4)    # cursor to NO
    settle(); s = S()
    check('run: declining leaves no run active', var(ST) == 0, 'state=%d pos=(%d,%d)' % (var(ST), s['x'], s['y']))
    texts = start_run(); st = var(ST)
    check('run: entrance counter starts clock', st == 1, 'state=%d start=%d' % (st, var(LO) | (var(HI) << 16)))
    for t in texts[:6]: log('  text:', t)
    hp = S()['pHp']; mx = S()['pMax']; check('run: party healed at start', hp == mx, str(hp))
    ok, info = walk_to('TrainerHill_Entrance', {(9, 1)}, blocked=live_objs()); settle()
    check('run: Entrance -> 1F', mname(S()) == 'TrainerHill_1F', mname(S()))
    for f in (1, 2, 3, 4):
        nm = 'TrainerHill_%dF' % f
        if mname(S()) != nm: check('run: arrived on %s' % nm, False, mname(S())); break
        shot_('floor%d_arrive' % f)
        # gate test: stand on the gate tile with trainers undefeated
        if f in (3, 4):
            goto(nm, 12, 3); settle()
            before = tuple(command(17, t) or S()['res'][2] for t in IDS if (t - FIRST) // 2 == f - 1)
            if not any(before):
                ok_, i_ = walk_to(nm, {(12, 2)}, blocked=live_objs(), maxsteps=3)
                tx = texts_during(8, lambda: S()['idle'] and not S()['script'])
                s = S()
                check('run: %s stair gate blocks until both trainers beaten' % nm, any('still' in t for t in tx) and (s['x'], s['y']) != (12, 1), 'texts=%s pos=(%d,%d)' % (tx[:2], s['x'], s['y']))
            goto(nm, 2, 2); settle()
        nxt = climb(f)
        defeated = [bool(command(17, t) or S()['res'][2]) for t in IDS if (t - FIRST) // 2 == f - 1]
        check('run: %s both trainers beaten' % nm, all(defeated), str(defeated))
        want = 'TrainerHill_Roof' if f == 4 else 'TrainerHill_%dF' % (f + 1)
        check('run: %s stairs -> %s' % (nm, want), nxt == want, nxt)
    if mname(S()) == 'TrainerHill_Roof':
        shot_('roof_arrive')
        t0 = time.time()
        seen = face_and_talk('TrainerHill_Roof', (12, 7), secs=60)
        for t in seen: log('  roof text:', t)
        shot_('roof_prize')
        best, last = var(BEST), var(LAST)
        check('run: roof owner stops clock + records time', var(ST) == 0 and best > 0 and last == best, 'best=%ds last=%ds' % (best, last))
        counts = {n: (command(11, V(n), 0) or S()['res'][0]) for n in ('FLAG_THILL_PRIZE_RARE_CANDY', 'FLAG_THILL_PRIZE_PP_MAX', 'FLAG_THILL_PRIZE_SUN_STONE', 'FLAG_THILL_PRIZE_DONE')}
        items = (bag(V('ITEM_RARE_CANDY')), bag(V('ITEM_PP_MAX')), bag(V('ITEM_SUN_STONE')))
        log('prize flags', counts, 'items', items)
        check('run: prize given (3 Rare Candy, 2 PP Max, 1 Sun Stone)', all(counts.values()) and items[0] >= 3 and items[1] >= 2 and items[2] >= 1, '%s %s' % (counts, items))
        # second visit, same roof: no second prize, no state
        before = items
        seen = face_and_talk('TrainerHill_Roof', (12, 7), secs=30)
        items2 = (bag(V('ITEM_RARE_CANDY')), bag(V('ITEM_PP_MAX')), bag(V('ITEM_SUN_STONE')))
        check('run: prize only once (talk again)', items2 == before, '%s -> %s texts=%s' % (before, items2, seen[:2]))
        # leave & return, run again to the roof (teleport), slower time must not replace the best
        setvar(BEST, 1)
        goto('TrainerHill_Entrance', 9, 10); settle(); clear_trainers()
        start_run(); time.sleep(2)
        goto('TrainerHill_Roof', 12, 9); settle()
        seen = face_and_talk('TrainerHill_Roof', (12, 7), secs=40)
        items3 = (bag(V('ITEM_RARE_CANDY')), bag(V('ITEM_PP_MAX')), bag(V('ITEM_SUN_STONE')))
        check('run: second run records, prize not repeated, slower time keeps best', var(BEST) == 1 and var(LAST) >= 2 and var(ST) == 0 and items3 == before,
              'best=%d last=%d state=%d items=%s' % (var(BEST), var(LAST), var(ST), items3))
        log('second-run texts', seen)

if 'elev' in WHICH:
    setvar(ST, 0)
    goto('TrainerHill_Roof', 15, 6); settle()
    ok, info = walk_to('TrainerHill_Roof', {(15, 5)}, blocked=live_objs()); time.sleep(1.5)
    check('elev: roof door -> Elevator', mname(S()) == 'TrainerHill_Elevator', mname(S()))
    shot_('elevator')
    texts = texts_during(25, lambda: mname(S()) == 'TrainerHill_Entrance' and S()['idle'])
    settle(); s = S()
    check('elev: ride down arrives at reception hall and walks out of the counter door', mname(s) == 'TrainerHill_Entrance' and var(FROMEL) == 0, '%s (%d,%d) %s' % (mname(s), s['x'], s['y'], texts[:2]))
    # decline: stays on the roof
    goto('TrainerHill_Roof', 15, 6); settle(); walk_to('TrainerHill_Roof', {(15, 5)}, blocked=live_objs()); time.sleep(1.5)
    for _ in range(12):
        try:
            if 'return' in text_read().lower(): break
        except Exception: pass
        tap(A, 0.3)
    time.sleep(0.5); tap(DOWN, 0.4); tap(A, 0.5); settle(); time.sleep(1)
    check('elev: answering No returns to the roof', mname(S()) == 'TrainerHill_Roof', mname(S()))
    # early elevator during a run ends the run
    goto('TrainerHill_Entrance', 9, 10); settle(); clear_trainers(); start_run()
    check('elev: run active before early ride', var(ST) == 1, str(var(ST)))
    goto('TrainerHill_Roof', 15, 6); settle(); walk_to('TrainerHill_Roof', {(15, 5)}, blocked=live_objs()); time.sleep(1.5)
    tx = texts_during(40, lambda: mname(S()) == 'TrainerHill_Entrance' and S()['idle'] and not S()['script'] and var(ST) == 0)
    settle()
    check('elev: early ride ends the run (state 0, no record)', var(ST) == 0 and mname(S()) == 'TrainerHill_Entrance', '%s state=%d texts=%s' % (mname(S()), var(ST), tx[-2:]))

if 'lose' in WHICH:
    goto('TrainerHill_Entrance', 9, 10); settle(); clear_trainers(); setvar(ST, 0); start_run()
    check('lose: run active', var(ST) == 1, '')
    best0 = var(BEST)
    # walk out the door and come back: run is over
    ok, info = walk_to('TrainerHill_Entrance', {(9, 16), (10, 16)}); tap(DOWN, 0.6); settle()
    check('lose: walking out to the courtyard keeps run flagged until return', mname(S()) == 'TrainerHill_Courtyard' and var(ST) == 1, '%s state=%d' % (mname(S()), var(ST)))
    ok, info = walk_to('TrainerHill_Courtyard', {(12, 10)}); settle(10)
    tx = texts_during(20, lambda: var(ST) == 0 and S()['idle'] and not S()['script'])
    check('lose: coming back to reception ends the run', var(ST) == 0 and mname(S()) == 'TrainerHill_Entrance', 'state=%d texts=%s' % (var(ST), tx[:1]))
    # real loss: start, go to 1F, lose to the first trainer
    goto('TrainerHill_Entrance', 9, 10); settle(); start_run()
    keys_off(); goto('TrainerHill_1F', 11, 7); 
    poke(GKEYS, (0x4000).to_bytes(2, 'little'))
    t0 = time.time(); seen = False
    while time.time() - t0 < 120:
        s = S()
        if s['battle']: seen = True
        if seen and not s['battle']: break
        tap(A, 0.2)
    poke(GKEYS, (0).to_bytes(2, 'little')); settle(timeout=120)
    s = S(); log('after whiteout', mname(s))
    check('lose: whiteout moves player out of the hill, run still flagged', mname(s) not in ('TrainerHill_1F',) and var(ST) == 1, '%s state=%d' % (mname(s), var(ST)))
    keys_on()
    goto('TrainerHill_Entrance', 9, 10); settle(); time.sleep(1)
    tx = texts_during(20, lambda: var(ST) == 0 and S()['idle'] and not S()['script'])
    check('lose: next arrival at reception resets the run and trainers can be fought again', var(ST) == 0 and not command(17, FIRST) and not S()['res'][2], 'state=%d' % var(ST))

if 'levels' in WHICH:
    JC = open(SRC + '/src/johto_core.c').read()
    defn = lambda n: int(re.search(r'#define %s\s+(\d+)' % n, JC).group(1))
    BASE, GAP = defn('JOHTO_ACE_BASE'), defn('JOHTO_ROUTE_TRAINER_GAP')
    TRH = open(SRC + '/src/data/trainers_thill.h').read(); PTH = open(SRC + '/src/data/trainer_parties_thill.h').read()
    PEAKS = dict((a, int(b)) for a, b in re.findall(r'\{(TRAINER_THILL_\w+), (\d+)\}', open(SRC + '/src/data/route_peak_table.h').read()))
    allok = True; rows = []
    for i, tid in enumerate(IDS):
        tc = re.findall(r'\[(TRAINER_THILL_\w+)\]', TRH)[i]
        sy = re.search(r'\[%s\].*?ITEM_CUSTOM_MOVES\((\w+)\)' % tc, TRH, re.S).group(1)
        blk = re.search(r'%s\[\] = \{(.*?)\n\};' % sy, PTH, re.S).group(1)
        lv = [int(x) for x in re.findall(r'\.lvl = (\d+)', blk)]
        for nb in (0, 3, 8):
            for k in range(8): (setflag if k < nb else clrflag)(V('FLAG_BADGE_JOHTO_FIRST') + k)
            command(60, tid); r = S()['res']; got = r[:r[6]]
            d = BASE + nb + 1 - GAP - PEAKS[tc]
            want = [max(2, min(100, l + d)) for l in lv]
            if got != want: allok = False
            rows.append((tc, nb, got))
    for k in range(8): setflag(V('FLAG_BADGE_JOHTO_FIRST') + k)
    for r_ in rows: log('levels', r_)
    check('levels: every Thill trainer matches the Johto route rule at 0/3/8 badges', allok, '%d checks' % len(rows))

json.dump(RES, open(SRC + '/tools_hns/thill/thill_test_results.json', 'w'), indent=1)
print('PASS %d / %d' % (sum(1 for v in RES.values() if v['ok']), len(RES)))
for k, v in RES.items():
    if not v['ok']: print('FAIL', k, v['detail'])
