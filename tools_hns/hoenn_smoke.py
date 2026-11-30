"""Hoenn outdoor maps smoke + grass-battle + connection-walk test (mGBA headless via the jt harness).
Usage: hoenn_smoke.py [smoke|grass|walk|all]
Setup: copy tools_hns/reach/harness/jt.py (newest) + hoenn_smoke_frl_jtest.c (= frl_jtest.c) into a scratch dir H with a base.sav and
a clone/ of this worktree built with the test hook (make_clone.sh); point jt.H / jt.WT at them.  Port 2345 is shared with other agents:
jt.start() polls until it is free and only talks to its own mGBA pid.  Evidence: docs/hoenn_maps/{smoke,grass,walk}_results.json."""
import sys, os, json, re, struct, time
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
WT = '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-hmaps'
sys.path.insert(0, WT + '/tools_hns')
os.environ['HOENN_FR'] = WT
import jt
import shot
import hoenn_batch as B
import hoenn_render as R

shot_dir = H + '/shots'; os.makedirs(shot_dir, exist_ok=True)
m = re.search(r'^\s+(0x[0-9a-f]+)\s+sGpuRegBuffer$', jt.MAPTXT, re.M)
if not m:
    m = re.search(r'\.bss\s+(0x[0-9a-f]+)\s+0x[0-9a-f]+\s+\S*gpu_regs\.o', jt.MAPTXT)
shot.GPUBUF = int(m.group(1), 16) if m else None
jt.log('GPUBUF', hex(shot.GPUBUF) if shot.GPUBUF else None)

G = json.loads(open(WT + '/data/maps/map_groups.json').read())
GI = G['group_order'].index('gMapGroup_Hoenn'); ORDER = G['gMapGroup_Hoenn']
LAY = {l['id']: l for l in json.loads(open(WT + '/data/layouts/layouts.json').read())['layouts'] if 'id' in l}
MAPS = {n: json.loads(open(WT + '/data/maps/%s/map.json' % n).read()) for n in ORDER}

