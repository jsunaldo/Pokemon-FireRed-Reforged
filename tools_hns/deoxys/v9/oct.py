"""oct.py OUT [params] : octagon rock massif with a sand ring. Corner cuts per corner: TL TR BL BR."""
import sys, os
E=lambda k,d:int(os.environ.get(k,d))
W=H=E('N',38)
X0,X1,Y0,Y1=E('X0',4),E('X1',33),E('Y0',4),E('Y1',33)
TL,TR,BL,BR=E('TL',5),E('TR',5),E('BL',4),E('BR',4)
SR=E('SR',1)
g=[[' ']*W for _ in range(H)]
GL,GR,GT,GB,GD=E('GL',1),E('GR',1),E('GT',1),E('GB',2),E('GD',1)
def inside(x,y,grow=0):
    gl,gr,gt,gb=(GL,GR,GT,GB) if grow else (0,0,0,0)
    gd=GD if grow else 0
    x0,x1,y0,y1=X0-gl,X1+gr,Y0-gt,Y1+gb
    if not(x0<=x<=x1 and y0<=y<=y1): return False
    if (x-X0)+(y-Y0)<TL-gd: return False
    if (X1-x)+(y-Y0)<TR-gd: return False
    if (x-X0)+(Y1-y)<BL-gd: return False
    if (X1-x)+(Y1-y)<BR-(E('GBR',gd) if grow else 0): return False
    return True
for y in range(H):
    for x in range(W):
        if inside(x,y): g[y][x]='#'
        elif inside(x,y,1): g[y][x]='s'
for y in range(H if E('MARK',0) else 0):
    for x in range(W):
        if g[y][x]=='s' and any(0<=x+a<W and 0<=y+b<H and g[y+b][x+a]==' ' for a in (-1,0,1) for b in (-1,0,1)): g[y][x]='S'
        elif g[y][x]==' ' and any(0<=x+a<W and 0<=y+b<H and g[y+b][x+a] in 'sS' for a in (-1,0,1) for b in (-1,0,1)) and 0<x<W-1 and 0<y<H-1: g[y][x]='z'
open(sys.argv[1],'w').write('\n'.join(''.join(r) for r in g)+'\n')
for y,r in enumerate(g): print('%2d|'%y+''.join(r)+'|')
