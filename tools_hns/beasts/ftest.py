import sys; sys.path.insert(0,'.')
import assemble as A, design2 as D, final5 as F5
from prim import *
def test(feats):
    dx=F5.DOOR[0]
    fx={(dx-1,45):(0x79,1,0),(dx,45):(0xA9,0,3),(dx+1,45):(0x79,1,0)}
    rows=show(D.grid(feats))
    wc=[(x,y) for x in range(dx-4,dx+5) for y in range(43,51) if (x,y) not in fx]
    try:
        A.solve_rows(rows,fx,wc,max_nodes=14000); return True
    except Exception as e: return False
if __name__=="__main__":
    base=[f for f in F5.FEATS if f[:4]!=(9,48,14,50)]
    for c in [(9,48,13,50,'g'),(8,48,13,50,'g'),(9,47,13,50,'g'),(9,48,13,51,'g'),(8,48,12,50,'g'),(9,48,12,50,'g'),(10,48,14,50,'g'),(9,48,14,51,'g'),(8,47,13,50,'g')]:
        print(c,test(base+[c]),flush=True)
