"""v3 QA3 runs. usage: python3 tq.py <test>   (sky|dewford|regice|tomb|sealed|flashes|johto|smoke)"""
import sys, os
sys.path.insert(0, '/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/qa3/harness')
WT = '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-qa3'
sys.path.insert(0, WT + '/tools_hns/reach')
os.chdir(WT)
from qa import *
import region_reach as R
from collections import deque
R.set_region('hoenn')
W = R.World(npcs='block', virtual=R.load_virtual(True))
KEY = {(1, 0): RIGHT, (-1, 0): LEFT, (0, -1): UP, (0, 1): DOWN}
def mapname_of(s): return mapname(s['group'], s['num'])
def surfing(): return bool(peek(sym('gPlayerAvatar'), 1)[0] & 0x08)
def plan(mn, start, goal, sf=False):
    m = W.by_name[mn]
    st0 = (start[0], start[1], 3 if sf else m.elev[start[1]][start[0]], sf)
    par = {st0: None}; q = deque([st0])
    while q:
        x, y, z, sf = q.popleft()
        for dxy, dn in R.DIRS:
            if (x + dxy[0], y + dxy[1]) == tuple(goal) and tuple(goal) in m.warp_at:
                path = [dxy]; c = (x, y, z, sf)
                while par[c]: p, d = par[c]; path.append(d); c = p
                return path[::-1]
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
def clear_battle():
    s = S()
    if s['battle']:
        autopilot(True)
        t0 = time.time()
        while time.time() - t0 < 200:
            s = S()
            if s['magic'] == 0x4A545354 and s['idle'] and not s['battle']: break
            time.sleep(0.5)
        autopilot(False)
        for _ in range(3): tap(B, 0.2)
def settle_or_battle(timeout=150):
    """wait for the field to be idle; a battle that starts meanwhile is won (and recorded) instead of waited out"""
    t0 = time.time()
    while time.time() - t0 < timeout:
        s = S()
        if s['battle']: clear_battle(); return
        if s['magic'] == 0x4A545354 and s['idle']: return
        time.sleep(0.1)
def walk(mn, goal, maxsteps=500, interact=True, log_prompts=None, repel=True):
    """walk inside map mn to goal tile (or until the map changes). Plans once, follows the path key by key, re-plans only on a deviation; A on a blocked tile (rock prompt etc.)."""
    gm = mapid(mn); stuck = 0; steps = 0
    if repel: command(12, val('VAR_REPEL_STEP_COUNT'), 250)
    path = []; exp = None
    while steps < maxsteps:
        clear_battle()
        s = S()
        if (s['group'], s['num']) == gm and not s['idle'] and not s['battle']:
            mash_idle(90); s = S()
        if (s['group'], s['num']) != gm: return True, 'map changed to %s' % mapname_of(s)
        here = (s['x'], s['y'])
        if here == tuple(goal): return True, 'on goal'
        if repel and steps % 40 == 0: command(12, val('VAR_REPEL_STEP_COUNT'), 250)
        if not path or here != exp:   # exp = the tile the remaining path starts from
            path = plan(mn, here, goal, surfing())
            if not path: return False, 'no path from %s' % (here,)
            path = list(path)
        dxy = path.pop(0); exp = (here[0] + dxy[0], here[1] + dxy[1])
        tap(KEY[dxy], 0.3); steps += 1
        if os.environ.get('DBGWALK'): log('wstep', steps, here, dxy, 'plan left', len(path), 'idle', S()['idle'])
        settle_or_battle()
        s2 = S()
        if (s2['x'], s2['y']) == here and (s2['group'], s2['num']) == gm:
            stuck += 1; path.insert(0, dxy); exp = here   # a turn-in-place or a block: retry the same key
            if stuck >= 4 and interact:
                log('blocked at', here, 'facing', S()['facing'], '-> A')
                tap(A, 0.4); mash_idle(40)
            if stuck > 10: return False, 'stuck at %s' % (here,)
        else: stuck = 0
    return False, 'step limit'
ARROW = {0x62: RIGHT, 0x63: LEFT, 0x64: UP, 0x65: DOWN}
def warp_xy(mn, idx):
    w = W.by_name[mn].warps[idx]; return w['x'], w['y']
