import sys, os, json, time, struct, re, subprocess
os.environ['HOENN_FR'] = '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-jint'
sys.path.insert(0, '/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/tools_legacy/v3')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run as R
from drive import *
import shot
import hns_johto_check as C
import hns_batch as B
import hns_interiors as I

mp = MAPF.read_text()
m = re.search(r'^\s+(0x[0-9a-f]+)\s+sGpuRegBuffer$', mp, re.M)
if m: shot.GPUBUF = int(m.group(1), 16)
else:
    m = re.search(r'\.bss\s+(0x[0-9a-f]+)\s+0x[0-9a-f]+\s+\S*gpu_regs\.o', mp)
    shot.GPUBUF = int(m.group(1), 16)
log('GPUBUF', hex(shot.GPUBUF))

FR = C.FR
Gj = json.loads((FR / 'data/maps/map_groups.json').read_text())
LOC = {}
for gname in (B.GROUP,) + I.GROUPS:
    gi_ = Gj['group_order'].index(gname)
    for k, nm in enumerate(Gj[gname]): LOC[nm] = (gi_, k)
MJ = {}
def mapjson(nm):
    if nm not in MJ: MJ[nm] = json.loads((FR / 'data/maps' / nm / 'map.json').read_text())
    return MJ[nm]
ID2N = {}
for nm in LOC: ID2N[mapjson(nm)['id']] = nm
LAY = {l['id']: l for l in json.loads((FR / 'data/layouts/layouts.json').read_text())['layouts'] if 'id' in l}

def grid(name):
    j = mapjson(name); l = LAY[j['layout']]
    blocks = [v for (v,) in struct.iter_unpack('<H', (FR / l['blockdata_filepath']).read_bytes())]
    P, S = C.fr_paths(l['primary_tileset']), C.fr_paths(l['secondary_tileset'])
    pa, sa = C.attr_tables(P, '<I'), C.attr_tables(S, '<I')
    W, H = l['width'], l['height']; G = {}
    for y in range(H):
        for x in range(W):
            v = blocks[y * W + x]; mm = v & 0x3FF
            at = pa[mm] if mm < 640 else sa[mm - 640]
            G[(x, y)] = ((v >> 10) & 3, at & 0x1FF, (at >> 24) & 7, v >> 12)
    return j, G, W, H

