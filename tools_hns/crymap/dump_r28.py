import struct, sys
import crylib as C, validate_adjacency as V
ids=[v&0x3ff for (v,) in struct.iter_unpack('<H',open(C.FR/'data/layouts/Route28/map.bin','rb').read())]
W=40
fl=V.flags('LAYOUT_ROUTE28',ids); bad=set()
for x,y,d,a,b in fl: bad.add((x,y)); bad.add((x+1,y) if d=='R' else (x,y+1))
x0,x1,y0,y1=map(int,sys.argv[1:5])
print('     '+' '.join('%4d'%x for x in range(x0,x1)))
for y in range(y0,y1): print('%3d  '%y+' '.join(('%3d%s'%(ids[y*W+x],'!' if (x,y) in bad else ' ')) for x in range(x0,x1)))