def via(mn, idx):
    ok, d = walk(mn, warp_xy(mn, idx)); gm = mapid(mn)
    t0 = time.time()
    while time.time() - t0 < 8:
        s = S()
        if (s['group'], s['num']) != gm and s['idle']: break
        time.sleep(0.3)
        if time.time() - t0 > 2 and (s['group'], s['num']) == gm and s['idle']: tap(ARROW.get(W.by_name[mn].beh[s['y']][s['x']], UP), 0.4)
    time.sleep(1.0); wait_idle(2, 30)
    log('via', mn, idx, ok, d, pos()); return ok
def setparty(*sp): command(28, *sp)
def setmoves(slot, *mv): command(29, slot, *(list(mv) + [0] * (4 - len(mv))))
def start_game(badges=True, kanto=True):
    jt.start(2350); jt.boot(); jt.command(1)
    setflag('FLAG_HOENN_LEAGUE_CLEARED')
    if kanto:
        for i in range(1, 9): setflag('FLAG_BADGE0%d_GET' % i)
    if badges:
        for i in range(8): setflag(val('FLAG_BADGE_JOHTO_FIRST') + i)
def sp(n): return val('SPECIES_' + n)
def mv(n):
    import subprocess
    return n

def t_sky():
    start_game(); additem('ITEM_PICKAXE')
    goto('Route131', 15, 6, 'UP') if False else None
    # real on-foot route from the pillar door on Route 131
    p = W.by_name['Route131']
    log('Route131 warps', [(w['x'], w['y'], w['dest_map']) for w in p.warps])
    goto('SkyPillar_Entrance', 6, 15)
    shotn('sky_entrance')
    log('outside warps', [(i, w['x'], w['y'], w['dest_map'], w['dest_warp_id']) for i, w in enumerate(W.by_name['SkyPillar_Outside'].warps)])
    check('sky_entrance_to_outside', via('SkyPillar_Entrance', 1) and pos()[0] == 'SkyPillar_Outside', str(pos()))
    ow = W.by_name['SkyPillar_Outside'].warps
    idx1f = [i for i, w in enumerate(ow) if w['dest_map'] == 'MAP_SKY_PILLAR_1F'][0]
    check('sky_outside_to_1F', via('SkyPillar_Outside', idx1f) and pos()[0] == 'SkyPillar_1F', str(pos()))
    check('sky_1F_to_2F', via('SkyPillar_1F', 2) and pos()[0] == 'SkyPillar_2F', str(pos()))
    check('sky_2F_to_3F', via('SkyPillar_2F', 1) and pos()[0] == 'SkyPillar_3F', str(pos()))
    shotn('sky3F_arrive')
    # rock at (4,2): before breaking, the stair 3F->4F must be unreachable without breaking it
    w3 = W.by_name['SkyPillar_3F']
    # block rock tile in the planner to prove the rock gates the path
    w3.solid.add((4, 2))
    pre = plan('SkyPillar_3F', (S()['x'], S()['y']), warp_xy('SkyPillar_3F', 1)), plan('SkyPillar_3F', (S()['x'], S()['y']), warp_xy('SkyPillar_3F', 2))
    log('path with rock solid -> stairs', pre)
    w3.solid.discard((4, 2)); w3.pass_objs.add((4, 2))
    p4 = plan('SkyPillar_4F', (11, 2), warp_xy('SkyPillar_4F', 2)) if False else None
    check('sky_rock_gates_middle_stairs', pre[1] is None and pre[0] is not None, 'with the rock solid: stairs (11,1) reachable=%s, middle stairs (7,1) reachable=%s' % (pre[0] is not None, pre[1] is not None))
    ok = via('SkyPillar_3F', 2)
    shotn('sky3F_after')
    gone = getflag('FLAG_HIDE_SKYPILLAR3F_ROCK') if False else None
    check('sky_3F_to_4F_on_foot', ok and pos()[0] == 'SkyPillar_4F', str(pos()))
    check('sky_4F_to_5F', via('SkyPillar_4F', 2) and pos()[0] == 'SkyPillar_5F', str(pos()))
    check('sky_5F_to_top', via('SkyPillar_5F', 1) and pos()[0] == 'SkyPillar_Top', str(pos()))
    shotn('sky_top_arrive')
    # face Rayquaza (14,6)
    ok, d = walk('SkyPillar_Top', (14, 7)); log('to rayquaza', ok, d, pos())
    command(3, FACE['UP']); shotn('sky_rayquaza_adj'); tap(A, 0.4)
    t0 = time.time()
    while time.time() - t0 < 60 and not S()['battle']: tap(A, 0.3)
    s = S(); check('sky_rayquaza_battle', s['battle'] and s['eSp'][0] == 406 and s['eFirst'][0] == 90, 'species %s lvl %s' % (s['eSp'][0], s['eFirst'][0]))