def tables(n):
    j = MAPS[n]; l = LAY[j['layout']]
    P, S = R.fr_tileset_paths(l['primary_tileset']), R.fr_tileset_paths(l['secondary_tileset'])
    at = lambda p: struct.unpack('<%dI' % (len((p[3] / 'metatile_attributes.bin').read_bytes()) // 4), (p[3] / 'metatile_attributes.bin').read_bytes())
    pa, sa = at(P), at(S)
    W, Hh = l['width'], l['height']
    blocks = [v for (v,) in struct.iter_unpack('<H', (R.FR / l['blockdata_filepath']).read_bytes())]
    def cell(x, y):
        v = blocks[y * W + x]; mid = v & 0x3FF
        a = pa[mid] if mid < 640 else sa[mid - 640]
        return v, a
    def land(x, y):          # free, flat, plain ground (no grass/water/ledge)
        if not (0 <= x < W and 0 <= y < Hh): return False
        v, a = cell(x, y)
        return ((v >> 10) & 3) == 0 and (a & 0x1FF) == 0 and ((a >> 24) & 7) == 0
    return W, Hh, land, cell

def spot(n):
    W, Hh, land, _ = tables(n)
    objs = {(o['x'], o['y']) for o in MAPS[n].get('object_events', [])} | {(w['x'], w['y']) for w in MAPS[n].get('warp_events', [])}
    best = None
    for y in range(Hh):
        for x in range(W):
            if (x, y) in objs: continue
            if land(x, y) and all(land(x + dx, y + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1)):
                d = abs(x - W // 2) + abs(y - Hh // 2)
                if best is None or d < best[0]: best = (d, x, y)
    if best: return best[1], best[2], 'land'
    # water maps: any surfable-looking cell (no battle reliance); just centre
    return W // 2, Hh // 2, 'centre'

def warp(n, x, y):
    jt.wait_idle(2, 60)
    jt.command(2, GI, ORDER.index(n), x, y)
    time.sleep(1.0)
    return jt.wait_idle(5, 90)

def smoke(res):
    for n in ORDER:
        x, y, how = spot(n)
        t0 = time.time()
        try:
            s = warp(n, x, y)
            t1 = jt.S()['tick']; time.sleep(1.5); t2 = jt.S()['tick']
            ok = jt.mapname(s['group'], s['num']) == n and t2 > t1
            path = shot_dir + '/%s.png' % n
            try: shot.render(jt, path)
            except Exception as e: jt.log('shot failed', n, e)
            res.append({'map': n, 'spot': [x, y, how], 'now': [jt.mapname(s['group'], s['num']), s['x'], s['y']], 'alive': t2 > t1, 'ok': ok})
        except Exception as e:
            res.append({'map': n, 'spot': [x, y, how], 'ok': False, 'error': repr(e)[:200]})
            jt.log('FAIL', n, repr(e)[:200])
            try: jt.wait_idle(3, 30)
            except Exception: pass
        jt.log('SMOKE', 'PASS' if res[-1]['ok'] else 'FAIL', n, res[-1])
        json.dump(res, open(H + '/smoke_results.json', 'w'), indent=1)

OPP = {'up': 'down', 'down': 'up', 'left': 'right', 'right': 'left'}
KEY = {'up': jt.UP, 'down': jt.DOWN, 'left': jt.LEFT, 'right': jt.RIGHT}
FACE = {'up': 'UP', 'down': 'DOWN', 'left': 'LEFT', 'right': 'RIGHT'}

def walk_candidates():
    out = []
    byid = {MAPS[n]['id']: n for n in ORDER}
    for n in ORDER:
        W, Hh, land, _ = tables(n)
        for c in MAPS[n].get('connections', []):
            dn = byid[c['map']]; dW, dH, dland, _ = tables(dn)
            d, off = c['direction'], c['offset']
            if d in ('up', 'down'):
                rng = range(max(0, off), min(W, dW + off))
                pick = None
                for x in rng:
                    y = 0 if d == 'up' else Hh - 1
                    ty = dH - 1 if d == 'up' else 0
                    if land(x, y) and dland(x - off, ty):
                        pick = (x, y); break
            else:
                rng = range(max(0, off), min(Hh, dH + off))
                pick = None
                for y in rng:
                    x = 0 if d == 'left' else W - 1
                    tx = dW - 1 if d == 'left' else 0
                    if land(x, y) and dland(tx, y - off):
                        pick = (x, y); break
            if pick: out.append((n, d, dn, pick))
    return out

def walk(res):
    cands = walk_candidates()
    jt.log('walk candidates', len(cands))
    done = 0
    for n, d, dn, (x, y) in cands:
        if done >= 16: break
        try:
            warp(n, x, y)
            jt.command(3, {'up': 2, 'down': 1, 'left': 3, 'right': 4}[d])
            time.sleep(0.5)
            jt.poke(jt.GKEYS, KEY[d].to_bytes(2, 'little'))
            t0 = time.time(); s = None
            while time.time() - t0 < 12:
                s = jt.S()
                if jt.mapname(s['group'], s['num']) == dn and s['idle']: break
                time.sleep(0.2)
            jt.poke(jt.GKEYS, (0).to_bytes(2, 'little'))
            now = jt.mapname(s['group'], s['num'])
            ok = now == dn
            res.append({'from': n, 'dir': d, 'to': dn, 'start': [x, y], 'arrived': [now, s['x'], s['y']], 'ok': ok})
            jt.log('WALK', 'PASS' if ok else 'FAIL', n, d, dn, res[-1]['arrived'])
            try: shot.render(jt, shot_dir + '/walk_%s_%s_%s.png' % (n, d, dn))
            except Exception as e: pass
            done += 1
        except Exception as e:
            res.append({'from': n, 'dir': d, 'to': dn, 'ok': False, 'error': repr(e)[:200]})
            jt.log('WALK FAIL', n, d, dn, repr(e)[:200])
            jt.poke(jt.GKEYS, (0).to_bytes(2, 'little'))
        json.dump(res, open(H + '/walk_results.json', 'w'), indent=1)


def species_val(names):
    import subprocess
    src = '#include "constants/species.h"\n' + ''.join('@@%d@@ %s\n' % (i, n) for i, n in enumerate(names))
    out = subprocess.run(['arm-none-eabi-gcc', '-E', '-P', '-x', 'c', '-', '-I', WT + '/include'], input=src, capture_output=True, text=True, cwd=WT).stdout
    res = {}
    for l in out.splitlines():
        m = re.match(r'@@(\d+)@@ (.*)$', l)
        if m: res[names[int(m.group(1))]] = eval(m.group(2))
    return res

def grass(res, names=('Route102', 'Route119')):
    W = json.loads(open(WT + '/src/data/wild_encounters.json').read())['wild_encounter_groups'][0]['encounters']
    for n in names:
        mid = MAPS[n]['id']
        e = next(x for x in W if x['map'] == mid)
        sp = {m['species'] for m in e['land_mons']['mons']}
        vals = species_val(sorted(sp)); allowed = set(vals.values())
        Wd, Hh, land, cell = tables(n)
        best = None
        for y in range(1, Hh - 1):
            for x in range(1, Wd - 1):
                ok = True
                for dx in (-1, 0, 1):
                    v, a = cell(x + dx, y)
                    if ((v >> 10) & 3) != 0 or ((a >> 24) & 7) != 1 or (a & 0x1FF) != 2: ok = False
                if ok:
                    d = abs(x - Wd // 2) + abs(y - Hh // 2)
                    if best is None or d < best[0]: best = (d, x, y)
        if not best:
            res.append({'map': n, 'ok': False, 'error': 'no grass row'}); continue
        _, x, y = best
        warp(n, x, y)
        t0 = time.time(); s = None; k = 0
        while time.time() - t0 < 90:
            jt.poke(jt.GKEYS, (jt.LEFT if k % 2 == 0 else jt.RIGHT).to_bytes(2, 'little')); time.sleep(0.5); k += 1
            s = jt.S()
            if s['battle']: break
        jt.poke(jt.GKEYS, (0).to_bytes(2, 'little'))
        if s and s['battle']:
            time.sleep(1.0); s = jt.S()
            en = [v for v in s['eSp'] if v]
            lv = [l for l in s['eLv'] if l]
            ok = bool(en) and en[0] in allowed
            try: shot.render(jt, shot_dir + '/battle_%s.png' % n)
            except Exception: pass
            res.append({'map': n, 'enemy_species': en, 'levels': lv, 'allowed': sorted(allowed), 'ok': ok})
        else:
            res.append({'map': n, 'ok': False, 'error': 'no battle in 90 s'})
        jt.log('GRASS', 'PASS' if res[-1]['ok'] else 'FAIL', n, res[-1])
        try:
            jt.autopilot(True)
            jt.wait_idle(3, 120)
        finally:
            jt.autopilot(False)
        json.dump(res, open(H + '/grass_results.json', 'w'), indent=1)


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'all'
    pid = jt.start(2345)
    try:
        jt.boot()
        jt.command(1)       # Setup: party, flags
        time.sleep(1)
        jt.wait_idle(3, 60)
        if what in ('smoke', 'all'):
            r = []; smoke(r)
            jt.log('SMOKE DONE', sum(1 for x in r if x['ok']), '/', len(r))
        if what in ('grass', 'all'):
            r = []; grass(r)
            jt.log('GRASS DONE', sum(1 for x in r if x['ok']), '/', len(r))
        if what in ('walk', 'all'):
            r = []; walk(r)
            jt.log('WALK DONE', sum(1 for x in r if x['ok']), '/', len(r))
    finally:
        jt.stop()
