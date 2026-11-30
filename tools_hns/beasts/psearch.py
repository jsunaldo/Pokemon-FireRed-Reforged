import sys, json; sys.path.insert(0,'.')
import numpy as np
import assemble as A, design2 as D, final5 as F5
from lib import kit
from prim import *
IDX=kit.originality_index()
def copyhits(ids,W,H):
    a=np.zeros((H,W),dtype=np.uint16)
    for (x,y),m in ids.items(): a[y,x]=m
    return [(x,y) for x,y,key in kit._windows6(a) if key in IDX]
def evaluate(feats):
    dx=F5.DOOR[0]
    fx={(dx-1,45):(0x79,1,0),(dx,45):(0xA9,0,3),(dx+1,45):(0x79,1,0)}
    rows=show(D.grid(feats))
    wc=[(x,y) for x in range(dx-4,dx+5) for y in range(43,51) if (x,y) not in fx]
    try:
        ids,cls=A.solve_rows(rows,fx,wc,max_nodes=14000)
    except Exception as e: return None
    return copyhits(ids,40,56)
if __name__=="__main__":
    base=[f for f in F5.FEATS if f[:4] not in ((18,22,24,23),(10,35,17,38))]
    which=sys.argv[1]
    if which=="base":
        print("base hits",evaluate(base),flush=True)
    if which=="t3":
        for w in (4,5,6):
            for h in (2,3):
                for y in (21,22,20):
                    for x in (17,18,19,20,22):
                        r=evaluate(base+[(x,y,x+w-1,y+h-1,"g")])
                        print((x,y,w,h),None if r is None else len(r),flush=True)
                        if r==[]: print("FOUND t3",(x,y,x+w-1,y+h-1,"g")); sys.exit()
    if which=="t2":
        for w in (4,5,6,7):
            for h in (2,3):
                for y in (35,36,34):
                    for x in (9,10,11,13,15):
                        r=evaluate(base+[(x,y,x+w-1,y+h-1,"g")])
                        print((x,y,w,h),None if r is None else len(r),flush=True)
                        if r==[]: print("FOUND t2",(x,y,x+w-1,y+h-1,"g")); sys.exit()
