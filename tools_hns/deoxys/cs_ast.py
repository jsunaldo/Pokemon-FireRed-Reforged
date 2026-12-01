"""cs_ast.py - solve SpaceAsteroid with csolve (AC-3 + dom/wdeg + restarts + texture coherence ordering)
using build_asteroid's soft class domains. Writes asteroid_ids.json."""
import json, os, sys, time
sys.path.insert(0, '.')
import build_asteroid as B, tilesolve as T, csolve, actx, lns_ast
os.environ.setdefault("SOFT", "all")
captured = {}
def fake(P, W, H, dom, border, pref, **kw):
    captured.update(P=P, W=W, H=H, dom=dom, border=border, pref=pref)
    raise SystemExit(0)
T.solve = fake
try:
    B.main()
except SystemExit:
    pass
c = captured
import ipair
IP = ipair.interior_pair(B.PAIR, keep_pad_ids=(0x276,))
if os.environ.get('INTERIOR') == '1':
    c['P'] = IP
else:
    c['P'].C.count = IP.C.count   # order by drawn (interior) seams; padded edge windows stay legal but last
rows = B.load_rows()
def weight(x, y, v):
    return float(os.environ.get('CW', '50')) if v in lns_ast.CLS[rows[y][x]] else 0.0
t = time.time()
ids = csolve.solve(c['P'], c['W'], c['H'], c['dom'], c['border'], weight=weight, raster=os.environ.get("RASTER") == "1",
                   max_nodes=int(os.environ.get("MAXN", "400000")), log=print, seed=int(os.environ.get("SEED", "0")))
print("solved in %.0fs" % (time.time() - t))
json.dump({f"{x},{y}": v for (x, y), v in ids.items()}, open('asteroid_ids.json', 'w'))
for y in range(c['H']):
    print("".join(('*' if actx.cls(ids[(x, y)]) != rows[y][x] else actx.cls(ids[(x, y)])) for x in range(c['W'])).replace("~", " ") + "|")
