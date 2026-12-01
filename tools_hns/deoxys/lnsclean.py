"""lnsclean.py IN.json OUT.json [K] [BORDER]: local repair - for every non-071 rock cell farther than K from walkable ground,
re-solve a square window around it with the core forced to 071 and a free rock ring; keep only valid improvements."""
import sys, json, os; sys.path.insert(0,'.')
import actx, tilesolve as T, lns_ast
ids={tuple(map(int,k.split(','))):v for k,v in json.load(open(sys.argv[1])).items()}
W=max(x for x,_ in ids)+1; H=max(y for _,y in ids)+1
K=int(sys.argv[3]) if len(sys.argv)>3 else 1
BORD=int(sys.argv[4],16) if len(sys.argv)>4 else 0x71
P=T.Pair(actx.PAIR); known=set(P.idx[0].keys())
ROCK=lns_ast.CLS['#']&known
walk={c for c,v in ids.items() if actx.cls(v) in '.=,'}
def dist(x,y):
    return min([max(abs(a-x),abs(b-y)) for (a,b) in walk if abs(a-x)<=K+2 and abs(b-y)<=K+2]+[99])
D={c:dist(*c) for c in ids}
S=int(os.environ.get('S',K+1)) - 1
def bad(ids): return [c for c in ids if D[c]>S and actx.cls(ids[c])=='#' and ids[c]!=0x71]
for rnd in range(int(os.environ.get('ROUNDS','4'))):
    b=bad(ids); print('round',rnd,'stray',len(b),flush=True)
    if not b: break
    for (cx,cy) in b:
        if ids[(cx,cy)]==0x71: continue
        for r,ring in ((1,1),(2,1),(2,2),(3,2),(4,2),(5,3),(6,3)):
            dom={}
            for (x,y),v in ids.items():
                d=max(abs(x-cx),abs(y-cy))
                if d<=r and D[(x,y)]>S: dom[(x,y)]={0x71}
                elif d<=r+ring and D[(x,y)]>K: dom[(x,y)]=set(ROCK)
                elif d<=r+ring and D[(x,y)]>0 and actx.cls(v) in '#~' and v!=0x276: dom[(x,y)]=set(ROCK)|({v} if actx.cls(v)=='~' else set())
                else: dom[(x,y)]={v}
            try:
                new=T.solve(P,W,H,dom,border=(BORD,)*4,pref=lambda c,v: 10 if v==0x71 else 0,max_nodes=int(os.environ.get("LN","3000")),log=lambda *a:None)
            except T.Fail:
                continue
            if len(bad(new))<len(bad(ids)):
                ids=new; break
json.dump({f"{x},{y}":v for (x,y),v in ids.items()},open(sys.argv[2],'w'))
print('final stray',len(bad(ids)))
