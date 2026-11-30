import sys; sys.path.insert(0,".")
import build_suicune2 as B, lib
T=lib.T
rows=B.mask(); H,W=len(rows),len(rows[0])
P=T.Pair(B.PAIR)
def cls(x,y):
    if 0<=x<W and 0<=y<H: return rows[y][x]
    return "#"
bad={}; okc={}
for y in range(-1,H):
    for x in range(-1,W):
        cs=tuple(cls(x+dx,y+dy) for dy in (0,1) for dx in (0,1))
        if cs in okc:
            if not okc[cs]: bad[cs].append((x,y))
            continue
        doms=[set(B.CLASSES[c]["domain"]) if c!="#" else {0x71} for c in cs]
        ok=any(t[0] in doms[0] and t[1] in doms[1] and t[2] in doms[2] and t[3] in doms[3] for t in P.S)
        okc[cs]=ok; bad[cs]=[] if ok else [(x,y)]
for cs,l in bad.items():
    if l: print("".join(cs[:2])+"/"+"".join(cs[2:]),len(l),l[:6])
