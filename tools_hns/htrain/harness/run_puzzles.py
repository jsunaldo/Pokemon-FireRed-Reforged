"""Live puzzle checks: Mauville barriers (switch toggling) and Petalburg doors, on the real game grid."""
import sys, os, time, json
H = '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/htrain'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ht import *
import jt
WHICH = sys.argv[1:] or ['mauville', 'petalburg']
jt.start(2351); boot(); command(1); time.sleep(1); set_badges(0)
for f in ('FLAG_SYS_GAME_CLEAR', 'FLAG_E4_ROUND2_CLEARED'): setflag(f)
keys_on()

if 'mauville' in WHICH:
    M = 'MauvilleCity_Gym'
    clrflag('FLAG_BADGE_HOENN_DYNAMO'); command(10, val('VAR_HGYM_STATE'), 0); clrflag('FLAG_HGYM_MAUVILLE_ALT')
    goto(M, 4, 19, 'UP')
    goal = {(5, 3)}
    BL = live_objs
    switches = [(4, 12), (3, 9), (0, 15), (8, 9)]
    pressed = []
    reach = False
    last = None
    def avoid(target=None): return BL() | {sw for sw in switches if sw != target}
    for rnd in range(10):
        s = S(); here = (s['x'], s['y'])
        p = bfs(grid(), here, goal, avoid())
        log('round', rnd, 'at', here, 'path_to_leader (no switch stepped)', 'YES %d' % len(p) if p else 'no')
        if not p:
            p = bfs(grid(), here, goal, BL())     # a route that has to cross a floor switch (toggles the barriers on the way)
            if p:
                log('route crosses a switch; walking it (walk_to re-plans every step)')
                ok, info = walk_to(M, goal, blocked=BL); reach = ok; log('walk', ok, info)
                if ok: break
                continue
        if p:
            ok, info = walk_to(M, goal, blocked=avoid); reach = ok; log('walk', ok, info)
            if ok: break
            continue
        cand = [(sw, bfs(grid(), here, {sw}, avoid(sw))) for sw in switches if sw != last]
        cand = [(sw, pp) for sw, pp in cand if pp]
        if not cand: log('no reachable switch'); break
        sw, pp = min(cand, key=lambda c: len(c[1]))
        ok, info = walk_to(M, {sw}, blocked=lambda sw=sw: avoid(sw)); pressed.append(sw); last = sw; log('stepped switch', sw, ok, info)
        time.sleep(1.5)
    check('Mauville: leader reachable (switches pressed: %s)' % pressed, reach, '')

if 'mauville' in WHICH:
    log('Mauville objects', sorted(BL()))

if 'petalburg' in WHICH:
    P = 'PetalburgCity_Gym'
    # all room guards beaten -> OnLoad opens every door
    for t in ('RANDALL', 'MARY', 'PARKER', 'ALEXIA', 'GEORGE', 'JODY', 'BERKE'):
        setflag(jt_flag) if False else None
    from jt import peek
    ids = {}
    import re
    for m in re.finditer(r'#define (TRAINER_HG_\w+)\s+(\d+)', open(WT + '/include/constants/opponents_hoenn.h').read()): ids[m.group(1)] = int(m.group(2))
    for t in ('RANDALL', 'MARY', 'PARKER', 'ALEXIA', 'GEORGE', 'JODY', 'BERKE'):
        tid = ids['TRAINER_HG_' + t]
        fl = 0x1100 + tid - 768 if tid < 1792 else 0x1500 + tid - 1792
        command(4, fl)
    goto(P, 4, 110, 'UP')
    # walk the door chain with real warpdoor scripts: stand in front of each door sign tile and press A
    info = json.load(open(WT + '/data/maps/PetalburgCity_Gym/map.json'))
    doors = {(b['x'], b['y']): b['script'].split('EventScript_')[-1] for b in info['bg_events'] if 'Door' in b['script']}
    log('doors', doors)
    g = grid()
    openn = sum(1 for (x, y) in [(6, 85), (7, 85), (1, 98), (2, 98), (6, 46), (7, 46), (1, 59), (2, 59), (1, 20), (7, 7)] if passable(g, x, y))
    check('Petalburg: entrance/room door tiles walkable after guards beaten (%d of 10 sampled)' % openn, openn == 10, '')
    # walk to the speed-room door and use it
    ok, inf = walk_to(P, {(1, 106)})
    log('at speed door front', ok, inf)
    command(3, FACE['UP']); tap(A, 0.3)
    t0 = time.time()
    while time.time() - t0 < 30 and S()['y'] > 100: tap(A, 0.3)
    s = S(); check('Petalburg: speed-room door script warps the player (y=%d)' % s['y'], s['y'] < 100, '')

if 'walkgyms' in WHICH:
    for nm, mp, tile in (('Rustboro', 'RustboroCity_Gym', (5, 3)), ('Dewford', 'DewfordTown_Gym', (4, 4)), ('Fortree', 'FortreeCity_Gym', (15, 3))):
        w = objs_of(mp)['warp_events'][0]
        goto(mp, w['x'], w['y'] - 1, 'UP')
        ok, info = walk_to(mp, tile, blocked=live_objs, maxsteps=300)
        check('%s gym: walked from the door to the leader tile %s (live grid, trainers fought on the way)' % (nm, tile), ok, info)
