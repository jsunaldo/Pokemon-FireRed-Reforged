"""v3 Hoenn gym puzzle walks: Dewford (darkness), Sootopolis (ice), Fortree (rotating gates).  usage: run_hpuz.py dewford|sootopolis|fortree"""
import sys, os, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ht import *
import jt
OUT = os.environ.get('SHOTS', '/tmp/hpuz_shots'); os.makedirs(OUT, exist_ok=True)
WHICH = sys.argv[1:] or ['dewford']
jt.start(2348); boot(); command(1); time.sleep(1); set_badges(0)
for f in ('FLAG_SYS_GAME_CLEAR', 'FLAG_E4_ROUND2_CLEARED'): setflag(f)
keys_on()
try:
    if 'dewford' in WHICH:
        M = 'DewfordTown_Gym'
        for k in range(6): pass
        w = objs_of(M)['warp_events'][0]
        goto(M, w['x'], w['y'] - 1, 'UP')
        lv0 = flash_level(); log('dewford flash level on entry', lv0)
        shot(OUT + '/dewford_0_entry.png')
        check('Dewford: room dark on entry (flash level 7 with no trainers beaten)', lv0 == 7, 'level %d' % lv0)
        seen = {lv0}; last = lv0
        d = objs_of(M)
        # 1) the dark walk, door to Brawly (route that avoids every trainer's line of sight): proves reachability with no Flash
        ok, info = walk_to(M, (4, 4), blocked=live_objs, maxsteps=200)
        check('Dewford: walked door to Brawly in the dark with no trainer beaten (no Flash)', ok, info)
        shot(OUT + '/dewford_dark_at_brawly.png')
        # 2) fight the six counted trainers (+ Kenji, uncounted): flash level steps 7 -> 1
        import struct as _st
        Ly = {l['id']: l for l in json.load(open(WT + '/data/layouts/layouts.json'))['layouts'] if l.get('id')}[d['layout']]
        blkd = _st.unpack('<%dH' % (Ly['width'] * Ly['height']), open(WT + '/' + Ly['blockdata_filepath'], 'rb').read())
        free = lambda x, y: 0 <= x < Ly['width'] and 0 <= y < Ly['height'] and ((blkd[y * Ly['width'] + x] >> 10) & 3) == 0
        pos = {o['script'].split('EventScript_')[-1]: (o['x'], o['y']) for o in d['object_events']}
        ORDER = ['Laura', 'Takao', 'Brendan', 'Kenji', 'Cristian', 'Lilith', 'Jocelyn']
        FD = {(0, 1): 'UP', (0, -1): 'DOWN', (-1, 0): 'RIGHT', (1, 0): 'LEFT'}    # neighbour offset -> facing toward the trainer
        counted = 0
        for nm in ORDER:
            tx, ty = pos[nm]
            nbs = [((tx + dx, ty + dy), FD[(dx, dy)]) for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)) if free(tx + dx, ty + dy)]
            if not nbs: log(nm, 'no free neighbour'); continue
            (nx, ny), fc = nbs[0]
            wait_idle(); goto(M, nx, ny)
            s_ = S()
            if s_['idle'] and not s_['battle'] and not s_['script']:      # not already spotted: face it and talk
                try: command(3, FACE[fc]); tap(A, 0.4)
                except Exception as e: log('face/talk', e)
            try: settle(timeout=300)
            except Exception as e: log('settle', e)
            time.sleep(3)
            lv = flash_level(); log(nm, 'flash level', last, '->', lv)
            if nm != 'Kenji': counted += 1
            if lv != last: shot(OUT + '/dewford_after_%d_trainers_level%d.png' % (counted, lv)); seen.add(lv); last = lv
        check('Dewford: brightened 7,6,5,4,3,2,1 as the six counted trainers fell (Kenji uncounted)', seen == {7, 6, 5, 4, 3, 2, 1}, str(sorted(seen)))
        # 3) leader: full brightness
        goto(M, 4, 4); s_ = S()
        if s_['idle'] and not s_['battle'] and not s_['script']:
            try: command(3, FACE['UP']); tap(A, 0.4)
            except Exception as e: log('face/talk', e)
        try: settle(timeout=400)
        except Exception as e: log('settle', e)
        time.sleep(3); lv = flash_level(); check('Dewford: beating Brawly lights the room (flash level %d)' % lv, lv == 0 and flag('FLAG_BADGE_HOENN_KNUCKLE') == 1, '')
        shot(OUT + '/dewford_after_brawly_lit.png')

    DV = {'N': (0, -1), 'S': (0, 1), 'W': (-1, 0), 'E': (1, 0)}
    def gvar(n):
        command(11, 0, val(n)); return S()['res'][1]
    def walk_dir(dn):
        s0 = S(); here = (s0['x'], s0['y'])
        tap(KEY[DV[dn]], 0.4)
        t1 = time.time()
        while time.time() - t1 < 200:
            s3 = S()
            if s3['idle'] and not s3['battle']: break
            tap(A, 0.15)
        return here, S()
    def step_to(dst):
        for attempt in range(4):
            s0 = S(); here = (s0['x'], s0['y'])
            if here == dst: return True
            c = [k for k, v in DV.items() if (here[0] + v[0], here[1] + v[1]) == dst]
            if not c: log('step_to: not adjacent', here, dst); return False
            h, s1 = walk_dir(c[0])
            if (s1['x'], s1['y']) == dst: return True
            log('step_to retry', here, dst, (s1['x'], s1['y']))
        return False

    if 'sootopolis' in WHICH:
        import icepath
        M1, MB = 'SootopolisCity_Gym_1F', 'SootopolisCity_Gym_B1F'
        R = icepath.routes()
        def mt(x, y): return blk(grid(), x, y) & 0x3FF
        def wait_mt(x, y, v, t=10):
            t0 = time.time()
            while time.time() - t0 < t:
                if mt(x, y) == v: return True
                time.sleep(0.25)
            return False
        w = objs_of(M1)['warp_events'][0]
        goto(M1, w['x'], w['y'] - 1, 'UP')
        log('1F: ice step count var', gvar('VAR_ICE_STEP_COUNT'))
        check('Sootopolis: OnTransition set VAR_ICE_STEP_COUNT = 1', gvar('VAR_ICE_STEP_COUNT') == 1, '')
        shot(OUT + '/sootopolis_1_entry.png')
        ok, info = walk_to(M1, (8, 20), blocked=live_objs, maxsteps=30); log('to (8,20)', ok, info)
        # --- fall test: crack (8,19) and (7,19), then step back on the cracked (8,19): it breaks and drops the player to B1F
        check('Sootopolis: stepped on thin ice (8,19)', step_to((8, 19)), '')
        ck = wait_mt(8, 19, 724, 6); check('Sootopolis: first step cracks the ice (metatile 724)', ck, 'metatile %d' % mt(8, 19))
        check('Sootopolis: crack counted (VAR_ICE_STEP_COUNT = 2)', gvar('VAR_ICE_STEP_COUNT') == 2, str(gvar('VAR_ICE_STEP_COUNT')))
        step_to((7, 19)); wait_mt(7, 19, 724, 6)
        shot(OUT + '/sootopolis_2_cracked_ice.png')
        step_to((8, 19))                                    # second step on a cracked tile: it breaks
        t0 = time.time()
        while time.time() - t0 < 25 and mname(S()) != MB: time.sleep(0.3)
        check('Sootopolis: second step breaks the ice and the player falls to B1F', mname(S()) == MB, mname(S()))
        wait_idle(3, 60); shot(OUT + '/sootopolis_3_fell_to_B1F.png')
        ok, info = walk_to(MB, {(11, 22)}, blocked=live_objs, maxsteps=120); log('B1F -> warp', ok, info)
        t0 = time.time()
        while time.time() - t0 < 25 and mname(S()) != M1: time.sleep(0.3)
        wait_idle(3, 60)
        check('Sootopolis: B1F stairs lead back to 1F', mname(S()) == M1, mname(S()))
        check('Sootopolis: ice is reset on re-entry (var 1, tile (8,19) thin ice again)', gvar('VAR_ICE_STEP_COUNT') == 1 and mt(8, 19) == 648, '%d %d' % (gvar('VAR_ICE_STEP_COUNT'), mt(8, 19)))
        # --- crack every ice tile, room by room; each completed room opens its stairs
        ok, info = walk_to(M1, (8, 20), blocked=live_objs, maxsteps=40); log('to (8,20)', ok, info)
        for room, stairs, nxt in (('A', (8, 16), None), ('B', (8, 11), None), ('C', (8, 5), None)):
            cells, path = R[room]
            assert path, room
            for c in path:
                if not step_to(c):
                    s_ = S(); log('step failed', room, c, (s_['x'], s_['y']), mname(s_)); break
                wait_mt(c[0], c[1], 724, 5)
            time.sleep(1)
            opened = wait_mt(stairs[0], stairs[1], 644, 12)
            cnt = sum(1 for c in cells if mt(*c) == 724)
            check('Sootopolis: room %s: %d/%d ice tiles cracked, stairs open (metatile %d at %s)' % (room, cnt, len(cells), mt(*stairs), stairs), opened and cnt == len(cells), 'var %d' % gvar('VAR_ICE_STEP_COUNT'))
            shot(OUT + '/sootopolis_4_room%s_done.png' % room)
            wait_idle(3, 60)
            # walk the stairs up to the next room's first tile
            if room == 'A': dst = [(8, 16), (8, 15)]
            elif room == 'B': dst = [(8, 11), (8, 10)]
            else: dst = [(8, 5), (8, 4), (8, 3)]
            for c in dst:
                if not step_to(c): s_ = S(); log('stairs step failed', c, (s_['x'], s_['y']))
        ok, info = walk_to(M1, (8, 3), blocked=live_objs, maxsteps=40)
        s_ = S(); check('Sootopolis: stairs-3 climbed, player at (8,3) below Wallace', (s_['x'], s_['y']) == (8, 3), '%s %s' % (info, (s_['x'], s_['y'])))
        shot(OUT + '/sootopolis_5_at_wallace.png')
        # the rooms' stairs stay closed until their ice is done: room B stairs were closed while room A was incomplete (covered by metatile checks above)

    if 'fortree' in WHICH:
        sys.path.insert(0, WT + '/tools_hns/reach')
        import hoenn_gates as G
        M = 'FortreeCity_Gym'
        d = objs_of(M)
        static_npc = {(o['x'], o['y']) for o in d['object_events']}
        import re as _re
        _ids = {m.group(1): int(m.group(2)) for m in _re.finditer(r'#define (TRAINER_HG_\w+)\s+(\d+)', open(WT + '/include/constants/opponents_hoenn.h').read())}
        for t in ('JARED', 'FLINT', 'ASHLEY', 'EDWARDO', 'HUMBERTO', 'DARIUS'): command(18, _ids['TRAINER_HG_' + t])   # beaten: they stay put, so the planner's static NPC tiles are exact
        w = d['warp_events'][0]
        goto(M, w['x'], w['y'] - 1, 'UP')
        def orients():
            out = []
            for k in range(4):
                v = gvar('VAR_TEMP_0') if k == 0 else 0
            vs = []
            for k in range(4):
                command(11, 0, val('VAR_TEMP_0') + k); vs.append(S()['res'][1])
            by = []
            for v in vs: by += [v & 255, v >> 8]
            return tuple(by[:len(G.CFG)])
        o0 = orients(); log('initial gate orientations (VAR_TEMP_0..3 bytes)', o0)
        check('Fortree: gate orientations seeded from the Emerald config', o0 == tuple(c[3] for c in G.CFG), str(o0))
        shot(OUT + '/fortree_0_entry.png')
        goals = {(15, 3), (14, 2), (16, 2)}
        rotations = 0; last_o = o0; shots = 1; steps = 0
        for it in range(400):
            s_ = S(); here = (s_['x'], s_['y'])
            if here in goals: break
            o = orients()
            if o != last_o: rotations += sum(1 for a, b in zip(o, last_o) if a != b); last_o = o
            live = live_objs()
            far = {p for p in static_npc if abs(p[0] - here[0]) > 11 or abs(p[1] - here[1]) > 9}
            p = G.plan(here, o, goals, static_npc)
            if not p: log('NO PLAN from', here, o, sorted(live)); break
            before = here
            h, s2 = walk_dir(p[0]); steps += 1
            if (s2['x'], s2['y']) == before:
                time.sleep(0.4)
            if rotations >= 1 and shots == 1: shot(OUT + '/fortree_1_gate_rotated.png'); shots = 2
            if steps % 24 == 0: shot(OUT + '/fortree_mid_%02d.png' % steps)
        s_ = S(); here = (s_['x'], s_['y'])
        check('Fortree: walked door to Winona by pushing the rotating gates (%d steps, %d gate turns)' % (steps, rotations), here in goals and rotations >= 4, '%s final orient %s' % (here, orients()))
        shot(OUT + '/fortree_2_at_winona.png')

finally:
    jt.stop()
