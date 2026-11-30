import sys; sys.path.insert(0,".")
import lib, wr
T=lib.T
W,H,P=wr.W,wr.H,wr.P
ids=wr.ids_of(wr.base)
# stamp from the item-room door: door at (31,31); rows 30..36? take x30..32
SX,SY=31,31
stamp_rel={}
for dy in range(-1,5):
    for dx in range(-1,2):
        stamp_rel[(dx,dy)]=ids[(SY+dy)*W+SX+dx]
def domset_near(cx,cy,r=8):
    return sorted({ids[y*W+x] for y in range(max(0,cy-r),min(H,cy+r)) for x in range(max(0,cx-r),min(W,cx+r))}|{0x2C4,0x2C6,0x291,0x290,0x299,0x29B,0x29C})
def attempt(px,py,margin=2,dyspan=4):
    stamp={(px+dx,py+dy):v for (dx,dy),v in stamp_rel.items() if dy<=dyspan}
    ds=domset_near(px,py)
    dom={}
    for y in range(H):
        for x in range(W):
            if (x,y) in stamp: dom[(x,y)]=[stamp[(x,y)]]
            elif any(abs(x-sx)<=margin and abs(y-sy)<=margin for (sx,sy) in stamp): dom[(x,y)]=ds
            else: dom[(x,y)]=[ids[y*W+x]]
    try:
        return T.solve(P,W,H,dom,border=tuple(wr.bb),max_nodes=5000,log=lambda *a:None),stamp
    except T.Fail: return None,stamp
if __name__=="__main__":
    ys=range(int(sys.argv[1]),int(sys.argv[2]))
    for py in ys:
        for px in range(4,57):
            r,st=attempt(px,py,margin=3,dyspan=2)
            if r: print("OK",px,py,flush=True)
