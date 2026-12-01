"""patch.py IN.json OUT.json x0 y0 x1 y1 [ring] : inside the rect, rock farther than 1 from walkable ground must be 071,
rock next to ground is free; a free ring of `ring` cells around the rect (rock only); everything else fixed."""
import sys, json, os; sys.path.insert(0,'.')
import actx, tilesolve as T, lns_ast
ids={tuple(map(int,k.split(','))):v for k,v in json.load(open(sys.argv[1])).items()}
W=max(x for x,_ in ids)+1; H=max(y for _,y in ids)+1
x0,y0,x1,y1=map(int,sys.argv[3:7]); ring=int(sys.argv[7]) if len(sys.argv)>7 else 1
P=T.Pair(actx.PAIR); known=set(P.idx[0].keys()); ROCK=lns_ast.CLS['#']&known
walk={c for c,v in ids.items() if actx.cls(v) in '.=,'}
def d(x,y): return min([max(abs(a-x),abs(b-y)) for (a,b) in walk if abs(a-x)<=2 and abs(b-y)<=2]+[9])
dom={}
for (x,y),v in ids.items():
    inr = x0<=x<=x1 and y0<=y<=y1
    nr = x0-ring<=x<=x1+ring and y0-ring<=y<=y1+ring
    if inr and actx.cls(v)=='#': dom[(x,y)]= set(ROCK) if d(x,y)<=int(os.environ.get('FD','1')) else {0x71}
    elif nr and actx.cls(v)=='#': dom[(x,y)]=set(ROCK)
    else: dom[(x,y)]={v}
try:
    new=T.solve(P,W,H,dom,border=(0x276,)*4,pref=lambda c,v: 10 if v==0x71 else 0,max_nodes=int(os.environ.get('LN','20000')),log=lambda *a:None)
except T.Fail as e:
    print('FAIL',e); sys.exit(1)
json.dump({f"{x},{y}":v for (x,y),v in new.items()},open(sys.argv[2],'w')); print('ok changed',sum(1 for c in ids if ids[c]!=new[c]))
