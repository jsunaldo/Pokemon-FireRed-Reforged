import sys; sys.path.insert(0,".")
import solve3 as S, build_suicune2 as B, lib
T=lib.T
rows=B.mask(); H,W=len(rows),len(rows[0])
P=T.Pair(B.PAIR)
dom,own=S.domains(rows,{B.DOOR,B.SUICUNE},1)
ALL=sorted(S.EXPAND)
def feasible(x0,y0,x1,y1):
    w,h=x1-x0,y1-y0
    d={(x,y):sorted(dom[(x0+x,y0+y)]) for y in range(h) for x in range(w)}
    try:
        T.solve(P,w,h,d,border=(0x71,)*4,max_nodes=1,log=lambda *a:None,free_edges=ALL); return True
    except T.Fail as e:
        return "node limit" in str(e)
bad=[]
for y0 in range(0,H-11,4):
    for x0 in range(0,W-11,4):
        if not feasible(x0,y0,min(W,x0+12),min(H,y0+12)): bad.append((x0,y0))
print(len(bad),bad[:40])
for (x0,y0) in bad[:6]:
    print(x0,y0); 
    for y in range(y0,y0+12): print("   ",rows[y][x0:x0+12])