# ---------------------------------------------------------------------------------------------------------------- helpers
def to_battle(timeout=60, key=A):
    t0 = time.time()
    while time.time() - t0 < timeout:
        if S()['battle']:
            time.sleep(1.0); return S()
        tap(key, 0.3)
    return S()
def talk_battle(face, species, level, tag, timeout=70):
    command(3, FACE[face]); time.sleep(0.3); shotn(tag + '_adj'); tap(A, 0.4)
    s = to_battle(timeout)
    check(tag + '_battle', s['battle'] and s['eSp'][0] == species and s['eFirst'][0] == level, 'species %s lvl %s (expected %s/%s)' % (s['eSp'][0], s['eFirst'][0], species, level))
    return s
def step(d, tries=4):
    """one tile in direction d (key); True when the position changed by exactly that tile"""
    DV = {UP: (0, -1), DOWN: (0, 1), LEFT: (-1, 0), RIGHT: (1, 0)}[d]
    for _ in range(tries):
        s0 = S(); h = (s0['x'], s0['y'])
        tap(d, 0.35)
        try: wait_idle(1, 4)
        except Exception: return True   # a script (prompt) started: the tile was entered
        s1 = S()
        if (s1['x'], s1['y']) == (h[0] + DV[0], h[1] + DV[1]): return True
        if (s1['x'], s1['y']) != h: return False
    return False
def lum(path):
    from PIL import Image
    im = Image.open(path).convert('L'); return sum(im.getdata()) / (im.width * im.height)
def go_up_to(y, maxn=60):
    """walk north until row y; a warp on the way (the Ancient Tomb hole 8,20 -> 8,11) just continues the walk"""
    noprog = 0
    for _ in range(maxn):
        s0 = S()
        if s0['y'] <= y and mapname(s0['group'], s0['num']): return True
        before = (s0['group'], s0['num'], s0['x'], s0['y'])
        step(UP); time.sleep(0.3)
        try: wait_idle(2, 20)
        except Exception: pass
        s1 = S()
        noprog = noprog + 1 if before == (s1['group'], s1['num'], s1['x'], s1['y']) else 0
        if noprog >= 3: return False
    return False
def trigger_spot():
    """from (8,24) press DOWN (turn, then step) onto the trigger tile (8,25) until a script starts"""
    to_y(24)
    for _ in range(4):
        tap(DOWN, 0.35)
        if S()['script'] or S()['y'] == 25: break
    time.sleep(1.5)
def to_y(y, maxn=40):
    for _ in range(maxn):
        cy = S()['y']
        if cy == y: return True
        if not step(UP if cy > y else DOWN): return S()['y'] == y
    return False
def enter_hold(mn, x, y, d, secs=1.2):
    goto(mn, x, y, {UP: 'UP', DOWN: 'DOWN', LEFT: 'LEFT', RIGHT: 'RIGHT'}[d]); hold(d, secs); time.sleep(1.5); wait_idle(2, 30); return pos()

# ---------------------------------------------------------------------------------------------------------------- 3 Regice
def t_regice():
    start_game(); setflag('FLAG_HLEG_DOORS_OPENED')
    p = enter_hold('Route105', 9, 21, UP); check('regice_r105_to_island', p[0] == 'IslandCave', str(p)); log('arrival', p)
    ok, d = walk('IslandCave', (8, 21), interact=False); log('to wall', ok, d, pos())
    command(3, FACE['UP']); time.sleep(0.3); shotn('ice_wall_before')
    # negative: the entrance is closed before the lap
    tap(UP, 0.4); tap(UP, 0.4); time.sleep(0.5); check('regice_closed_before_lap', pos()[2] == 21 and getflag('FLAG_HLEG_REGICE_DONE') == 0, str(pos()))
    tap(A, 0.4); mash_idle(30)
    check('regice_braille_activates', getvar('VAR_HLEG_REGICE_ACTIVE') == 1, 'ACTIVE=%s' % getvar('VAR_HLEG_REGICE_ACTIVE'))
    loop = [(9,21),(10,21),(11,21),(12,21),(12,22),(12,23),(13,23),(13,24),(13,25),(13,26),(13,27),(12,27),(12,28),(12,29),(11,29),(10,29),(9,29),(8,29),(7,29),(6,29),(5,29),(4,29),(4,28),(4,27),(3,27),(3,26),(3,25),(3,24),(3,23),(4,23),(4,22),(4,21),(5,21),(6,21),(7,21),(8,21)]
    DK = {(1,0): RIGHT, (-1,0): LEFT, (0,1): DOWN, (0,-1): UP}
    cur = (8, 21); bad = None
    for (x, y) in loop:
        if not step(DK[(x - cur[0], y - cur[1])]): bad = (cur, (x, y), pos()); break
        cur = (x, y)
        if (x, y) == (12, 23): shotn('ice_lap_mid')
    log('lap loop end', bad, pos())
    time.sleep(2.0); mash_idle(20)
    log('steps', getvar('VAR_HLEG_REGICE_STEPS_1'), getvar('VAR_HLEG_REGICE_STEPS_2'), getvar('VAR_HLEG_REGICE_STEPS_3'), getvar('VAR_HLEG_REGICE_ACTIVE'))
    check('regice_lap_walked', bad is None and getflag('FLAG_HLEG_REGICE_DONE') == 1, 'walk problem %s flag=%s' % (bad, getflag('FLAG_HLEG_REGICE_DONE')))
    shotn('ice_open')
    ok = go_up_to(8); log('to regice', ok, pos())
    check('regice_entrance_walkable', ok and pos()[2] <= 9, str(pos()))
    talk_battle('UP', 402, 75, 'regice')

