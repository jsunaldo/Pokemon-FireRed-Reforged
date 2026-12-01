"""band.py IN OUT : mark the outline band: rock cells touching void -> '+', void cells touching rock -> '-'
(only where no floor is within 2)."""
import sys
rows=[list(r) for r in open(sys.argv[1]).read().rstrip('\n').split('\n')]
H=len(rows); W=max(len(r) for r in rows); rows=[r+[' ']*(W-len(r)) for r in rows]
def at(a,b): return rows[b][a] if 0<=a<W and 0<=b<H else ' '
out=[r[:] for r in rows]
for y in range(H):
    for x in range(W):
        c=rows[y][x]
        nb=[at(a,b) for a in range(x-1,x+2) for b in range(y-1,y+2)]
        nf=any(at(a,b) in '.=' for a in range(x-2,x+3) for b in range(y-2,y+3))
        if nf: continue
        if c=='#' and ' ' in nb: out[y][x]='+'
        elif c==' ' and '#' in nb and 0<x<W-1 and 0<y<H-1: out[y][x]='-'
open(sys.argv[2],'w').write('\n'.join(''.join(r) for r in out)+'\n')
