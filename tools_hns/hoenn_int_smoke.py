"""Hoenn INTERIOR/CAVE maps: mGBA smoke load of every map + door/cave warp walks both ways (headless, jt harness).
Usage: hoenn_int_smoke.py [smoke|walk|all]
Setup: scratch dir H (jt.py, consts.py, frl_jtest.c, base.sav, clone/ built by make_clone.sh from this worktree with the test hook).
Port 2345 is shared with other agents: jt.start() waits for the port and only talks to its own mGBA pid.
Evidence: docs/hoenn_maps/{smoke,walk}_results_interiors.json + shots in H/shots_int."""
import sys, os, json, re, struct, time
H = os.path.dirname(os.path.abspath(__file__))
WT = '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-hint'
sys.path.insert(0, WT + '/tools_hns')
os.environ['HOENN_FR'] = WT
import jt, shot
import hoenn_int_render as XR       # patches hoenn_render for hoenn_int_*.h tilesets
import hoenn_render as R

shot_dir = H + '/shots_int'; os.makedirs(shot_dir, exist_ok=True)
m = re.search(r'^\s+(0x[0-9a-f]+)\s+sGpuRegBuffer$', jt.MAPTXT, re.M)
if not m:
    m = re.search(r'\.bss\s+(0x[0-9a-f]+)\s+0x[0-9a-f]+\s+\S*gpu_regs\.o', jt.MAPTXT)
shot.GPUBUF = int(m.group(1), 16) if m else shot.GPUBUF

G = json.loads(open(WT + '/data/maps/map_groups.json').read())
INT_GROUPS = [g for g in G['group_order'] if g.startswith('gMapGroup_HoennInterior')] + ['gMapGroup_Hoenn']
LOC = {}                         # name -> (group idx, num)
for g in INT_GROUPS:
    for i, n in enumerate(G[g]):
        LOC[n] = (G['group_order'].index(g), i)
INTERIORS = [n for g in INT_GROUPS[:-1] for n in G[g]]
LAY = {l['id']: l for l in json.loads(open(WT + '/data/layouts/layouts.json').read())['layouts'] if 'id' in l}
MAPS = {n: json.loads(open(WT + '/data/maps/%s/map.json' % n).read()) for n in LOC}
ID2N = {MAPS[n]['id']: n for n in MAPS}
_T = {}

