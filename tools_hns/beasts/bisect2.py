import sys; sys.path.insert(0,'.')
from prim import *
import build_raikou3 as B, tilesolve as T
def strict(g,fx=None,max_nodes=9000):
    rows=show(g); H,W=len(rows),len(rows[0])
    cls_at={(x,y):B.LEG[rows[y][x]] for y in range(H) for x in range(W)}
    dom={c:sorted(B.CLASSES[cls_at[c]]["domain"]) for c in cls_at}
    for c,(m,_,_) in (fx or {}).items(): dom[c]=[m]
    try:
        T.solve(P,W,H,dom,border=(0x71,)*4,log=lambda *a:None,max_nodes=max_nodes); return "OK"
    except T.Fail as e: return "FAIL "+str(e)[-120:]