# ---------------------------------------------------------------------------------------------------------------- 4 Ancient Tomb
def t_tomb():
    start_game(); setflag('FLAG_HLEG_DOORS_OPENED')
    command(17, val('ITEM_LANTERN'), 1, 0)   # no Lantern for the negative step
    p = enter_hold('Route120', 7, 56, UP); check('tomb_r120_to_tomb', p[0] == 'AncientTomb', str(p)); log('arrival', p)
    shotn('tomb_arrive')
    s = S(); log('arrival tile', (s['x'], s['y']), 'script', s['script'], 'idle', s['idle'])
    # no Flash anywhere: stepping on the spot does nothing
    to_y(24); step(DOWN); time.sleep(1.0)
    check('tomb_no_flash_no_prompt', getflag('FLAG_HLEG_REGISTEEL_DONE') == 0 and S()['idle'], 'pos %s' % (pos(),))
    # with the Lantern tool in the bag
    additem('ITEM_LANTERN'); step(UP); trigger_spot(); shotn('tomb_prompt'); log('prompt script', S()['script'], pos())
    mash_idle(40); time.sleep(2)
    check('tomb_lantern_opens', getflag('FLAG_HLEG_REGISTEEL_DONE') == 1, 'flag=%s pos %s' % (getflag('FLAG_HLEG_REGISTEEL_DONE'), pos()))
    shotn('tomb_open')
    ok = go_up_to(8); log('to registeel', ok, pos())
    check('tomb_entrance_walkable', ok and pos()[2] <= 9, str(pos()))
    talk_battle('UP', 404 + 0 if False else val('SPECIES_REGISTEEL'), 75, 'registeel')
def t_tomb2():
    """Flash from a party move instead of the Lantern: walking in over the spot raises the prompt by itself."""
    start_game(); setflag('FLAG_HLEG_DOORS_OPENED')
    command(17, val('ITEM_LANTERN'), 1, 0)
    setmoves(0, val('MOVE_FLASH'), 0, 0, 0)
    goto('Route120', 7, 56, 'UP'); hold(UP, 1.2); time.sleep(2.5)
    check('tomb2_r120_to_tomb', pos()[0] == 'AncientTomb', str(pos())); shotn('tomb2_prompt'); log('script running', S()['script'], pos())
    check('tomb2_prompt_appears', S()['script'] == 1, 'script=%s' % S()['script'])
    mash_idle(40); time.sleep(2)
    check('tomb2_flash_move_opens', getflag('FLAG_HLEG_REGISTEEL_DONE') == 1, 'flag=%s pos %s' % (getflag('FLAG_HLEG_REGISTEEL_DONE'), pos()))
    shotn('tomb2_open')

# ---------------------------------------------------------------------------------------------------------------- 5 Sealed Chamber
def regi_door(tag, mn, xy, dest, expect_open):
    p = enter_hold(mn, xy[0], xy[1], UP, 1.0)
    shotn('%s_%s' % (tag, 'open' if expect_open else 'closed'))
    check('%s_%s' % (tag, 'entrance_opens' if expect_open else 'entrance_closed'), (p[0] == dest) == expect_open, str(p))
