import sys; sys.path.insert(0,".")
import lib
T=lib.T
LID="LAYOUT_MT_SILVER_1F_WATERFALL_ROOM"
l,base=lib.baseline_blocks(LID)
W,H=l["width"],l["height"]
P=T.Pair((l["primary_tileset"],l["secondary_tileset"]))
bd=lib.read_layout_border if hasattr(lib,"read_layout_border") else None
import struct,json
bpath=lib.ROOT/ l["border_filepath"]; bb=struct.unpack("<4H",bpath.read_bytes()[:8]); bb=[b&0x3FF for b in bb]
def ids_of(blocks):
    return [b&0x3FF for b in blocks]
def at(ids,x,y):
    if 0<=x<W and 0<=y<H: return ids[y*W+x]
    return bb[(y%2)*2+(x%2)]
def badwins(ids,x0,y0,x1,y1):
    out=[]
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            w=(at(ids,x,y),at(ids,x+1,y),at(ids,x,y+1),at(ids,x+1,y+1))
            if w not in P.S: out.append((x,y,w))
    return out
if __name__=="__main__":
    print("baseline bad in region:",len(badwins(ids_of(base),0,0,W-2,H-2)))
    SX0,SX1,SY0,SY1=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
    res=[]
    for dx in range(-8,40):
        for dy in range(-0,1):
            nb=list(base)
            ok=True
            for y in range(SY0,SY1+1):
                for x in range(SX0,SX1+1):
                    tx,ty=x+dx,y+dy
                    if not(0<=tx<W and 0<=ty<H): ok=False;break
                    nb[ty*W+tx]=base[y*W+x]
                if not ok:break
            if not ok or dx==0: continue
            ids=ids_of(nb)
            bw=badwins(ids,SX0+dx-1,SY0+dy-1,SX1+dx,SY1+dy)
            res.append((len(bw),dx,dy))
    res.sort(); print(res[:12])
