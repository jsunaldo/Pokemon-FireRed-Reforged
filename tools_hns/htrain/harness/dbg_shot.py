import sys, os, time, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ht import *
import jt
jt.start(2348); boot(); command(1); time.sleep(1)
try:
    M='DewfordTown_Gym'; w = objs_of(M)['warp_events'][0]; goto(M, w['x'], w['y'] - 1, 'UP'); time.sleep(2)
    g=jt.g; g.halt()
    io=g.read(0x04000000,0x60); print('dispcnt',hex(struct.unpack_from('<H',io,0)[0]),'win0h',hex(struct.unpack_from('<H',io,0x40)[0]),'win0v',hex(struct.unpack_from('<H',io,0x44)[0]),'winin',hex(struct.unpack_from('<H',io,0x48)[0]),'winout',hex(struct.unpack_from('<H',io,0x4a)[0]))
    se=sym('gScanlineEffect'); print(g.read(se,24).hex()); sb=sym('gScanlineEffectRegBuffers')
    for b in (0,1):
        v=struct.unpack('<160H',g.read(sb+b*0x780,320)); print(b,[hex(x) for x in v[60:100:4]])
    g.go()
finally:
    jt.stop()
