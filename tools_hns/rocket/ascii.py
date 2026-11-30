import json,struct,sys
WT='/Users/jsun/Library/CloudStorage/Dropbox/Claude/FireRed Legacy/wt-rocket'
L=json.load(open(WT+'/data/layouts/layouts.json'))['layouts']
def dump(name, x0=0,y0=0,x1=999,y1=999):
    d=json.load(open(WT+'/data/maps/%s/map.json'%name)); lay=[l for l in L if l.get('id')==d['layout']][0]
    w,h=lay['width'],lay['height']; b=open(WT+'/'+lay['blockdata_filepath'],'rb').read()
    ev={}
    for i,o in enumerate(d['object_events']): ev[(o['x'],o['y'])]=chr(ord('A')+i%26)
    for o in d['warp_events']: ev[(o['x'],o['y'])]='W'
    for o in d['coord_events']: ev[(o['x'],o['y'])]='T'
    for o in d['bg_events']: ev[(o['x'],o['y'])]='S'
    print(name,w,h)
    print('    '+''.join(str(x%10) for x in range(max(0,x0),min(w,x1+1))))
    for y in range(max(0,y0),min(h,y1+1)):
        row=''
        for x in range(max(0,x0),min(w,x1+1)):
            v=struct.unpack_from('<H',b,(y*w+x)*2)[0]
            c=(v>>10)&3; mt=v&0x3ff
            row+= ev.get((x,y)) or ('#' if c else '.')
        print('%3d '%y+row)
if __name__=='__main__':
    a=sys.argv[1:]; dump(a[0],*[int(x) for x in a[1:]])
