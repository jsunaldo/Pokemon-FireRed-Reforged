"""sheet.py PRIMARY SECONDARY [ids hex list|range] -> metatile contact sheet with ids, usage count and col"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, str(Path(__file__).parent / "lint" / "crown_v2"))
import kit, render_maps as R
SCR = "/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/suicune/"
def metatile_img(pair, mid):
    ptiles,pmeta,ppals,_=R.load_tileset(pair[0],True); stiles,smeta,spals,_=R.load_tileset(pair[1],False)
    import struct
    if mid<640: meta,idx=pmeta,mid
    else: meta,idx=smeta,mid-640
    im=Image.new("RGB",(16,16),(30,30,40)); out=im.load()
    base=idx*16
    if base+16>len(meta): return im
    ent=struct.unpack("<8H",meta[base:base+16])
    for layer in range(2):
        for sub in range(4):
            e=ent[layer*4+sub]; tid,hf,vf,pal=e&0x3FF,(e>>10)&1,(e>>11)&1,(e>>12)&0xF
            tiles=ptiles if tid<640 else stiles; ti=tid if tid<640 else tid-640
            if ti>=len(tiles): continue
            palette=(ppals if pal<7 else spals).get(pal)
            if palette is None: continue
            t=tiles[ti]; ox,oy=(sub%2)*8,(sub//2)*8
            for y in range(8):
                sy=7-y if vf else y
                for x in range(8):
                    v=t[sy][7-x if hf else x]
                    if layer==1 and v==0: continue
                    out[ox+x,oy+y]=palette[v]
    return im
def main():
    pair=("gTileset_"+sys.argv[1],"gTileset_"+sys.argv[2])
    C=kit.corpus(*pair)
    ids=sorted(set(C.colls)|set(C.id_count))
    if len(sys.argv)>3:
        a,b=sys.argv[3].split("-"); ids=[i for i in ids if int(a,16)<=i<=int(b,16)]
    cols=16; sc=3; cell=16*sc+14
    rows=(len(ids)+cols-1)//cols
    sh=Image.new("RGB",(cols*(16*sc+4),rows*cell),(60,60,70)); d=ImageDraw.Draw(sh)
    for n,m in enumerate(ids):
        x,y=(n%cols)*(16*sc+4),(n//cols)*cell
        sh.paste(metatile_img(pair,m).resize((16*sc,16*sc),Image.NEAREST),(x,y+12))
        d.text((x,y),f"{m:03X}",fill=(255,255,0)); d.text((x+26,y),f"c{''.join(map(str,sorted(C.colls[m])))}",fill=(255,120,120))
        d.text((x+40,y),f"b{kit.behavior(pair,m):X}",fill=(120,255,120))
    out=SCR+f"sheet_{sys.argv[1]}_{sys.argv[2]}.png"; sh.save(out); print(out,len(ids))
main()
