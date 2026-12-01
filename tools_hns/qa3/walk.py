"""Closed-loop BFS walker for the QA runs (uses tools_hns/reach/region_reach.py for the map rules)."""
import sys, os
WT = '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-qa3'
sys.path.insert(0, WT + '/tools_hns/reach')
os.chdir(WT)
from qa import *
import region_reach as R
from collections import deque
KEY = {(1, 0): RIGHT, (-1, 0): LEFT, (0, -1): UP, (0, 1): DOWN}
EXTRA = ['IndigoPlateau_Exterior', 'IndigoPlateau_PokemonCenter_1F', 'PokemonLeague_LoreleisRoom', 'PokemonLeague_BrunosRoom',
         'PokemonLeague_AgathasRoom', 'PokemonLeague_LancesRoom', 'PokemonLeague_ChampionsRoom', 'PokemonLeague_HallOfFame']
_orig = R.johto_maps
R.johto_maps = lambda: _orig() + EXTRA
W = R.World(npcs='block', virtual=R.load_virtual())
def mapname_of(s): return mapname(s['group'], s['num'])
def cur(): s = S(); return mapname_of(s), (s['x'], s['y'])
def surfing():
    return bool(peek(sym('gPlayerAvatar'), 1)[0] & 0x08)
def plan(mapname, start, goal, sf=False):
    m = W.by_name[mapname]
    st0 = (start[0], start[1], 3 if sf else m.elev[start[1]][start[0]], sf)
    par = {st0: None}; q = deque([st0])
    while q:
        x, y, z, sf = q.popleft()
        for dxy, dn in R.DIRS:
            if (x + dxy[0], y + dxy[1]) == tuple(goal) and tuple(goal) in m.warp_at:   # door/warp tile: always enterable by walking onto it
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
def walk(mapname, start, goal, maxsteps=400, fallback=True, interact=False):
    """Walk to `goal` (or until the map changes). Re-plans from the real position before every key."""
    command(12, val('VAR_REPEL_STEP_COUNT'), 250)
    gm = mapid(mapname); stuck = 0; steps = 0
    while steps < maxsteps:
        s = S()
        if (s['group'], s['num']) != gm: return True, 'map changed to %s after %d keys' % (mapname_of(s), steps)
        here = (s['x'], s['y'])
        if here == tuple(goal): return True, 'on goal tile after %d keys' % steps
        if steps % 40 == 0: command(12, val('VAR_REPEL_STEP_COUNT'), 250)
        p = plan(mapname, here, goal, surfing())
        if not p:
            if not fallback: return False, 'no path from %s' % (here,)
            dx, dy = goal[0] - here[0], goal[1] - here[1]
            p = [((1 if dx > 0 else -1, 0) if abs(dx) >= abs(dy) and dx else (0, 1 if dy > 0 else -1))]
        tap(KEY[p[0]], 0.45); steps += 1
        try: wait_idle(1, 150)
        except Exception: pass
        s2 = S()
        if (s2['x'], s2['y']) == here and (s2['group'], s2['num']) == gm:
            stuck += 1
            if stuck >= 2 and interact:   # blocked by a script tile (whirlpool, surf prompt, ...): A and ride it out
                tap(A, 0.4); mash_idle(40)
            if stuck > 8: return False, 'stuck at %s' % (here,)
        else: stuck = 0
    return False, 'step limit'
