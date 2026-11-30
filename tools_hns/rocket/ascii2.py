"""ASCII map with water (~) and impassable (#), objects letters, warps W, coord T. Usage: ascii2.py MapName [x0 y0 x1 y1]"""
import json,struct,sys,os
WT='/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-rocket'
L=json.load(open(WT+'/data/layouts/layouts.json'))['layouts']
def snake(n):
    import re
    s=re.sub(r'([A-Z]+)([A-Z][a-z])',r'\1_\2',n); s=re.sub(r'([a-z0-9])([A-Z])',r'\1_\2',s); s=re.sub(r'([a-zA-Z])(\d)',r'\1_\2',s); return s.lower()
def attrs(ts, primary):
    name=ts.replace('gTileset_','')
    d=WT+'/data/tilesets/%s/%s/metatile_attributes.bin'%('primary' if primary else 'secondary',snake(name))
    if not os.path.exists(d): return None
    b=open(d,'rb').read(); return [struct.unpack_from('<I',b,i*4)[0]&0x1ff for i in range(len(b)//4)]
def dump(name,x0=0,y0=0,x1=999,y1=999):
    d=json.load(open(WT+'/data/maps/%s/map.json'%name)); lay=[l for l in L if l.get('id')==d['layout']][0]
    w,h=lay['width'],lay['height']; b=open(WT+'/'+lay['blockdata_filepath'],'rb').read()
    pa=attrs(lay['primary_tileset'],True) or []; sa=attrs(lay['secondary_tileset'],False) or []
    ev={}
    for i,o in enumerate(d['object_events']): ev[(o['x'],o['y'])]=chr(ord('a')+i%26)
    for o in d['warp_events']: ev[(o['x'],o['y'])]='W'
    for o in d['coord_events']: ev[(o['x'],o['y'])]='T'
    for o in d['bg_events']: ev[(o['x'],o['y'])]='S'
    print(name,w,h,'primary',len(pa),'secondary',len(sa))
    print('    '+''.join(str(x%10) for x in range(max(0,x0),min(w,x1+1))))
    for y in range(max(0,y0),min(h,y1+1)):
        row=''
        for x in range(max(0,x0),min(w,x1+1)):
            v=struct.unpack_from('<H',b,(y*w+x)*2)[0]; c=(v>>10)&3; mt=v&0x3ff
            beh=(pa[mt] if mt<640 and mt<len(pa) else (sa[mt-640] if mt>=640 and mt-640<len(sa) else 0))
            ch='#' if c else '.'
            if beh in (0x10,0x11,0x12,0x15,0x17): ch='~'
            if beh==0x13: ch='='
            row+=ev.get((x,y)) or ch
        print('%3d '%y+row)
if __name__=='__main__': a=sys.argv[1:]; dump(a[0],*[int(x) for x in a[1:]])
