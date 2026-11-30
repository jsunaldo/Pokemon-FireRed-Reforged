import sys; sys.path.insert(0,".")
import build_suicune2 as B, lib, solve3 as S3
T=lib.T
P=T.Pair(B.PAIR)
NAT=sorted(set(B.TREE)|set(B.GRASS)|{0x00D,0x004,0x005,0x22A,0x22B,0x00E,0x00F,0x012,0x013})
def run(rows, free='.', label=""):
    H,W=len(rows),len(rows[0])
    d={}
    for y in range(H):
        for x in range(W):
            c=rows[y][x]
            d[(x,y)]=sorted(B.CLASSES[c]["domain"])
    r=T.solve(P,W,H,d,border=B.BORDER,max_nodes=3000,log=lambda *a:None,free_edges=sorted(set(NAT)|set(B.WATER)|{0x005}))
    for y in range(H): print(label," ".join(f"{r[(x,y)]:03X}" for x in range(W)))
if __name__=="__main__":
    # lake bottom-left corner: water block with bush strip below
    F="T"
    tests={
     "gW (grass west)":["TTTTTTTTTT","TTTTTTTTTT","TTG~~~~TTT","TTG~~~~TTT","TTG~~~~TTT","TTG~~~~TTT","TTTTTTTTTT","TTTTTTTTTT"],
     "gW odd":["TTTTTTTTTT","TTTTTTTTTT","TTTG~~~TTT","TTTG~~~TTT","TTTG~~~TTT","TTTG~~~TTT","TTTTTTTTTT","TTTTTTTTTT"],
     "gE":["TTTTTTTTTT","TTTTTTTTTT","TTT~~~~GTT","TTT~~~~GTT","TTT~~~~GTT","TTT~~~~GTT","TTTTTTTTTT","TTTTTTTTTT"],
     "gN":["TTTTTTTTTT","TTTTGGGGTT","TTT~~~~TTT","TTT~~~~TTT","TTT~~~~TTT","TTT~~~~TTT","TTTTTTTTTT","TTTTTTTTTT"],
     "gS bush":["TTTTTTTTTT","TTTTTTTTTT","TTT~~~~TTT","TTT~~~~TTT","TTT~~~~TTT","TTT~~~~TTT","TTTSSSSTTT","TTTTGGGGTT"],
     "gS nobush":["TTTTTTTTTT","TTTTTTTTTT","TTT~~~~TTT","TTT~~~~TTT","TTT~~~~TTT","TTT~~~~TTT","TTTGGGGTTT","TTTGGGGTTT"]}
    for k,v in tests.items():
        print("==",k)
        try: run(v,label=" ")
        except T.Fail as e: print("FAIL",str(e)[:200])
