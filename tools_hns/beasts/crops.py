import sys; sys.path.insert(0,".")
import build_suicune2 as B, lib
T=lib.T
rows=B.mask(); H,W=len(rows),len(rows[0])
P=T.Pair(B.PAIR)
ALL=sorted(set(i for t in P.S for i in t))
def test(x0,y0,x1,y1):
    # sub-map x0..x1,y0..y1 inclusive; outside = border pad free? we solve a (w x h) map whose border is 071 only if on real edge
    w,h=x1-x0+1,y1-y0+1
    dom={(x,y):list(B.CLASSES[rows[y0+y][x0+x]]["domain"]) for y in range(h) for x in range(w)}
    # free border: use a layout where the outer ring cells are free by padding with 1 free ring
    full={}
    for y in range(h+2):
        for x in range(w+2):
            if 1<=x<=w and 1<=y<=h: full[(x,y)]=dom[(x-1,y-1)]
            else: full[(x,y)]=ALL
    # border cells of that map are also constrained by 071 pad; make pad window irrelevant: use sloppy border from any rock
    try:
        T.solve(P,w+2,h+2,full,border=(0x71,)*4,max_nodes=3000,log=lambda *a:None); return True,None
    except T.Fail as e: return False,str(e)[:200]
step=6
for y0 in range(0,H-8,step):
    for x0 in range(0,W-8,step):
        ok,m=test(x0,y0,min(x0+9,W-1),min(y0+9,H-1))
        if not ok: print((x0,y0),m)
