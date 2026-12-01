"""rend.py IDS.json OUT.png [--ids] [--marks x,y;x,y] : render an id grid with the SpaceAsteroid pair."""
import sys, json
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'v9'))
import gr
ids = {tuple(map(int, k.split(','))): v for k, v in json.load(open(sys.argv[1])).items()}
W = max(x for x, _ in ids) + 1; H = max(y for _, y in ids) + 1
g = [[ids[(x, y)] for x in range(W)] for y in range(H)]
marks = None
if '--marks' in sys.argv:
    m = sys.argv[sys.argv.index('--marks') + 1]
    marks = [tuple(map(int, p.split(','))) for p in m.split(';') if p]
lab = 'ids' if '--ids' in sys.argv else 'grid'
gr.render(g, lab, 2 if lab == 'ids' else 1, marks).save(sys.argv[2]); print(sys.argv[2])
