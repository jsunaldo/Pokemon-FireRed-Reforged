import sys; sys.path.insert(0,'.')
import numpy as np
from lib import kit
def hits(name="Route43_StormPlateau"):
    mj=kit.map_json(name); lay=kit.current_layout(mj["layout"])
    a=np.array(lay.blocks,dtype=np.uint16).reshape(lay.H,lay.W)&0x3FF
    idx=kit.originality_index()
    out=[]
    for x,y,key in kit._windows6(a):
        if key in idx: out.append((x,y,idx[key]))
    return lay,out
if __name__=="__main__":
    lay,out=hits()
    for x,y,src in out:
        print((x,src and src),"TL",x,y)
        for yy in range(y,y+6): print("    "," ".join(f"{lay.mid(xx,yy):03X}" for xx in range(x,x+6)))
