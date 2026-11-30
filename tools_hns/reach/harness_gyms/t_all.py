from gw import *
which = sys.argv[1] if len(sys.argv) > 1 else ''
def pits_blocked(name):
    pp = json.load(open(WT + '/tools_hns/reach/puzzle_patches.json'))['maps'][name]
    m = W.by_name[name]
    for x, y in pp.get('block', []): m.col[y][x] = 1
    return m
def azalea():
    M = 'AzaleaTown_Gym'
    m = W.by_name[M]
    PADS = {(6,39):(11,27),(11,39):(16,27),(16,39):(6,27),(6,27):(16,39),(11,27):(6,39),(16,27):(11,39),
            (6,23):(6,11),(11,23):(16,11),(16,23):(11,11),(6,11):(6,23),(11,11):(16,23),(16,11):(11,23)}
    objs = {(o['x'], o['y']) for o in m.objs}
    def approach(pad):
        # a walkable non-object neighbour on the room side; returns (tile, key toward the pad)
        for (dx, dy) in ((0, 1), (0, -1), (-1, 0), (1, 0)):
            t = (pad[0] + dx, pad[1] + dy)
            if 0 <= t[0] < m.W and not m.col[t[1]][t[0]] and t not in objs and t not in PADS:
                # must be inside the same room (not across the wall rows 12/22/28/38)
                if abs(t[1] - pad[1]) <= 1 and m.col[pad[1] + (1 if dy >= 0 else -1) * 0][pad[0]] == 0:
                    return t, KEY[(-dx, -dy)]

    # 1. every ride from every pad
    for pad, dst in (PADS.items() if not os.environ.get('ROUTE_ONLY') else []):
        t, k = approach(pad)
        goto(M, t[0], t[1])
        command(3, {UP:2, DOWN:1, LEFT:3, RIGHT:4}[k]); time.sleep(0.3)
        press(k, 0.5)
        s = settle(60, 2.0)
        ok = (s['x'], s['y']) == dst and mapname_of(s) == M
        check('azalea ride %s -> %s' % (pad, dst), ok, 'arrived %s, idle=%s' % ((s['x'], s['y']), s['idle']))
    # 2. the real route: entrance -> leader
    goto(M, 11, 43)
    route = [((6, 39), (11, 27)), ((16, 23), (11, 11))]
    for pad, dst in route:
        ok, d = walk(M, pad, extra_block=list(PADS), stop_if=lambda h, dst=dst: h == dst)
        s = settle(60, 2.0)
        check('azalea walk to pad %s' % (pad,), (s['x'], s['y']) == dst, '%s ; now %s' % (d, (s['x'], s['y'])))
    # trainers on the way: Benny (17,26) and the twins fight when walked past; Bugsy (11,6)
    ok, d = walk(M, (11, 7), extra_block=list(PADS))
    check('azalea reach Bugsy', ok, d)
    check('azalea Bugsy badge', talk_leader('UP', 'FLAG_BADGE_JOHTO_HIVE', 'TRAINER_JOHTO_LEADER_BUGSY'), '')

def ecruteak():
    M = 'EcruteakCity_Gym'
    m = pits_blocked(M)
    goto(M, 10, 44)
    # 1. fall: walk up the hidden path to (10,40) then step left into a pit
    ok, d = walk(M, (10, 40))
    check('ecruteak walk hidden path to (10,40)', ok, d)
    command(3, FACE['LEFT']); time.sleep(0.3)
    press(LEFT, 0.5)
    s = settle(60, 2.0)
    check('ecruteak fall -> entrance', mapname_of(s) == M and (s['x'], s['y']) == (10, 43), 'at %s' % ((s['x'], s['y']),))
    # 2. the whole path to Morty
    ok, d = walk(M, (4, 5), maxkeys=600)
    check('ecruteak walk entrance -> Morty', ok, d)
    check('ecruteak Morty badge', talk_leader('UP', 'FLAG_BADGE_JOHTO_FOG', 'TRAINER_JOHTO_LEADER_MORTY'), '')
def mahogany():
    M = 'MahoganyTown_Gym'
    m = W.by_name[M]
    for fl in ('FLAG_BADGE_JOHTO_STORM',): command(4, val(fl))
    goto(M, 12, 27)
    ok, d = walk(M, (12, 5), maxkeys=600)
    check('mahogany walk (ice) entrance -> Pryce', ok, d)
    check('mahogany Pryce badge', talk_leader('UP', 'FLAG_BADGE_JOHTO_GLACIER', 'TRAINER_JOHTO_LEADER_PRYCE'), '')
