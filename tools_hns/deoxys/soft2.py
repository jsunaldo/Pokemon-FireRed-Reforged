import sys
rows=open(sys.argv[1]).read().splitlines(); H=len(rows); W=len(rows[0]); g=[list(r) for r in rows]
for y in range(H):
    for x in range(W):
        c=rows[y][x]
        n=[rows[b][a] for a in range(x-1,x+2) for b in range(y-1,y+2) if 0<=a<W and 0<=b<H and (a,b)!=(x,y)]
        if c=='#' and (',' in n or '.' in n or '=' in n): g[y][x]=('&' if ',' in n else '%')
        elif c in ',.' and '#' in n: g[y][x]=('&' if c==',' else '%')
g=[[('#' if c=='F' else c) for c in r] for r in g]
open(sys.argv[2],'w').write('\n'.join(''.join(r) for r in g)+'\n')
