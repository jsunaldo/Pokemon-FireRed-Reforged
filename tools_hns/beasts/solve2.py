import sys; sys.path.insert(0,".")
import build_suicune2 as B, lib
T=lib.T
def run(rows, fixed, hard, expand, rounds=200, radius=1, log=print, band=1):
    P=T.Pair(B.PAIR); H,W=len(rows),len(rows[0])
    own={(x,y):set(B.CLASSES[rows[y][x]]["domain"]) for y in range(H) for x in range(W)}
    extra={c:set() for c in own}
    cl={(x,y):rows[y][x] for y in range(H) for x in range(W)}
    for (x,y),c in cl.items():
        if (x,y) in hard: continue
        for dx in range(-band,band+1):
            for dy in range(-band,band+1):
                n=cl.get((x+dx,y+dy))
                if n is not None and n!=c: extra[(x,y)]|=expand
    for r in range(rounds):
        dom={c:sorted(own[c]|extra[c]) for c in own}
        for c,(m,_,_) in fixed.items(): dom[c]=[m]
        def pref(c,v): return 1 if v in own[c] else 0
        try:
            ids=T.solve(P,W,H,dom,border=(0x71,)*4,pref=pref,max_nodes=20000,log=lambda *a:None)
            log("solved after",r,"rounds; widened cells",sum(1 for c in extra if extra[c])); return ids,own,P
        except T.Fail as e:
            if not e.cells: raise
            grew=0
            for (cx,cy) in e.cells:
                for dx in range(-radius,radius+1):
                    for dy in range(-radius,radius+1):
                        c=(cx+dx,cy+dy)
                        if c in extra and c not in hard and not expand<=(own[c]|extra[c]):
                            extra[c]|=expand; grew+=1
            if not grew:
                radius+=1
                if radius>4: raise
            if r%10==0: log("round",r,"fail at",e.cells[0],"radius",radius)
    raise T.Fail("rounds")
if __name__=="__main__":
    rows=B.mask()
    expand=set(B.ROCKX)|set(B.TREE)|set(B.GRASS)|set(B.TALL)|set(B.WATER)|{0x004,0x071,0x22A,0x22B,0x005,0x069,0x0BA,0x0BB,0x072,0x070}
    ids,own,P=run(rows,{B.DOOR:(0x0A9,0,3)},{B.DOOR,B.SUICUNE},expand,band=int(sys.argv[1]) if len(sys.argv)>1 else 1)
    for y in range(len(rows)): print(" ".join(f"{ids[(x,y)]:03X}" for x in range(len(rows[0]))))
