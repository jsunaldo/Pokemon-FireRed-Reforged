"""Primitive tester: solve a small mask exactly (class domains only first, then growing) and report widening."""
import sys, time; sys.path.insert(0,'.')
import build_raikou3 as B, tilesolve as T, gsolve
P=T.Pair(B.PAIR)
def solve_mask(rows, fixed=None, hard=(), rounds=60, log=lambda *a:None, widen=True, max_nodes=6000):
    H,W=len(rows),len(rows[0])
    cls_at={(x,y):B.LEG[rows[y][x]] for y in range(H) for x in range(W)}
    fx=fixed or {}
    t=time.time()
    try:
        if widen:
            ids,own,extra=gsolve.solve(P,W,H,cls_at,B.CLASSES,B.EXPAND,fx,set(hard),(0x071,)*4,rounds=rounds,log=log,max_nodes=max_nodes)
            n=sum(1 for c in extra if extra[c])
        else:
            dom={c:sorted(B.CLASSES[cls_at[c]]["domain"]) for c in cls_at}
            for c,(m,_,_) in fx.items(): dom[c]=[m]
            ids=T.solve(P,W,H,dom,border=(0x71,)*4,log=lambda *a:None,max_nodes=4000); n=0
        return True,n,round(time.time()-t,1),ids
    except Exception as e:
        return False,str(e)[:150],round(time.time()-t,1),None
def canvas(W=24,H=22,fill="#"):
    return [[fill]*W for _ in range(H)]
def rect(g,x0,y0,x1,y1,ch):
    for y in range(y0,y1+1):
        for x in range(x0,x1+1): g[y][x]=ch
def show(g): return ["".join(r) for r in g]
if __name__=="__main__":
    tests={}
    g=canvas(); rect(g,4,4,19,15,"."); tests["floor rect"]=g
    g=canvas(); rect(g,4,4,19,15,"."); rect(g,8,8,12,10,"g"); tests["grass patch 5x3 inset"]=g
    g=canvas(); rect(g,4,4,19,15,"."); rect(g,8,7,12,11,"#"); tests["rock pillar 5x5"]=g
    g=canvas(); rect(g,4,4,19,15,"."); rect(g,9,8,12,9,"#"); tests["rock pillar 4x2"]=g
    g=canvas(); rect(g,4,4,19,15,"."); rect(g,7,9,16,9,"L"); tests["ledge row mid"]=g
    g=canvas(); rect(g,4,4,19,15,"."); rect(g,4,9,16,9,"L"); tests["ledge row from wall"]=g
    g=canvas(); rect(g,4,4,19,15,"."); rect(g,4,9,19,9,"L"); tests["ledge row full"]=g
    for k,g in tests.items():
        r=solve_mask(show(g)); print(k,r[:3],flush=True)