def tables(n):
    if n in _T: return _T[n]
    j = MAPS[n]; l = LAY[j['layout']]
    P, S = R.fr_tileset_paths(l['primary_tileset']), R.fr_tileset_paths(l['secondary_tileset'])
    rd = lambda p: (lambda b: struct.unpack('<%dI' % (len(b) // 4), b))((p[3] / 'metatile_attributes.bin').read_bytes())
    pa, sa = rd(P), rd(S)
    W, Hh = l['width'], l['height']
    blocks = [v for (v,) in struct.iter_unpack('<H', (R.FR / l['blockdata_filepath']).read_bytes())]
    def cell(x, y):
        v = blocks[y * W + x]; mid = v & 0x3FF
        a = pa[mid] if mid < 640 else (sa[mid - 640] if mid - 640 < len(sa) else 0)
        return v, a
    def land(x, y):
        if not (0 <= x < W and 0 <= y < Hh): return False
        v, a = cell(x, y)
        b = a & 0x1FF
        return ((v >> 10) & 3) == 0 and ((b == 0 and ((a >> 24) & 7) == 0) or b == 8)     # plain floor, or cave floor (MB_CAVE)
    _T[n] = (W, Hh, land, cell)
    return _T[n]

def occupied(n):
    # hidden trainer placeholders (shared hide flag) do not block the player
    return {(o['x'], o['y']) for o in MAPS[n].get('object_events', []) if o.get('flag') != 'FLAG_HIDE_HOENN_TRAINER_STUBS'} | \
           {(w['x'], w['y']) for w in MAPS[n].get('warp_events', [])}

def spot(n):
    W, Hh, land, _ = tables(n)
    occ = occupied(n); best = None
    for rad in (1, 0):
        for y in range(Hh):
            for x in range(W):
                if (x, y) in occ: continue
                if land(x, y) and all(land(x + dx, y + dy) or (dx, dy) == (0, 0) for dx in range(-rad, rad + 1) for dy in range(-rad, rad + 1)):
                    d = abs(x - W // 2) + abs(y - Hh // 2)
                    if best is None or d < best[0]: best = (d, x, y)
        if best: return best[1], best[2], 'land%d' % rad
    return W // 2, Hh // 2, 'centre'

def warp(n, x, y):
    jt.wait_idle(2, 60)
    gi, num = LOC[n]
    jt.command(2, gi, num, x, y)
    time.sleep(1.0)
    return jt.wait_idle(5, 90)

def smoke(res):
    for n in INTERIORS:
        x, y, how = spot(n)
        try:
            s = warp(n, x, y)
            t1 = jt.S()['tick']; time.sleep(1.2); t2 = jt.S()['tick']
            now = jt.mapname(s['group'], s['num'])
            ok = now == n and t2 > t1
            try: shot.render(jt, shot_dir + '/%s.png' % n)
            except Exception as e: jt.log('shot failed', n, e)
            res.append({'map': n, 'spot': [x, y, how], 'now': [now, s['x'], s['y']], 'alive': t2 > t1, 'ok': ok})
        except Exception as e:
            res.append({'map': n, 'spot': [x, y, how], 'ok': False, 'error': repr(e)[:200]})
            jt.log('FAIL', n, repr(e)[:200])
            try: jt.wait_idle(3, 30)
            except Exception: pass
        jt.log('SMOKE', 'PASS' if res[-1]['ok'] else 'FAIL', n, res[-1])
        json.dump(res, open(H + '/smoke_results_interiors.json', 'w'), indent=1)

KEY = {'up': jt.UP, 'down': jt.DOWN, 'left': jt.LEFT, 'right': jt.RIGHT}
FACEV = {'up': 2, 'down': 1, 'left': 3, 'right': 4}
DXY = {'up': (0, -1), 'down': (0, 1), 'left': (-1, 0), 'right': (1, 0)}

def try_walk(n, wi):
    """Stand next to warp `wi` of map n and walk into it.  -> (ok, dest map, pos) trying every free neighbour tile."""
    w = MAPS[n]['warp_events'][wi]
    W, Hh, land, _ = tables(n)
    want = ID2N.get(w['dest_map'])
    k = int(w['dest_warp_id'])
    last = None
    _, _, _, cell = tables(n)
    passable = lambda x, y: 0 <= x < W and 0 <= y < Hh and ((cell(x, y)[0] >> 10) & 3) == 0
    for strict in (True, False):                     # first plain floor, then any passable neighbour (stairs, sand, steps ...)
      for d in ('up', 'down', 'left', 'right'):
          dx, dy = DXY[d]
          sx, sy = w['x'] - dx, w['y'] - dy            # start tile, walking direction d
          if not (land(sx, sy) if strict else passable(sx, sy)) or (sx, sy) in occupied(n): continue
          warp(n, sx, sy)
          jt.command(3, FACEV[d]); time.sleep(0.4)
          jt.poke(jt.GKEYS, KEY[d].to_bytes(2, 'little'))
          t0 = time.time(); s = None
          while time.time() - t0 < 8:
              s = jt.S()
              if jt.mapname(s['group'], s['num']) != n and s['idle']: break
              time.sleep(0.2)
          jt.poke(jt.GKEYS, (0).to_bytes(2, 'little'))
          time.sleep(0.8)
          s = jt.wait_idle(3, 30)
          now = jt.mapname(s['group'], s['num'])
          last = (now, s['x'], s['y'], d)
          if now == want:
              tw = MAPS[want]['warp_events'][k]
              near = abs(s['x'] - tw['x']) <= 2 and abs(s['y'] - tw['y']) <= 2
              return near, last, (tw['x'], tw['y'])
    return False, last, None

def walk(res, pairs):
    for a, ai, b, bi in pairs:
        for (n, wi, exp) in ((a, ai, b), (b, bi, a)):
            try:
                ok, last, tw = try_walk(n, wi)
                r = {'from': n, 'warp': wi, 'to': exp, 'arrived': last, 'dest_warp_xy': tw, 'ok': bool(ok)}
                if ok:
                    try: shot.render(jt, shot_dir + '/walk_%s_%d.png' % (n, wi))
                    except Exception: pass
            except Exception as e:
                r = {'from': n, 'warp': wi, 'to': exp, 'ok': False, 'error': repr(e)[:200]}
                try: jt.poke(jt.GKEYS, (0).to_bytes(2, 'little'))
                except Exception: pass
            res.append(r)
            jt.log('WALK', 'PASS' if r['ok'] else 'FAIL', r)
            json.dump(res, open(H + '/walk_results_interiors.json', 'w'), indent=1)

def pick_pairs(want):
    """(mapA, warp idx, mapB, warp idx) reciprocal pairs for the requested map pairs."""
    out = []
    for a, b in want:
        for i, w in enumerate(MAPS[a]['warp_events']):
            if w['dest_map'] == MAPS[b]['id']:
                k = int(w['dest_warp_id'])
                back = MAPS[b]['warp_events'][k]
                if back['dest_map'] == MAPS[a]['id'] and int(back['dest_warp_id']) == i:
                    out.append((a, i, b, k)); break
        else:
            jt.log('no reciprocal pair', a, b)
    return out

DOORS = [("LittlerootTown", "LittlerootTown_BrendansHouse_1F"), ("OldaleTown", "OldaleTown_PokemonCenter_1F"), ("PetalburgCity", "PetalburgCity_Gym"),
         ("RustboroCity", "RustboroCity_Mart"), ("DewfordTown", "DewfordTown_Gym"), ("SlateportCity", "SlateportCity_Harbor"),
         ("MauvilleCity", "MauvilleCity_PokemonCenter_1F"), ("VerdanturfTown", "VerdanturfTown_Mart"), ("FallarborTown", "FallarborTown_MoveRelearnersHouse"),
         ("LavaridgeTown", "LavaridgeTown_Gym_1F"), ("FortreeCity", "FortreeCity_House1"), ("LilycoveCity", "LilycoveCity_DepartmentStore_1F"),
         ("MossdeepCity", "MossdeepCity_SpaceCenter_1F"), ("SootopolisCity", "SootopolisCity_House1"), ("EverGrandeCity", "EverGrandeCity_PokemonCenter_1F")]
CAVES = [("GraniteCave_1F", "GraniteCave_B1F"), ("MeteorFalls_1F_1R", "MeteorFalls_1F_2R"), ("MtPyre_1F", "MtPyre_2F"),
         ("HoennVictoryRoad_1F", "VictoryRoad_B1F"), ("ShoalCave_LowTideEntranceRoom", "ShoalCave_LowTideInnerRoom")]

if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'all'
    pid = jt.start(2345)
    try:
        jt.boot()
        jt.command(1)
        time.sleep(1)
        jt.wait_idle(3, 60)
        if what in ('smoke', 'all'):
            r = []; smoke(r)
            jt.log('SMOKE DONE', sum(1 for x in r if x['ok']), '/', len(r))
        if what in ('retry', 'retryshots'):
            old = json.load(open(H + '/walk_results_interiors.json'))
            bad = [(r['from'], r['warp'], r['to']) for r in old if not r['ok']]
            r = [x for x in old if x['ok']]
            for n, wi, exp in bad:
                ok, last, tw = try_walk(n, wi)
                r.append({'from': n, 'warp': wi, 'to': exp, 'arrived': last, 'dest_warp_xy': tw, 'ok': bool(ok), 'retry': True})
                jt.log('WALK RETRY', 'PASS' if ok else 'FAIL', r[-1])
            json.dump(r, open(H + '/walk_results_interiors.json', 'w'), indent=1)
            jt.log('WALK DONE', sum(1 for x in r if x['ok']), '/', len(r))
        if what in ('retryshots', 'shots'):
            # screenshots of every map (the first smoke run's screenshots used a stale GPU register address: BGs missing)
            seen_l, rep = set(), []
            for n in INTERIORS:                      # one screenshot per distinct layout
                if MAPS[n]['layout'] not in seen_l:
                    seen_l.add(MAPS[n]['layout']); rep.append(n)
            for n in rep:
                x, y, how = spot(n)
                try:
                    s = warp(n, x, y); time.sleep(0.6)
                    ok = jt.mapname(s['group'], s['num']) == n
                    shot.render(jt, shot_dir + '/%s.png' % n)
                    jt.log('SHOT', 'PASS' if ok else 'FAIL', n)
                except Exception as e:
                    jt.log('SHOT FAIL', n, repr(e)[:150])
        if what in ('walk', 'all'):
            r = []
            walk(r, pick_pairs([(a, b) for a, b in DOORS] + CAVES))
            jt.log('WALK DONE', sum(1 for x in r if x['ok']), '/', len(r))
    finally:
        jt.stop()
