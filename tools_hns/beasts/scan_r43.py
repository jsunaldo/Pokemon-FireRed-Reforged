import sys, time; sys.path.insert(0,'.'); import lib, tilesolve as T
R=lib.raw
l,blocks=lib.baseline_blocks("LAYOUT_ROUTE43"); W,H=l["width"],l["height"]
P=T.Pair((l["primary_tileset"],l["secondary_tileset"]))
bord=lib.read_border(l)
cur={(x,y):blocks[y*W+x]&0x3ff for y in range(H) for x in range(W)}
def trial(dx0,dy0,pad=2):
    st={}
    for dx,mid in zip(range(-2,3),(0x068,0x069,0x069,0x069,0x06A)): st[(dx0+dx,dy0-1)]=mid
    for dx,mid in zip(range(-2,3),(0x078,0x079,0x0A9,0x079,0x07A)): st[(dx0+dx,dy0)]=mid
    x0,y0,x1,y1=dx0-2-pad,dy0-1-pad,dx0+2+pad,dy0+1+pad
    if x0<0 or y0<0 or x1>=W or y1>=H: return None
    ids={cur[(x,y)] for x in range(x0-2,x1+3) for y in range(y0-2,y1+3) if 0<=x<W and 0<=y<H}|{0,1,0x68,0x69,0x6a,0x78,0x79,0x7a,0xa9}
    dom={}
    for c,v in cur.items():
        dom[c]=sorted(ids) if (x0<=c[0]<=x1 and y0<=c[1]<=y1) else [v]
    for c,v in st.items(): dom[c]=[v]
    try:
        out=T.solve(P,W,H,dom,border=bord,pref=lambda c,v:1 if v==cur[c] else 0,log=lambda *a:None,max_nodes=3000)
    except Exception as e: return None
    ch=sum(1 for c in out if out[c]!=cur[c])
    return ch,out,st
if __name__=="__main__":
    res=[]
    t=time.time()
    for y in range(4,48):
        for x in range(3,31):
            r=trial(x,y,1)
            if r: res.append((r[0],x,y)); print(r[0],x,y,flush=True)
    print(time.time()-t)