def cianwood():
    M = 'CianwoodGym'
    goto(M, 10, 14)
    PUSHK = (UP, DOWN, LEFT, RIGHT); lastpos = [None]
    def keys(seq, label):
        for k in seq:
            press(k, 0.45)
            if k in PUSHK and pos() == lastpos[0]: press(k, 0.45)   # first press only turns / starts the push
            lastpos[0] = pos()
            if S()['battle']: ensure_battle_done(); settle()
        log(label, 'now at', pos())
    ok, d = walk(M, (4, 10), maxkeys=100)
    check('cianwood walk to west stairs', ok, d)
    ok, d = walk(M, (4, 8), maxkeys=100)
    check('cianwood up to row 8 (Yoshi fight)', ok, d)
    ok, d = walk(M, (8, 8), maxkeys=100)
    check('cianwood row 8 west end', ok, d)
    p = pos(); keys([RIGHT], 'face boulder')
    # activate Strength: A at (9,8) facing the boulder (10,8)
    command(3, FACE['RIGHT']); time.sleep(0.4)
    for _ in range(14): tap(A, 0.5)
    settle()
    command(11, val('FLAG_SYS_USE_STRENGTH'), 0)
    log('after strength prompt, pos', pos(), 'strength flag', S()['res'][0], sv4()[:80])
    keys([RIGHT], 'push boulder 1 east')
    check('cianwood boulder (10,8) pushed to (11,8)', pos() == (10, 8), 'player at %s' % (pos(),))
    keys([UP], 'to (10,7)')
    command(3, FACE['UP'])
    keys([UP], 'push boulder (10,6) north')
    check('cianwood boulder (10,6) pushed north', pos() == (10, 6), 'player at %s' % (pos(),))
    ok = True
    # west along row 6 to (5,6), up through the gap (5,5) into row 4
    keys([LEFT] * 5 + [UP, UP], 'row 6 west, up to row 4')
    check('cianwood reach row 4 west', pos() == (5, 4), 'player at %s' % (pos(),))
    keys([RIGHT] * 4, 'row 4 east to (9,4)')
    keys([RIGHT], 'push boulder (10,4) east')
    check('cianwood boulder (10,4) pushed to (11,4)', pos() == (10, 4), 'player at %s' % (pos(),))
    keys([UP], 'to (10,3)')
    check('cianwood at Chuck', pos() == (10, 3), 'player at %s' % (pos(),))
    check('cianwood Chuck badge', talk_leader('UP', 'FLAG_BADGE_JOHTO_STORM', 'TRAINER_JOHTO_LEADER_CHUCK'), '')
def blackthorn():
    M = 'BlackthornCity_Gym'
    m = W.by_name[M]
    pp = json.load(open(WT + '/tools_hns/reach/puzzle_patches.json'))['maps'][M]['set']
    import re
    txt = open(WT + '/data/maps/BlackthornCity_Gym/scripts.inc').read()
    def bridge(n):
        body = re.search(r'BlackthornCity_Gym_BuildBridge%d::\n(.*?)\treturn' % n, txt, re.S).group(1)
        return [(int(a), int(b), int(c, 16), 1 if d == 'TRUE' else 0) for a, b, c, d in re.findall(r'setmetatile (\d+), (\d+), (0x[0-9A-Fa-f]+), (TRUE|FALSE)', body)]
    def build(n):
        for x, y, mid, imp in bridge(n):
            m.mid[y][x] = mid; m.col[y][x] = imp
            m.beh[y][x] = R.kit.behavior(m.lay.pair, mid) or 0
    if not os.environ.get('BT_RESUME'): goto(M, 20, 57)
    stages = [(1, (20, 55)), (2, (18, 41)), (3, (25, 27)), (4, (20, 16))]
    for n, trig in stages:
        if os.environ.get('BT_RESUME') and n < int(os.environ['BT_RESUME']):
            build(n); continue
        ok, d = walk(M, trig, maxkeys=500)
        check('blackthorn walk to bridge-%d trigger %s' % (n, trig), ok, d)
        settle(20, 1.5)
        command(11, val('FLAG_BLACKTHORN_BRIDGE_%d' % n), 0)
        check('blackthorn bridge %d built (flag)' % n, S()['res'][0] == 1, '')
        build(n)
    ok, d = walk(M, (20, 6), maxkeys=500)
    check('blackthorn walk to Clair', ok, d)
    check('blackthorn Clair badge', talk_leader('UP', 'FLAG_BADGE_JOHTO_RISING', 'TRAINER_JOHTO_LEADER_CLAIR'), '')
def run(names):
    import traceback
    for w in names:
        try:
            {'azalea': azalea, 'ecruteak': ecruteak, 'mahogany': mahogany, 'cianwood': cianwood, 'blackthorn': blackthorn}[w]()
        except Exception as e:
            check(w + ' EXCEPTION', False, traceback.format_exc()[-400:].replace('\n', ' | '))
if __name__ == '__main__':
    try:
        boot_game()
        open(H + '/mypid', 'w').write(str(jt.proc.pid))
        run(which.split(','))
    finally:
        jt.stop()