def t_sealed():
    start_game()
    setparty(val('SPECIES_ALAKAZAM'), val('SPECIES_GOLEM'))    # Dig comes from a party mon below
    DOORS = [('r111', 'Route111', (29, 88), 'DesertRuins'), ('r105', 'Route105', (9, 21), 'IslandCave'), ('r120', 'Route120', (7, 56), 'AncientTomb')]
    for tag, mn, xy, dest in DOORS: regi_door('sealed_pre_' + tag, mn, xy, dest, False)
    p = enter_hold('Route134', 26, 28, UP); check('sealed_r134_to_outer', p[0] == 'SealedChamber_OuterRoom', str(p)); shotn('sealed_outer')
    # Dig step: nobody knows Dig -> nothing; then a mon with Dig
    goto('SealedChamber_OuterRoom', 10, 4); step(UP); time.sleep(1.0)
    check('sealed_dig_needs_dig', getflag('FLAG_HLEG_BRAILLE_DIG') == 0 and S()['idle'], 'no Dig mon: pos %s' % (pos(),))
    # the wall is solid before: walking up must not leave the room
    tap(UP, 0.4); time.sleep(0.5); log('wall before', pos())
    check('sealed_wall_closed_before_dig', pos()[0] == 'SealedChamber_OuterRoom', str(pos()))
    setmoves(0, val('MOVE_DIG'), 0, 0, 0)
    step(DOWN); time.sleep(0.5); step(UP); time.sleep(1.2); shotn('sealed_dig_prompt'); log('prompt script', S()['script'])
    mash_idle(40); time.sleep(1.5)
    check('sealed_dig_step', getflag('FLAG_HLEG_BRAILLE_DIG') == 1, 'flag=%s' % getflag('FLAG_HLEG_BRAILLE_DIG'))
    shotn('sealed_dig_done')
    ok, d = walk('SealedChamber_OuterRoom', warp_xy('SealedChamber_OuterRoom', 0), interact=False); time.sleep(2); wait_idle(2, 30)
    check('sealed_hole_leads_to_inner', pos()[0] == 'SealedChamber_InnerRoom', '%s %s' % (d, pos()))
    shotn('sealed_inner')
    ok, d = walk('SealedChamber_InnerRoom', (10, 5), interact=False); log('to back wall', ok, d, pos())
    def wall(tag, party, expect):
        setparty(*[val('SPECIES_' + n) for n in party]); time.sleep(0.3)
        goto('SealedChamber_InnerRoom', 10, 5, 'UP'); tap(A, 0.4); mash_idle(60); time.sleep(1.0)
        got = getflag('FLAG_HLEG_DOORS_OPENED')
        check('sealed_wall_' + tag, got == expect, 'party %s -> DOORS_OPENED=%s' % (party, got))
    wall('no_relicanth', ['WAILORD', 'ALAKAZAM', 'GOLEM'], 0)
    wall('relicanth_first', ['RELICANTH', 'GOLEM', 'WAILORD'], 0)
    wall('wailord_not_first', ['GOLEM', 'WAILORD', 'RELICANTH'][0:0] or ['GOLEM', 'WAILORD', 'RELICANTH'], 0)
    wall('both_but_wrong_order_middle', ['WAILORD', 'RELICANTH', 'GOLEM'], 0)
    wall('wailord_first_relicanth_last', ['WAILORD', 'ALAKAZAM', 'GOLEM', 'RELICANTH'], 1)
    shotn('sealed_after_doors')
    for tag, mn, xy, dest in DOORS: regi_door('sealed_post_' + tag, mn, xy, dest, True)


# ---------------------------------------------------------------------------------------------------------------- 6 encounter flashes
def pal(): return peek(0x05000000, 0x200)
def pmetric(a, b): return sum(abs(x - y) for x, y in zip(a, b))
def watch_scene(tag, timeout=45, press_every=1.6):
    """Press A on the legend, then poll the BG palette until the battle starts. Returns (max palette deviation, noise floor, frames sampled)."""
    base = [pal() for _ in range(8)]; noise = max(pmetric(base[0], b) for b in base[1:])
    tap(A, 0.2)
    t0 = time.time(); mx = 0; n = 0; lastA = time.time(); shots = 0; peak = None
    while time.time() - t0 < timeout:
        s = S()
        if s['battle']: break
        m = pmetric(pal(), base[0]); n += 1
        if m > mx:
            mx = m
        if m > noise * 3 + 200 and shots < 2 and mx == m:
            shotn('%s_flash%d' % (tag, shots)); shots += 1
        if time.time() - lastA > press_every and time.time() - t0 > 2.5:
            tap(A, 0.15); lastA = time.time()
    return mx, noise, n, s
