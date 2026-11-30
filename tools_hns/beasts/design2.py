"""design2: pyramid storm-plateau mask + automatic feature placement (each feature kept only if the exact-seam solver accepts it)."""
import sys, json; sys.path.insert(0,'.')
import bisect2 as b
from prim import *
W_,H_=40,56
BASE=[(6,3,22,12),(9,13,12,19),(6,20,27,26),(20,27,23,32),(6,33,31,40),(9,41,12,45),(6,46,35,53)]
def grid(feats):
    g=canvas(W_,H_)
    for r in BASE: rect(g,*r,".")
    for (x0,y0,x1,y1,ch) in feats: rect(g,x0,y0,x1,y1,ch)
    return g
def cands(w_list,h_list,xs,ys,ch):
    return [(x,y,x+w-1,y+h-1,ch) for (w,h) in zip(w_list,h_list) for y in ys for x in xs]
FAMILIES=[
 ("summit crag W",[(x,y,x+2,y+2,"#") for y in (5,6) for x in (9,10)]),
 ("summit crag E",[(x,y,x+2,y+2,"#") for y in (5,6) for x in (19,18,17)]),
 ("summit grass W",[(x,y,x+3,y+2,"g") for y in (8,9,4) for x in (8,9,10,7)]),
 ("summit grass E",[(x,y,x+3,y+2,"g") for y in (8,9,4) for x in (17,18,16,15)]),
 ("tier3 pillar",[(x,y,x+2,y+2,"#") for y in (21,22) for x in (12,13,14,10)]),
 ("tier3 patch",[(x,y,x+w-1,y+1,"g") for w in (6,7,5) for y in (21,22) for x in (18,19,20,21)]),
 ("tier3 ledge",[(x,24,x+w-1,24,"L") for w in (8,9,7) for x in (14,15,16,13)]+[(x,25,x+w-1,25,"L") for w in (8,9,7) for x in (14,15,16)]),
 ("tier3 pocket E",[(28,y,28+w-1,y+h-1,".") for w in (3,4,5) for h in (3,4) for y in (21,22)]),
 ("band2 alcove",[(x,27,x+w-1,31,".") for w in (4,5,6) for x in (10,11,12,13)]),
 ("tier2 patch",[(x,y,x+w-1,y+2,"g") for w in (8,7,6) for y in (35,36) for x in (10,11,12,14)]),
 ("tier2 pillar",[(x,y,x+2,y+2,"#") for y in (35,36) for x in (22,23,24,25)]),
 ("tier2 pocket E",[(32,y,32+w-1,y+h-1,".") for w in (3,4,5) for h in (3,4) for y in (34,35,36)]),
 ("tier2 ledge",[(x,38,x+w-1,38,"L") for w in (6,7,8) for x in (14,15,16,17)]),
 ("band3 alcove",[(x,41,x+w-1,45,".") for w in (4,5,6) for x in (20,21,22,24)]),
 ("lawn patch W",[(x,y,x+w-1,y+2,"g") for w in (5,4) for y in (48,49) for x in (9,10,11,12)]),
 ("lawn patch E",[(x,y,x+w-1,y+2,"g") for w in (5,4,6) for y in (48,49,50) for x in (26,27,28,29)]),
]
if __name__=="__main__":
    acc=[]
    for name,cl in FAMILIES:
        got=None
        for c in cl:
            if b.strict(grid(acc+[c]))=="OK": got=c; break
        print(name,got,flush=True)
        if got: acc.append(got)
    print("ACC=",acc)
