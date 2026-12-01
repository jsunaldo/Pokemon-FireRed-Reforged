"""mksil2.py OUT : asteroid silhouette over the 34x34 interior. Params: TOP, L (left x), R (right x), BOT,
TRD (top-right diagonal length), BLD/BRD (bottom tapers), TLN (top-left notch size)."""
import sys, os
E=lambda k,d:int(os.environ.get(k,d))
W,H=E('W',34),E('H',34)
TOP,L,R,BOT=E('TOP',1),E('L',1),E('R',32),E('BOT',31)
TRD,BLD,BRD,TL0=E('TRD',8),E('BLD',2),E('BRD',3),E('TLX',8)
g=[['~']*W for _ in range(H)]
for y in range(TOP,BOT+1):
    l=L+max(0,y-(BOT-BLD)) 
    r=R-max(0,TRD-(y-TOP))-max(0,y-(BOT-BRD))
    if y<TOP+E('TLH',0): l=max(l,TL0)
    for x in range(l,r+1): g[y][x]='#'
open(sys.argv[1],'w').write('\n'.join(''.join(r) for r in g)+'\n')