def t_flashes():
    os.environ['QA_FPS'] = '60'
    start_game()
    for tag, mn, spot, sp_, lv in [('groudon', 'CaveOfOrigin_B1F', (11, 14), val('SPECIES_GROUDON'), 85), ('registeel', 'AncientTomb', (8, 8), val('SPECIES_REGISTEEL'), 75)]:
        if tag == 'registeel': setflag('FLAG_HLEG_REGISTEEL_DONE')
        goto(mn, spot[0], spot[1], 'UP'); time.sleep(2.0)
        mx, noise, n, s = watch_scene(tag)
        check(tag + '_flash_before_battle', mx > noise * 3 + 200, 'palette deviation %d (noise %d, %d samples)' % (mx, noise, n))
        s = to_battle(30)
        check(tag + '_battle_level', s['battle'] and s['eSp'][0] == sp_ and s['eFirst'][0] == lv, 'species %s lvl %s (expected %s/%s)' % (s['eSp'][0], s['eFirst'][0], sp_, lv))
        autopilot(True); t0 = time.time()
        while time.time() - t0 < 200:
            s = S()
            if s['magic'] == 0x4A545354 and s['idle'] and not s['battle']: break
            time.sleep(0.5)
        autopilot(False)
        for _ in range(4): tap(B, 0.2)
        wait_idle(timeout=90)

# ---------------------------------------------------------------------------------------------------------------- 7 Johto water
_W2 = None
def johto_world():
    global _W2
    if _W2 is None:
        old = (R.GROUPS, R.START, R.SURF_FLAT, R.STRICT_WARPS, R.SLIDE_BLOCK)
        R.GROUPS = ("gMapGroup_JohtoHnS", "gMapGroup_JohtoHnSInterior", "gMapGroup_JohtoHnSInterior2", "gMapGroup_JohtoSafari")
        R.SURF_FLAT = False; R.STRICT_WARPS = False; R.SLIDE_BLOCK = False
        _W2 = R.World(npcs='block', virtual=[], puzzles=False)
        (R.GROUPS, R.START, R.SURF_FLAT, R.STRICT_WARPS, R.SLIDE_BLOCK) = old
    return _W2
_plan0 = plan
def plan(mn, start, goal, sf=False):
    global W
    if mn in W.by_name: return _plan0(mn, start, goal, sf)
    save = W; W = johto_world()
    try: return _plan0(mn, start, goal, sf)
    finally: W = save
ENC = []
_cb0 = clear_battle
def clear_battle():
    s = S()
    if s['battle']:
        time.sleep(0.8); s = S(); ENC.append((s['eSp'][0], s['eFirst'][0])); t0_ = time.time(); log('ENC', len(ENC), s['eSp'][0], s['eFirst'][0], 'at', (s['x'], s['y']))
    _cb0()
    if s['battle']: log('battle cleared in %.0fs' % (time.time() - t0_))
def table(label):
    import json as _j
    d = _j.load(open(WT + '/src/data/wild_encounters.json'))
    for g in d['wild_encounter_groups']:
        for e in g['encounters']:
            if e.get('base_label') == label: return e
def water_body(m):
    """largest 4-connected body of surfable water + a land tile touching it (with the facing direction)"""
    WT_ = (0x10, 0x11, 0x12, 0x15)
    isw = lambda x, y: 0 <= x < m.W and 0 <= y < m.H and m.beh[y][x] in WT_
    seen = set(); best = []
    for y in range(m.H):
        for x in range(m.W):
            if isw(x, y) and (x, y) not in seen:
                comp = []; q = [(x, y)]; seen.add((x, y))
                while q:
                    c = q.pop(); comp.append(c)
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        n = (c[0] + dx, c[1] + dy)
                        if isw(*n) and n not in seen: seen.add(n); q.append(n)
                if len(comp) > len(best): best = comp
    cs = set(best); cand = None
    for (x, y) in best:
        for dx, dy, f in ((0, -1, 'DOWN'), (0, 1, 'UP'), (-1, 0, 'RIGHT'), (1, 0, 'LEFT')):
            lx, ly = x + dx, y + dy      # land tile on the far side; the player stands there and faces the water
            if 0 <= lx < m.W and 0 <= ly < m.H and not isw(lx, ly) and m.col[ly][lx] == 0 and (lx, ly) not in m.solid and (lx, ly) not in m.warp_at and m.beh[ly][lx] not in (0x13,):
                cand = (lx, ly, f); break
        if cand: break
    return best, cand