def spot(name):
    j, G, W, H = grid(name)
    warps = {(w['x'], w['y']) for w in j['warp_events']}
    def ok(p, strict):
        if p not in G or p in warps: return False
        c, beh, enc, el = G[p]
        return c == 0 and (beh == 0 or not strict)
    best = None
    for strict in (True, False):
        for (x, y) in G:
            if ok((x, y), strict) and all(ok((x + dx, y + dy), strict) for dx in (-1, 0, 1) for dy in (-1, 0, 1)) if strict else ok((x, y), False):
                d = abs(x - W // 2) + abs(y - H // 2)
                if best is None or d < best[0]: best = (d, x, y)
        if best: return best[1], best[2]
    return None

def warp_to(e, name, x, y):
    g, n = LOC[name]
    return e.warp(g, n, x, y)

def cur(e):
    s = e.snap()
    for nm, (g, n) in LOC.items():
        if (g, n) == (s['group'], s['num']): return nm
    return None

def door_test(e, A, widx, label):
    ja, GA, Wa, Ha = grid(A)
    w = ja['warp_events'][widx]
    B_ = ID2N[w['dest_map']]; jb, GB, Wb, Hb = grid(B_)
    j = int(w['dest_warp_id']); bw = jb['warp_events'][j]
    wx, wy = w['x'], w['y']
    res = {'label': label, 'from': A, 'warp': widx, 'to': B_, 'expect_dest': (bw['x'], bw['y']), 'steps': []}
    # approach: any passable neighbour, step onto the warp tile
    tried = []
    entered = False
    for d in ('D', 'U', 'L', 'R'):
        dx, dy = DV[d]; n = (wx - dx, wy - dy)   # neighbour from which pressing d steps onto the warp tile
        if n not in GA or GA[n][0] or n in {(q['x'], q['y']) for q in ja['warp_events']}: continue
        warp_to(e, A, *n); time.sleep(0.5)
        e.wait_idle(10, 20)
        if cur(e) != A: tried.append((d, 'warp-in failed')); continue
        e.keys(DK[d])
        for _ in range(40):
            time.sleep(0.2)
            if cur(e) == B_: break
        e.keys(0)
        e.wait_idle(20, 30)
        tried.append((d, cur(e)))
        if cur(e) == B_: entered = True; res['entered_via'] = d; break
    res['tried'] = tried
    if not entered:
        R.check('door %s: %s w%d -> %s' % (label, A, widx, B_), False, 'never entered ' + str(tried)); return res
    p = e.pos(); res['arrive_pos'] = p
    near = abs(p[0] - bw['x']) <= 1 and abs(p[1] - bw['y']) <= 1
    res['arrive_ok'] = near
    res['shot_in'] = e.shot('door_%s_in_%s' % (label, B_))
    # walk back: any warp of B whose dest is A
    exits = [(i, q) for i, q in enumerate(jb['warp_events']) if ID2N.get(q['dest_map']) == A]
    back = False
    for i, q in exits:
        tgt = (q['x'], q['y'])
        if e.pos() == tgt:
            # arrived ON the warp tile (stairs/ladder/gate): step off to a passable neighbour, then step back on
            allw = {(q2['x'], q2['y']) for q2 in jb['warp_events']}
            ad = {0x62: 'R', 0x63: 'L', 0x64: 'U', 0x65: 'D'}.get(GB[tgt][1])
            if ad:   # arrow-warp tile: press its own direction straight away
                e.keys(DK[ad])
                for _ in range(15):
                    time.sleep(0.2)
                    if cur(e) == A: break
                e.keys(0)
            for d in (() if cur(e) == A else ('D', 'U', 'L', 'R')):
                dx, dy = DV[d]; nb = (tgt[0] + dx, tgt[1] + dy)
                if nb not in GB or GB[nb][0] or nb in allw: continue
                opp = {'D': 'U', 'U': 'D', 'L': 'R', 'R': 'L'}[d]
                e.keys(DK[d]); time.sleep(0.45); e.keys(0); e.wait_idle(10, 20)
                e.keys(DK[opp])
                for _ in range(15):
                    time.sleep(0.2)
                    if cur(e) == A: break
                e.keys(0)
                if cur(e) != A:
                    for d2 in ('R', 'L', 'U', 'D'):   # arrow-warp tiles need the arrow's own direction
                        e.keys(DK[d2])
                        for _ in range(12):
                            time.sleep(0.2)
                            if cur(e) == A: break
                        e.keys(0)
                        if cur(e) == A: break
                if cur(e) == A: break
        else:
            r = R.walk_to(e, GB, tgt)
            if cur(e) != A and e.pos() == tgt:
                for d in ('D', 'L', 'R', 'U'):
                    e.keys(DK[d])
                    for _ in range(15):
                        time.sleep(0.2)
                        if cur(e) == A: break
                    e.keys(0)
                    if cur(e) == A: break
        e.wait_idle(20, 30)
        if cur(e) == A:
            back = True; res['exit_idx'] = i; break
    res['back_ok'] = back
    if back:
        q = jb['warp_events'][res['exit_idx']]; ea = ja['warp_events'][int(q['dest_warp_id'])]
        p2 = e.pos(); res['return_pos'] = p2; res['return_expect'] = (ea['x'], ea['y'])
        res['return_near'] = abs(p2[0] - ea['x']) <= 1 and abs(p2[1] - ea['y']) <= 1
        res['shot_out'] = e.shot('door_%s_out_%s' % (label, A))
    R.check('door %s: %s w%d -> %s -> back' % (label, A, widx, B_), entered and near and back and res.get('return_near', False),
            'arrive %s exp %s | return %s exp %s' % (p, (bw['x'], bw['y']), res.get('return_pos'), res.get('return_expect')))
    return res

def find_warp(A, B_):
    j = mapjson(A)
    for i, w in enumerate(j['warp_events']):
        if ID2N.get(w['dest_map']) == B_: return i
    raise KeyError((A, B_))

DOORS = [
    ('NewBarkTown', 'NewBarkTown_PlayersHouse_1F', 'town house'), ('NewBarkTown_PlayersHouse_1F', 'NewBarkTown_PlayersHouse_2F', 'stairs 1F-2F'),
    ('CherrygroveCity', 'CherrygroveCity_PokemonCenter', 'pokemon center'), ('CherrygroveCity', 'CherrygroveCity_Mart', 'mart'),
    ('VioletCity', 'VioletCity_Gym', 'GYM'), ('VioletCity', 'SproutTower_1F', 'dungeon'), ('SproutTower_1F', 'SproutTower_2F', 'dungeon ladder'),
    ('GoldenrodCity', 'GoldenrodCity_DepartmentStore_1F', 'dept store'), ('GoldenrodCity_DepartmentStore_1F', 'GoldenrodCity_DepartmentStoreElevator', 'dept store elevator'),
    ('Route32', 'UnionCave_1F', 'dungeon'), ('UnionCave_1F', 'UnionCave_B1F', 'dungeon ladder'),
    ('Route29', 'Gate_Route29_Route46', 'gate'), ('AzaleaTown', 'Gate_AzaleaTown_IlexForest', 'gate'),
    ('EcruteakCity', 'EcruteakCity_Gym', 'GYM 2'), ('OlivineCity', 'OlivineCity_Lighthouse', 'lighthouse'),
    ('EcruteakCity', 'EcruteakCity_PokemonCenter', 'pokemon center 2'),
]

def main():
    which = sys.argv[1]
    e = R.boot()
    res = {}
    if which == 'smoke':
        names = [n for g_ in I.GROUPS for n in Gj[g_]]
        part = sys.argv[2:] 
        if part: names = [n for n in names if n in part]
        for n in names:
            sp = spot(n)
            if sp is None: R.check('warp+load ' + n, False, 'no passable tile'); continue
            g, num = LOC[n]
            e.warp(g, num, *sp); time.sleep(1.2)
            st = e.snap(); okk = st['group'] == g and st['num'] == num and st['ow']
            p = e.shot('smoke_int_' + n) if okk else None
            res[n] = {'ok': okk, 'pos': e.pos(), 'spot': sp, 'snap': st, 'shot': p}
            R.check('warp+load ' + n, okk, str(e.pos()))
            if not okk: e = R.boot()
        json.dump(res, open(C.OUT / 'smoke_results_interiors.json', 'w'), indent=1, default=str)
    else:
        out = []
        sel = sys.argv[2:]
        for A, B_, label in DOORS:
            if sel and A + ':' + B_ not in sel: continue
            try:
                out.append(door_test(e, A, find_warp(A, B_), label.replace(' ', '_')))
            except Exception as ex:
                R.check('door %s %s' % (A, B_), False, 'exception %r' % ex)
        json.dump(out, open(C.OUT / 'door_walk_results.json', 'w'), indent=1, default=str)
    json.dump(R.CHECK, open(C.OUT / ('checks_interiors_%s.json' % which), 'w'), indent=1)
    subprocess.run(['pkill', '-f', 'mGBA -g hns.gba'])

main()
