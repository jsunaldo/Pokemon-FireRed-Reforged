import sys; sys.path.insert(0,".")
import build_suicune2 as B, lib
T=lib.T
rows=B.mask(); print("\n".join(f"{i:2d} {r}" for i,r in enumerate(rows)))
P=T.Pair(B.PAIR)
H,W=len(rows),len(rows[0])
dom={(x,y):list(B.CLASSES[rows[y][x]]["domain"]) for y in range(H) for x in range(W)}
dom[B.DOOR]=[0x0A9]
try:
    ids=T.solve(P,W,H,dom,border=(0x71,)*4,max_nodes=3000,log=print)
    print("SOLVED")
except T.Fail as e:
    print("FAIL",str(e)[:400]); print(e.cells)