def surf_roam(mn, label, minenc=6, maxsec=300):
    import random
    random.seed(7)
    e = table(label); ok_sp = {m_['species'] for m_ in e['water_mons']['mons']}; lv = [(m_['min_level'], m_['max_level']) for m_ in e['water_mons']['mons']]
    m = johto_world().by_name[mn]
    water, cand = water_body(m)
    log(mn, 'table rate', e['water_mons']['encounter_rate'], sorted(x[8:] for x in ok_sp), 'body', len(water), 'tiles; launch', cand)
    command(12, val('VAR_REPEL_STEP_COUNT'), 0); ENC.clear()
    goto(mn, cand[0], cand[1], cand[2]); time.sleep(0.5)
    command(26); time.sleep(0.5)
    tap(A, 0.4); mash_idle(40); time.sleep(1.0)
    check(mn + '_surfing', surfing(), 'avatar surfing=%s pos=%s' % (surfing(), pos()))
    shotn(mn + '_surf')
    # longest horizontal run of surfable water inside the body: shuttle along it with single steps (encounters roll per step)
    ws = set(water); best = (0, None, 0)
    runs = []
    for (x, y) in water:
        if (x - 1, y) in ws: continue
        n = 0
        while (x + n, y) in ws: n += 1
        runs.append(n)
    MINRUN = 10 if max(runs) >= 10 else max(3, max(runs) - 1)
    for (x, y) in water:
        if (x - 1, y) in ws: continue
        n = 0
        while (x + n, y) in ws: n += 1
        if n >= MINRUN:
            dist = abs(x - cand[0]) + abs(y - cand[1])
            if best[1] is None or dist < best[2]: best = (n, (x, y), dist)
    n, st = best[0], best[1]; log('shuttle run', n, 'tiles from', st)
    ok, d = walk(mn, (st[0] + 1, st[1]), maxsteps=400, interact=False, repel=False); log('to shuttle start', ok, d, pos())
    t0 = time.time(); k = 0; steps = 0
    while len(ENC) < minenc and time.time() - t0 < maxsec:
        d_ = RIGHT if (k // max(1, n - 3)) % 2 == 0 else LEFT
        k += 1; steps += 1
        tap(d_, 0.25)
        settle_or_battle(8)
    log('shuttle steps', steps, 'encounters', len(ENC), 'in %.0fs' % (time.time() - t0))
    from collections import Counter
    bad = [(sp_, l) for sp_, l in ENC if not any(val(k) == sp_ for k in ok_sp)]
    c = Counter(sp_ for sp_, l in ENC)
    names = {val('SPECIES_' + k[8:]): k[8:] for k in ok_sp}
    check(mn + '_encounters_valid', len(ENC) >= minenc and not bad, '%d encounters %s; invalid %s' % (len(ENC), {names.get(k, k): v for k, v in c.items()}, bad))
    lvbad = [(sp_, l) for sp_, l in ENC if not any(lo <= l <= hi for lo, hi in lv)]
    check(mn + '_levels_in_table', len(ENC) > 0 and not lvbad, 'levels seen %s ; table ranges %s ; out of range %s' % (sorted(set(l for _, l in ENC)), sorted(set(lv)), lvbad))
    check(mn + '_no_crash', S()['magic'] == 0x4A545354, 'still alive, tick %s' % S()['tick'])
def t_johto():
    start_game()
    for mn, label in (('LakeOfRage', 'gHnsLakeOfRage'), ('NewBarkTown', 'gHnsNewBarkTown')):
        surf_roam(mn, label)

def t_johto_nb():
    start_game(); surf_roam('NewBarkTown', 'gHnsNewBarkTown', minenc=8, maxsec=600)



def shot2(name):
    """screenshot with the flash-darkness scanline window (ppu2)"""
    import ppu2, struct as _st
    from PIL import Image
    g = jt.g; g.halt()
    try:
        io = g.read(0x04000000, 0x60); pal = g.read(0x05000000, 0x400); vram = g.read(0x06000000, 0x18000); oam = g.read(0x07000000, 0x400)
        try:
            se = sym('gScanlineEffect'); sb = sym('gScanlineEffectRegBuffers')
            st = g.read(se, 24); src = st[20]
            win0h = _st.unpack('<160H', g.read(sb + src * 0x780, 160 * 2))
        except Exception:
            win0h = None
    finally:
        g.go()
    command(30); fl = S()['res'][0]
    img = ppu2.render(io, pal, vram, oam, win0h if (win0h and any(win0h) and fl != 0) else None)
    img = img.resize((720, 480), Image.NEAREST)
    os.makedirs(jt.H + '/shots', exist_ok=True); p = jt.H + '/shots/%s.png' % name; img.save(p); log('shot2', p, 'flash level', fl); return p

# ---------------------------------------------------------------------------------------------------------------- 2 Dewford (Brawly)
def t_dewford0():
    t_dewford(kanto=False)

def t_dewford(kanto=True):
    """the Brawly fight and the room-brightening step, with a party that wins. Beaten trainers are pre-set (they were walked in the htrain run); only Brawly is fought for real."""
    start_game(badges=False, kanto=kanto)
    for t in ('TAKAO', 'JOCELYN', 'LAURA', 'CRISTIAN', 'LILITH', 'BRENDAN', 'KENJI'):
        a = val('TRAINER_HG_' + t) if False else None
    goto('DewfordTown_Gym', 5, 26); time.sleep(1.0)
    command(30); log('flash level at entry', S()['res'][0]); shot2('dew_entry')
    goto('DewfordTown_Gym', 4, 4, 'UP'); time.sleep(0.5)
    command(30); lv_before = S()['res'][0]; shot2('dew_before_brawly'); log('flash level before Brawly', lv_before)
    tap(A, 0.4)
    t0 = time.time(); last = 0
    while time.time() - t0 < 240 and not S()['battle']: tap(A, 0.3)
    s = to_battle(5); log('battle started', s['battle'], s['eSp'], s['eFirst'])
    t0 = time.time(); k = 0
    autopilot(True)
    while time.time() - t0 < 180:
        s = S()
        if not s['battle']: break
        if k % 20 == 0: shotn('dew_battle_%d' % k); log('battle', 'enemy', s['eSp'][:3], 'hp', s['pHp'][:2], 'lvl', s['eLv'][:3], 'script', script_where())
        k += 1; time.sleep(3)
    autopilot(False)
    log('battle over?', S()['battle'], 'after %.0fs' % (time.time() - t0))
    mash_idle(120, battles=False)
    time.sleep(2); command(30); lv = S()['res'][0]
    shot2('dew_after_brawly'); log('flash level after', lv, 'badge', getflag('FLAG_BADGE_HOENN_KNUCKLE'))
    check('dewford%s_brawly_lights_room' % ('' if kanto else '0'), lv == 0 and getflag('FLAG_BADGE_HOENN_KNUCKLE') == 1, 'flash level before %s -> after %s; badge %s' % (lv_before, lv, getflag('FLAG_BADGE_HOENN_KNUCKLE')))
    # bright on re-entry too
    goto('DewfordTown', 8, 18); goto('DewfordTown_Gym', 5, 26); time.sleep(1.5); command(30)
    check('dewford%s_bright_on_reentry' % ('' if kanto else '0'), S()['res'][0] == 0, 'flash level %s' % S()['res'][0]); shot2('dew_reentry')

def t_raikou():
    os.environ['QA_FPS'] = '60'
    start_game(); setflag('FLAG_BEASTS_RELEASED')
    goto('Route43_StormPlateau', 16, 5, 'UP'); time.sleep(2.0)
    s0 = S(); log('before', pos())
    mx, noise, n, s = watch_scene('raikou_scene')
    check('raikou_scene_tint', mx > noise * 3 + 200, 'palette deviation %d (noise %d, %d samples)' % (mx, noise, n))
    s = to_battle(30)
    check('raikou_battle', s['battle'] and s['eSp'][0] == val('SPECIES_RAIKOU') and s['eFirst'][0] == 60, 'species %s lvl %s (BEAST_STORY_LEVEL 60)' % (s['eSp'][0], s['eFirst'][0]))
    autopilot(True); t0 = time.time()
    while time.time() - t0 < 200:
        s = S()
        if s['magic'] == 0x4A545354 and s['idle'] and not s['battle']: break
        time.sleep(0.5)
    autopilot(False)
    for _ in range(4): tap(B, 0.2)
    wait_idle(timeout=90)
    check('raikou_flag_after', getflag('FLAG_BEASTS_FOUGHT_RAIKOU') == 1, 'flag %s' % getflag('FLAG_BEASTS_FOUGHT_RAIKOU'))

if __name__ == '__main__':
    try:
        for t in sys.argv[1:]: globals()['t_' + t]()
    finally:
        jt.stop()
