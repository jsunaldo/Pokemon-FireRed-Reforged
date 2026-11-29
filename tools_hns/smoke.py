import sys, os, json, time, struct
os.environ['HOENN_FR'] = '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-jmaps'
sys.path.insert(0, '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/tools_legacy/v3')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import re
import run as R
from drive import *
import shot
import hns_johto_check as C
import hns_batch as B

# GPUBUF from map file
mp = MAPF.read_text()
m = re.search(r'^\s+(0x[0-9a-f]+)\s+sGpuRegBuffer$', mp, re.M)
if m: shot.GPUBUF = int(m.group(1), 16)
else:
    m = re.search(r'\.bss\s+(0x[0-9a-f]+)\s+0x[0-9a-f]+\s+\S*gpu_regs\.o', mp)
    shot.GPUBUF = int(m.group(1), 16)
log('GPUBUF', hex(shot.GPUBUF))

FR = C.FR
G = json.loads((FR / 'data/maps/map_groups.json').read_text())
gi = G['group_order'].index(B.GROUP); order = G[B.GROUP]

def tiles(name):
    j = json.loads((FR / 'data/maps' / name / 'map.json').read_text())
    l = next(x for x in json.loads((FR / 'data/layouts/layouts.json').read_text())['layouts'] if x.get('id') == j['layout'])
    blocks = [v for (v,) in struct.iter_unpack('<H', (FR / l['blockdata_filepath']).read_bytes())]
    P, S = C.fr_paths(l['primary_tileset']), C.fr_paths(l['secondary_tileset'])
    pa, sa = C.attr_tables(P, '<I'), C.attr_tables(S, '<I')
    W, H = l['width'], l['height']
    def ok(x, y):
        if not (0 <= x < W and 0 <= y < H): return False
        v = blocks[y * W + x]; mm = v & 0x3FF
        at = pa[mm] if mm < 640 else sa[mm - 640]
        return ((v >> 10) & 3) == 0 and (at & 0x1FF) == 0
    return j, W, H, ok

def spot(name):
    j, W, H, ok = tiles(name)
    best = None
    for y in range(H):
        for x in range(W):
            if ok(x, y) and all(ok(x + dx, y + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1)):
                d = abs(x - W // 2) + abs(y - H // 2)
                if best is None or d < best[0]: best = (d, x, y)
    return best[1], best[2]

def main():
    which = sys.argv[1]
    e = R.boot()
    res = {}
    if which == 'smoke':
        for n in B.SCOPE:
            x, y = spot(n); num = order.index(n)
            s = e.warp(gi, num, x, y)
            time.sleep(1.5)
            st = e.snap()
            okk = st['group'] == gi and st['num'] == num and st['ow']
            p = e.shot('smoke_' + n) if okk else None
            res[n] = {'ok': okk, 'pos': e.pos(), 'snap': st, 'shot': p}
            R.check('warp+load ' + n, okk, str(e.pos()))
            if not okk: log('   state', st)
        json.dump(res, open(C.OUT / 'smoke_results.json', 'w'), indent=1, default=str)
    else:
        conns = json.load(open(C.OUT / 'connections.json'))['list']
        picks = [c for c in conns if (c['from'], c['to']) in [tuple(p.split('>')) for p in sys.argv[2:]]]
        for c in picks:
            A_, Bn, d, off = c['from'], c['to'], c['dir'], c['offset']
            ja, Wa, Ha, oka = tiles(A_); jb, Wb, Hb, okb = tiles(Bn)
            cand = []
            for t in range(max(0, off), min((Wa if d in ('up','down') else Ha), (Wb if d in ('up','down') else Hb) + off)):
                if d == 'up': a, b = (t, 0), (t - off, Hb - 1)
                elif d == 'down': a, b = (t, Ha - 1), (t - off, 0)
                elif d == 'left': a, b = (0, t), (Wb - 1, t - off)
                else: a, b = (Wa - 1, t), (0, t - off)
                if oka(*a) and okb(*b) and (d != 'right' or all(oka(x, a[1]) for x in range(min(127, a[0]), a[0] + 1))): cand.append((a, b))
            if not cand: R.check('connection %s->%s' % (A_, Bn), False, 'no passable pair'); continue
            a, b = cand[len(cand) // 2]
            e.warp(gi, order.index(A_), min(a[0], 127), a[1]); time.sleep(1)  # SetWarpDestination takes s8 coords
            e.keys(DK[{'up':'U','down':'D','left':'L','right':'R'}[d]])
            tgt = order.index(Bn)
            for _ in range(60):
                time.sleep(0.25)
                st = e.snap()
                if st['num'] == tgt and st['group'] == gi: break
            e.keys(0)
            e.wait_idle(20, 30); pos = e.pos()
            okk = e.snap()['num'] == tgt
            e.shot('conn_%s_to_%s' % (A_, Bn))
            R.check('walk %s %s -> %s' % (A_, d, Bn), okk, 'start %s expected near %s got %s' % (a, b, pos))
    json.dump(R.CHECK, open(C.OUT / ('checks_%s.json' % which), 'w'), indent=1)
    subprocess.run(['pkill', '-f', 'mGBA -g'])

main()
