import json, sys
sys.path.insert(0, '../v9'); import gr
ids = {tuple(map(int, k.split(','))): v for k, v in json.load(open(sys.argv[1])).items()}
x0, y0, x1, y1 = map(int, sys.argv[2:6])
g = [[ids[(x, y)] for x in range(x0, x1)] for y in range(y0, y1)]
gr.render(g, 'ids' if '--ids' in sys.argv else False, 2).save(sys.argv[6]); print(sys.argv[6])
