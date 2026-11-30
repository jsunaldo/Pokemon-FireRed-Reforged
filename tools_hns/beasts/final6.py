"""final6: pyramid massif + vanilla ridge stamps (Mt Silver Outside terraces) set into the big rock masses."""
import sys, json, time; sys.path.insert(0,'.')
import assemble as A, design2 as D, final5 as F5
from prim import *
from lib import kit
vl=kit.vanilla_layouts()
SRC={"MSO":vl["v3:LAYOUT_MT_SILVER_OUTSIDE"]}
RIDGES={"A":("MSO",10,4,19,6),"B":("MSO",32,9,41,11),"C":("MSO",15,1,24,3),"D":("MSO",4,2,13,4)}
def stamp(name,sx,sy):
    src,x0,y0,x1,y1=RIDGES[name]; l=SRC[src]
    return {(sx+x-x0,sy+y-y0):(l.mid(x,y),1,0) for y in range(y0,y1+1) for x in range(x0,x1+1)}
EXTRA={(31,11):(0x0A7,1,0)}
PLACE=[("A",27,3),("B",28,8),("C",26,13)]
def build(place=PLACE,verbose=True):
    dx=F5.DOOR[0]
    fx={(dx-1,45):(0x79,1,0),(dx,45):(0xA9,0,3),(dx+1,45):(0x79,1,0)}
    rows=show(D.grid(F5.FEATS))
    full=set((x,y) for x in range(dx-4,dx+5) for y in range(43,51))
    wc=set(full)
    acc=[]
    for (n,sx,sy) in place:
        st=stamp(n,sx,sy)
        if any(rows[y][x]!="#" for (x,y) in st): print("skip overlap",n,sx,sy); continue
        f2=dict(fx); f2.update(st); f2.update(EXTRA)
        for (a,b) in acc: f2.update(stamp(a[0],a[1],a[2]))
        w=set(wc)
        for (x,y) in st:
            for ddx in range(-2,3):
                for ddy in range(-2,3):
                    if 0<=x+ddx<40 and 0<=y+ddy<56: w.add((x+ddx,y+ddy))
        for (a,b) in acc:
            pass
        try:
            A.solve_rows(rows,{**f2},[c for c in w if c not in f2],max_nodes=14000,full_cells=full); acc.append(((n,sx,sy),None)); wc=w
            if verbose: print("ok",n,sx,sy,flush=True)
        except Exception as e:
            if verbose: print("FAIL",n,sx,sy,str(e)[:40],flush=True)
    allf=dict(fx)
    for c in EXTRA: allf[c]=EXTRA[c]
    for (a,b) in acc: allf.update(stamp(*a))
    ids,cls=A.solve_rows(rows,allf,[c for c in wc if c not in allf],max_nodes=14000,full_cells=full)
    return rows,ids,cls,allf,[a for a,_ in acc]
if __name__=="__main__":
    rows,ids,cls,allf,acc=build()
    blocks=A.to_blocks(ids,cls,{c:(m,1 if m!=0xA9 else 0,0 if m!=0xA9 else 3) for c,(m,_,_) in allf.items()})
    A.write(blocks,F5.DOOR,F5.RAIKOU)
    print(A.render())
