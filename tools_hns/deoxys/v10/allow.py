"""allow.py : writes SpaceAsteroid's outer-edge tile exceptions into lint/map_lint_allow.json.

Owner decision (Jason, 2026-11-30), SpaceAsteroid only: where the asteroid's rock meets the black void, 2x2
windows that vanilla never has are allowed, so the rock can be round. A window counts as outer edge when one of
its cells is void, a void-side lip (26B/270-274/278/279) or the outermost rock ring (a rock cell touching the
void). Every other window must stay exact vanilla: this script refuses to allowlist anything else."""
import sys, json
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / 'lint'))
import solve as S
import map_lint as ML
MAP = 'SpaceAsteroid'
WHY = {'void': 'outer edge: rock rim meets the black void (round asteroid silhouette); owner-approved 2026-11-30 for SpaceAsteroid void edge only',
       'chunk': 'outer edge: floating rock chunk in the void (edge pieces on all sides); owner-approved 2026-11-30 for SpaceAsteroid void edge only'}

def main():
    rows = S.load(HERE / 'd.txt')
    C, deb = S.classes(rows)
    H, W = len(C), len(C[0])
    g = lambda x, y: C[y][x] if 0 <= x < W and 0 <= y < H else '~'
    V = lambda x, y: g(x, y) in '~r'
    def edge_cell(x, y):
        if V(x, y): return True
        return any(V(a, b) for a in (x - 1, x, x + 1) for b in (y - 1, y, y + 1))
    # which rock cells belong to a floating chunk (not 4-connected to the main body)
    from collections import deque
    rock = {(x, y) for y in range(H) for x in range(W) if g(x, y) not in '~r'}
    start = max(rock, key=lambda c: -abs(c[0] - W // 2) - abs(c[1] - H // 2))
    main_ = {start}; q = deque([start])
    while q:
        x, y = q.popleft()
        for n in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if n in rock and n not in main_: main_.add(n); q.append(n)
    m = ML.MapView(MAP, False)
    vs = [v for v in ML.check_tiles(m) if v['check'] == 'tile']
    bad, ents = [], []
    for v in vs:
        cells = [(v['x'], v['y']), (v['x'] + 1, v['y']), (v['x'], v['y'] + 1), (v['x'] + 1, v['y'] + 1)]
        if not any(edge_cell(*c) for c in cells):
            bad.append(v); continue
        kind = 'chunk' if any(c in rock and c not in main_ for c in cells) else 'void'
        ents.append({'map': MAP, 'check': 'tile', 'x': v['x'], 'y': v['y'], 'ids': v['ids'], 'why': WHY[kind],
                     'approved': True, 'approved_by': 'owner (Jason) 2026-11-30: SpaceAsteroid void edge only'})
    if bad:
        print('INTERIOR tile violations (not allowlisted):', [(v['x'], v['y'], v['ids']) for v in bad]); sys.exit(1)
    p = ML.ALLOW
    d = json.loads(p.read_text())
    d['entries'] = [e for e in d['entries'] if e.get('map') != MAP] + ents
    p.write_text(json.dumps(d, indent=2) + '\n')
    print('allowlisted %d outer-edge windows for %s (%d void rim, %d floating chunks)' % (
        len(ents), MAP, sum(e['why'] == WHY['void'] for e in ents), sum(e['why'] == WHY['chunk'] for e in ents)))

if __name__ == '__main__':
    main()
