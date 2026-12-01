"""ssolve.py MASK OUT.json : strict class domains (each cell only its own class's ids), interior-window pair, csolve.
On UNSAT, relaxes the cells around the wiped window to (own class + neighbouring classes) and retries (AUTO=1)."""
import sys, json, os, time; sys.path.insert(0,'.')
import actx, csolve, ipair, lns_ast
rows=[r.replace(' ','~') for r in open(sys.argv[1]).read().splitlines()]
W=max(len(r) for r in rows); rows=[r.ljust(W,'~') for r in rows]; H=len(rows)
import tilesolve as T
P=ipair.interior_pair(actx.PAIR,(0x276,)) if os.environ.get('PAD','0')=='0' else T.Pair(actx.PAIR)
CLS=dict(lns_ast.CLS); CLS['+']=CLS[',']|CLS['#']; CLS['%']=CLS['.']|CLS['#']; CLS['*']=CLS[',']|CLS['#']|CLS['~']
fixed={}
if os.path.exists(sys.argv[1]+'.fixed.json'):
    fixed={tuple(map(int,k.split(','))):int(v,16) for k,v in json.load(open(sys.argv[1]+'.fixed.json')).items()}
known=set(P.idx[0].keys())|{0x276}
NONVOID={m for m in known if actx.cls(m)!='~' and m<0x280 or (m>=0x280 and actx.cls(m)!='~')}
CLS['+']=NONVOID-CLS['r']-CLS['T']-CLS['G']-CLS['=']
CLS['*']=set(known)
CLS['&']=(CLS[',']|CLS['#'])&known
CLS['%']=(CLS['.']|CLS['#'])&known
def base(x,y):
    return {fixed[(x,y)]} if (x,y) in fixed else set(CLS[rows[y][x]])&known
dom={(x,y):base(x,y) for y in range(H) for x in range(W)}
relaxed=set()
R=int(os.environ.get('R','1'))
for it in range(int(os.environ.get('AUTO','0'))+1):
    try:
        ids=csolve.solve(P,W,H,{k:set(v) for k,v in dom.items()},(int(os.environ.get('BORD','276'),16),)*4,max_nodes=int(os.environ.get('MAXN','200000')),log=lambda *a:None,seed=int(os.environ.get('SEED','0')))
        break
    except csolve.Unsat as e:
        xy=list(e.cells) if e.cells else None
        print('UNSAT',e.args[0])
        if not xy or not isinstance(xy,(list,tuple)) or not isinstance(xy[0],(list,tuple)): print(type(xy),xy); sys.exit(1)
        for (cx,cy) in xy:
            for x in range(cx-R,cx+R+1):
                for y in range(cy-R,cy+R+1):
                    if 0<=x<W and 0<=y<H and (x,y) not in fixed:
                        nb={rows[b][a] for a in range(x-1,x+2) for b in range(y-1,y+2) if 0<=a<W and 0<=b<H}
                        for k in nb: dom[(x,y)]|=CLS[k]&known
                        relaxed.add((x,y))
else:
    sys.exit(1)
print('relaxed',sorted(relaxed))
off=[(x,y,rows[y][x],actx.cls(ids[(x,y)])) for (x,y) in ids if actx.cls(ids[(x,y)])!=rows[y][x] and rows[y][x] not in '+%*']
print('off-class',off)
json.dump({f"{x},{y}":v for (x,y),v in ids.items()},open(sys.argv[2],'w'))
for y in range(H): print('%2d '%y+''.join(actx.cls(ids[(x,y)]).replace('~',' ') for x in range(W))+'|')
