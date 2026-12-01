"""ssil.py IDS.json SIL.txt OUT.json : cut the rock-world interior solution to an asteroid silhouette.
SIL: '#' inside the rock, '~' space. Inside cells farther than B from space keep their interior id; inside cells
within B of space may be any rock id; space cells next to rock may be water or rock ('*'); other space strict water.
Padded vanilla windows (map_lint's rule)."""
import sys, json, os; sys.path.insert(0,'.')
import actx, csolve, lns_ast, tilesolve as T
ids={tuple(map(int,k.split(','))):v for k,v in json.load(open(sys.argv[1])).items()}
sil=[r.replace(' ','~') for r in open(sys.argv[2]).read().splitlines()]
W=max(len(r) for r in sil); sil=[r.ljust(W,'~') for r in sil]; H=len(sil)
P=T.Pair(actx.PAIR); known=set(P.idx[0].keys())|{0x276}
C={k:v&known for k,v in lns_ast.CLS.items()}
B=int(os.environ.get('B','2'))
SHORE=C['#']|{m for m in known if actx.cls(m)=='?' and m<0x280}|{m for m in known if actx.cls(m)=='?' and m>=0x280 and os.environ.get('SEC','0')=='1'}
def dist_out(x,y):
    best=99
    for b in range(max(0,y-4),min(H,y+5)):
        for a in range(max(0,x-4),min(W,x+5)):
            if sil[b][a]=='~': best=min(best,max(abs(a-x),abs(b-y)))
    return best
dom={}; FIX={}
for y in range(H):
    for x in range(W):
        if sil[y][x]=='~':
            near=any(0<=a<W and 0<=b<H and sil[b][a]!='~' for a in range(x-1,x+2) for b in range(y-1,y+2)) and 0<x<W-1 and 0<y<H-1
            dom[(x,y)]=(C['~']|(SHORE if os.environ.get('SOFTV','1')=='1' else set())) if near else C['~']
        else:
            d=dist_out(x,y); v=ids.get((x,y),0x71)
            if d<=B and actx.cls(v)=='#': dom[(x,y)]=set(C['#'])|(SHORE if d<=1 else set())
            else: dom[(x,y)]={v}; FIX[(x,y)]=v
def wt(x,y,v):
    if sil[y][x]=='~': return 50.0 if actx.cls(v)=='~' else 0.0
    return 30.0 if v==0x71 else 0.0
try:
    out=csolve.solve(P,W,H,dom,(0x276,)*4,max_nodes=int(os.environ.get('MAXN','300000')),log=lambda *a:None,weight=wt)
except csolve.Unsat as e:
    print('UNSAT',e); sys.exit(1)
json.dump({f"{x},{y}":v for (x,y),v in out.items()},open(sys.argv[3],'w'))
for y in range(H): print('%2d '%y+''.join(actx.cls(out[(x,y)]).replace('~',' ') for x in range(W))+'|')
