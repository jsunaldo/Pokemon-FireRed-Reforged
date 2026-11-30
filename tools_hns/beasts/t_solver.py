import sys, time; sys.path.insert(0,".")
sys.setrecursionlimit(100000)
import tilesolve as T, kit
pair=("gTileset_HnsJohtoGeneral","gTileset_HnsCaveGray")
mj=kit.map_json("MtSilver_1F_ItemRoom"); lay=kit.current_layout(mj["layout"])
WALL=[0x2C4,0x2C6,0x2C7,0x299,0x29B,0x29C,0x290,0x292,0x298,0x29A,0x2C3,0x2C5,0x2A4,0x2A1,0x2A3,0x2A2,0x2A0,0x288,0x28A,0x289]
dom={}
for y in range(lay.H):
    for x in range(lay.W):
        m=lay.mid(x,y)
        dom[(x,y)]=WALL if m in WALL else [m]
t=time.time()
res=T.solve(pair,lay.W,lay.H,dom)
print(time.time()-t)
diff=sum(1 for c,v in res.items() if v!=lay.mid(*c))
print("cells differing from original:",diff)
