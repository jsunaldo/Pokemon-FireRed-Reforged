import json,struct,re,sys,os
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
hdr=open(ROOT+'/src/data/tilesets/hns_headers.h').read()+open(ROOT+'/src/data/tilesets/headers.h').read()
mt=open(ROOT+'/src/data/tilesets/hns_metatiles.h').read()+open(ROOT+'/src/data/tilesets/metatiles.h').read()
def attrs(ts):
    m=re.search(r'gTileset_%s\s*=\s*\{.*?\.metatileAttributes\s*=\s*(\w+)'%ts,hdr,re.S)
    n=m.group(1)
    p=re.search(r'%s\[\]\s*=\s*INCBIN_U(\d+)\("([^"]+)"'%n,mt)
    bits=int(p.group(1)); b=open(ROOT+'/'+p.group(2),'rb').read()
    sz=bits//8
    return [int.from_bytes(b[i:i+sz],'little') for i in range(0,len(b),sz)], bits
LAY={l['id']:l for l in json.load(open(ROOT+'/data/layouts/layouts.json'))['layouts'] if 'id' in l}
def behaviors(layout_id):
    l=LAY[layout_id]
    pa,pb=attrs(l['primary_tileset'][9:]); sa,sb=attrs(l['secondary_tileset'][9:])
    b=open(ROOT+'/'+l['blockdata_filepath'],'rb').read(); w,h=l['width'],l['height']
    out={}
    for y in range(h):
        for x in range(w):
            v=struct.unpack_from('<H',b,(y*w+x)*2)[0]&0x3ff
            if v<640: a=pa[v] if v<len(pa) else 0
            else:
                i=v-640; a=sa[i] if i<len(sa) else 0
            beh=a&0xff
            out[(x,y)]=beh
    return out
if __name__=='__main__':
    for lid in sys.argv[1:]:
        bh=behaviors(lid)
        print(lid,{hex(k):sum(1 for v in bh.values() if v==k) for k in (0x83,0x80)}, [p for p,v in bh.items() if v==0x83][:3], [p for p,v in bh.items() if v==0x80][:6])
