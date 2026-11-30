import sys,io,contextlib,time; sys.path.insert(0,".")
import design, tilesolve as T, kit
EXC={0x282,0x283,0x2AA,0x2AB,0x2B2,0x2B3,0x2B5,0x28E,0x2C8,0x2C9,0x2CA,0x287,0x296,0x297,0x285,0x2AF,0x2BC,0x2BD,0x2C1,0x2B0,0x2B1}
pair=("gTileset_HnsJohtoNorthEast","gTileset_HnsCaveGray")
P=T.Pair(pair)
W=[m for m,c in P.attr.items() if m>=0x280 and m not in EXC and sum(n for k,n in c.items() if k[0]==1)>=0.6*sum(c.values())]
WATER=[0x12B,0x12A,0x12C,0x123,0x120,0x121,0x1AE,0x329,0x32A,0x130,0x131]
CL={"W":dict(domain=W,elev=0,col=1),"F":dict(domain=[0x281,0x282,0x283],elev=3,col=0),"~":dict(domain=WATER,elev=1,col=0)}
LEG={"#":"W",".":"F","~":"~"}
def run(rows,hard=(),show=True,soft=True):
    t=time.time()
    try:
        blocks,ids=design.build(pair,rows,LEG,CL,soft=soft,hard=hard)
    except Exception as e:
        print("FAIL",str(e)[:500]); return None
    if show:
        for y in range(len(rows)): print(" ".join(f"{ids[(x,y)]:03X}" for x in range(len(rows[0]))))
    print("t",round(time.time()-t,1)); return ids
if __name__=="__main__":
    rows=["#"*20]*3+["###"+"."*14+"###"]*5+["###"+"."*4+"~"*10+"###"]*3+["###"+"."*14+"###"]*0+["#"*20]*3
    run(rows)
