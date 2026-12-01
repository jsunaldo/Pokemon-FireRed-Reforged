"""Hamiltonian ice-crack routes for the Sootopolis gym 1F rooms (static, from the layout): every thin-ice tile stepped on exactly once."""
import json, struct, sys, os
WT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.setrecursionlimit(10000)
def load():
    d = json.load(open(WT + '/data/maps/SootopolisCity_Gym_1F/map.json'))
    L = {l['id']: l for l in json.load(open(WT + '/data/layouts/layouts.json'))['layouts'] if l.get('id')}[d['layout']]
    w, h = L['width'], L['height']
    b = struct.unpack('<%dH' % (w * h), open(WT + '/' + L['blockdata_filepath'], 'rb').read())
    return w, h, b
def rooms():
    w, h, b = load()
    ice = {(x, y) for y in range(h) for x in range(w) if (b[y * w + x] & 0x3FF) in (648, 653)}
    return ice
def ham(cells, start, ends):
    cells = set(cells); n = len(cells)
    path = [start]; seen = {start}
    def nbrs(c): return [(c[0] + dx, c[1] + dy) for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)) if (c[0] + dx, c[1] + dy) in cells and (c[0] + dx, c[1] + dy) not in seen]
    def connected():
        rest = cells - seen
        if not rest: return True
        s0 = next(iter(rest)); st = [s0]; vis = {s0}
        while st:
            c = st.pop()
            for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
                m = (c[0] + dx, c[1] + dy)
                if m in rest and m not in vis: vis.add(m); st.append(m)
        return len(vis) == len(rest)
    def rec():
        if len(path) == n: return path[-1] in ends
        cur = path[-1]
        cand = sorted(nbrs(cur), key=lambda c: len(nbrs(c)))
        for c in cand:
            path.append(c); seen.add(c)
            if connected() and rec(): return True
            path.pop(); seen.discard(c)
        return False
    return list(path) if rec() else None
def routes():
    ice = rooms()
    A = {c for c in ice if 17 <= c[1] <= 19}; B = {c for c in ice if 12 <= c[1] <= 14}; C = {c for c in ice if 6 <= c[1] <= 9}
    return {'A': (A, ham(A, (8, 19), {(8, 17)})), 'B': (B, ham(B, (8, 14), {(8, 12)})), 'C': (C, ham(C, (8, 9), {(8, 6)}))}
if __name__ == '__main__':
    for k, (cells, p) in routes().items(): print(k, len(cells), p)
