import sys,time; sys.path.insert(0,".")
import solve3 as S, build_suicune2 as B, lib, auto
T=lib.T
rows=B.mask(); H,W=len(rows),len(rows[0])
P=T.Pair(B.PAIR)
dom,own=S.domains(rows,{B.DOOR,B.SUICUNE},1); dom[B.DOOR]={0x0A9}
d={c:sorted(v) for c,v in dom.items()}
A=auto.auto_ids(rows)
pref=lambda c,v:3 if A.get(c)==v else (1 if v in own[c] else 0)
t=time.time()
try:
    T.solve(P,W,H,d,border=(0x71,)*4,pref=pref,seed=0,max_nodes=int(sys.argv[1]),log=lambda *a:None,scan=True)
except T.Fail as e: print(str(e)[:150])
print("time",time.time()-t)
