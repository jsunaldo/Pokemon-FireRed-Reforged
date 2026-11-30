"""final5: assemble the Raikou storm plateau (pyramid massif): solve, write, render."""
import sys, json, time; sys.path.insert(0,'.')
import assemble as A, design2 as D
from prim import *
FEATS=[(8,6,10,8,'#'),(19,6,21,8,'#'),(13,3,15,4,'#'),
       (12,21,14,23,'#'),(17,22,20,24,'g'),(28,21,30,23,'.'),(7,25,14,25,'L'),
       (9,35,12,37,'g'),(22,35,24,37,'#'),(32,34,34,36,'.'),(24,39,31,39,'L'),
       (9,49,13,51,'g'),(26,48,30,50,'g'),(27,52,34,52,'L'),
       (12,8,15,10,'g'),(23,21,25,23,'#'),(9,22,10,23,'#'),(15,35,17,37,'#'),(28,36,29,37,'#'),(16,47,18,49,'#'),(22,49,23,50,'#')]
DOOR=(20,45); RAIKOU=(14,5)
def build():
    dx=DOOR[0]
    fx={(dx-1,45):(0x79,1,0),(dx,45):(0xA9,0,3),(dx+1,45):(0x79,1,0)}
    rows=show(D.grid(FEATS))
    wc=[(x,y) for x in range(dx-4,dx+5) for y in range(43,51) if (x,y) not in fx]
    ids,cls=A.solve_rows(rows,fx,wc,max_nodes=12000)
    blocks=A.to_blocks(ids,cls,fx)
    return rows,ids,blocks,fx
if __name__=="__main__":
    rows,ids,blocks,fx=build()
    A.write(blocks,DOOR,RAIKOU)
    print(A.render())
