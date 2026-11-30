import struct, sys
import numpy as np
from PIL import Image
R='/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-ui/graphics/region_map/'
def jasc(f):
    L=open(f).read().split('\n'); n=int(L[2]); return [tuple(map(int,l.split())) for l in L[3:3+n]]
pal=jasc(R+'region_map.pal')   # banks 0..4
ext=jasc(R+'region_map_ext.pal') # banks 5..9
PAL=pal+[(0,0,0)]*(16*5-len(pal))+ext   # bank k -> 16k
base=Image.open(R+'region_map.png'); bpx=np.array(base)&15
extp=np.array(Image.open(R+'region_map_ext.png'))
def tile(t):
    if t<320: return bpx[(t//16)*8:(t//16)*8+8,(t%16)*8:(t%16)*8+8]
    e=t-320; return extp[(e//16)*8:(e//16)*8+8,(e%16)*8:(e%16)*8+8]
def render(binf,out):
    e=struct.unpack('<600H',open(binf,'rb').read())
    im=np.zeros((160,240,3),np.uint8)
    for i,v in enumerate(e):
        t=v&0x3ff; hf=v>>10&1; vf=v>>11&1; b=v>>12
        px=tile(t)
        if hf: px=px[:,::-1]
        if vf: px=px[::-1,:]
        for y in range(8):
            for x in range(8):
                c=PAL[b*16+px[y,x]]
                im[(i//30)*8+y,(i%30)*8+x]=c
    Image.fromarray(im).resize((720,480),Image.NEAREST).save(out)
for n in ('johto','hoenn'): render(R+n+'.bin','/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/ui/prev_%s.png'%n)
render(R+'sevii_123.bin','/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/ui/prev_sevii.png')
