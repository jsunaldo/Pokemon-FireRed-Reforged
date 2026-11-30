import sys; sys.argv=['x','General','SeviiIslands67']
src=open('sheet.py').read().replace('main()\n','')
exec(src)
from collections import defaultdict
pairs=defaultdict(list)
for l in kit.vanilla_layouts().values():
    if l.W and l.H: pairs[l.pair].append(l)
dcache={}
def dark(pair,m):
    k=(pair[0] if m<640 else pair[1], m)
    if k not in dcache:
        try:
            im=metatile_img(pair,m); px=list(im.getdata())
            dcache[k]=sum(1 for p in px if sum(p)<70)/256
        except Exception: dcache[k]=0
    return dcache[k]
out=[]
for pair,ls in pairs.items():
    nd=0; nmix=0; tot=0
    for l in ls:
        for r in l.blocks:
            m=r&0x3FF; tot+=1
            if dark(pair,m)>0.95: nd+=1
    if nd>40: out.append((nd,tot,pair,[l.name for l in ls][:6]))
for o in sorted(out,key=lambda o:-o[0]): print(o)
