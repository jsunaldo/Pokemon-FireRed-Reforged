import sys; sys.path.insert(0,".")
import lib, wr
T=lib.T
l,base=wr.l,wr.base
W,H=wr.W,wr.H
P=wr.P
ids=wr.ids_of(base)
domset=sorted({ids[y*W+x] for y in range(0,16) for x in range(0,34)})
def attempt(dx,sx0,sx1,sy0,sy1,margin=2,x0=0,x1=W-1,y0=0,y1=H-1):
    # sub-map region x0..x1,y0..y1; cells in stamp fixed to stamp ids; cells within margin of stamp free; others fixed baseline
    w,h=x1-x0+1,y1-y0+1
    dom={}
    stamp={}
    for y in range(sy0,sy1+1):
        for x in range(sx0,sx1+1): stamp[(x+dx,y)]=ids[y*W+x]
    for y in range(h):
        for x in range(w):
            X,Y=x+x0,y+y0
            if (X,Y) in stamp: dom[(x,y)]=[stamp[(X,Y)]]
            elif any(abs(X-sx)<=margin and abs(Y-sy)<=margin for (sx,sy) in stamp): dom[(x,y)]=domset
            else: dom[(x,y)]=[ids[Y*W+X]]
    # border of submap: use real surrounding by padding: treat out-of-submap as border=2C4 pad (matches wall fill)
    try:
        r=T.solve(P,w,h,dom,border=tuple(wr.bb),max_nodes=20000,log=lambda *a:None)
        return r
    except T.Fail as e:
        return None
if __name__=="__main__":
    for dx in range(2,40):
        r=attempt(dx,11,15,3,8,margin=int(sys.argv[1]))
        print(dx,"OK" if r else "no")
        if r: break
