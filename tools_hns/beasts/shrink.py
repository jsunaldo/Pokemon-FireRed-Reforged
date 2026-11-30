import sys; sys.path.insert(0,".")
src=open("solve8.py").read().split("t = time.time()")[0].replace('print("free cells"','(lambda *a, **k: None)("free cells"')
exec(src)
ALLF=sorted(set().union(*[set(v) for v in d.values()]))
def fails(x0,y0,x1,y1):
    w,h=x1-x0,y1-y0
    sub={(x,y):d[(x0+x,y0+y)] for y in range(h) for x in range(w)}
    try:
        T.solve(P,w,h,sub,border=B.BORDER,max_nodes=1,log=lambda *a:None,free_edges=ALLF,free_sides=dict(L=x0>0,R=x1<W,T=y0>0,B=y1<H)); return False
    except T.Fail as e: return "node limit" not in str(e)
if __name__=="__main__":
    box=[0,0,W,H]
    print("full fails:",fails(*box))
    changed=True
    while changed:
        changed=False
        for i,step in ((0,1),(1,1),(2,-1),(3,-1)):
            while True:
                nb=list(box); nb[i]+=step
                if nb[2]-nb[0]<2 or nb[3]-nb[1]<2: break
                if fails(*nb): box=nb; changed=True
                else: break
    print("minimal box",box)
    x0,y0,x1,y1=box
    for y in range(y0,y1): print("  ",rows[y][x0:x1])
    for y in range(y0,y1):
        print([ "".join(f"{v:03X}," for v in d[(x,y)][:6])+("+" if len(d[(x,y)])>6 else "") for x in range(x0,x1)])
