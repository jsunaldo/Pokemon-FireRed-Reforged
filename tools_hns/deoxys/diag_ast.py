"""diag_ast.py - find the first mask cell (raster order) whose class constraint makes propagation fail."""
import sys; sys.path.insert(0,'.')
import build_asteroid as B, tilesolve as T
P=T.Pair(B.PAIR)
W,Hh=len(B.MASK[0]),len(B.MASK)
full=B.domains(B.MASK)
ANY=sorted(set(B.WATER+B.SHORE+B.ROCK+B.FLOOR+B.GRASS+B.GRAVEL+B.TREE+B.STAIR))
def ok(n):
    keys=sorted(full,key=lambda c:(c[1],c[0]))
    d={c:(full[c] if i<n else ANY) for i,c in enumerate(keys)}
    try:
        T.solve(P,W,Hh,d,border=B.BORDER,max_nodes=0,log=lambda *a:None)
        return True
    except T.Fail as e:
        return 'node limit' in str(e)
keys=sorted(full,key=lambda c:(c[1],c[0]))
lo,hi=0,len(keys)
if ok(hi): print('feasible (propagation)'); sys.exit()
while lo<hi-1:
    m=(lo+hi)//2
    if ok(m): lo=m
    else: hi=m
c=keys[hi-1]; print('first failing cell',c,'class',repr(B.MASK[c[1]][c[0]]))
for y in range(max(0,c[1]-3),min(Hh,c[1]+4)):
    print('%2d %s' % (y, ''.join(('@' if (x,y)==c else B.MASK[y][x]) for x in range(max(0,c[0]-8),min(W,c[0]+9))).replace(' ','·')))
