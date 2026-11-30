"""lay.py LAYOUTID [x0 y0 x1 y1] [scale] -> render a corpus (vanilla/v3) layout with ids overlay if scale>=3"""
import sys, importlib.util
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, str(Path(__file__).parent / "lint" / "crown_v2"))
import kit, render_maps as R
spec=importlib.util.spec_from_file_location("sheetmod", str(Path(__file__).parent/"sheet.py"))
src=open(Path(__file__).parent/"sheet.py").read().replace("\nmain()\n","\n")
ns={"__file__":str(Path(__file__).parent/"sheet.py")}; exec(compile(src,"sheet","exec"),ns)
metatile_img=ns["metatile_img"]
SCR = "/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/"
def render_blocks(pair, W, H, get, x0,y0,x1,y1, sc=2, ids=False):
    cache={}
    im=Image.new("RGB",((x1-x0)*16*sc,(y1-y0)*16*sc),(0,0,0)); d=ImageDraw.Draw(im)
    for y in range(y0,y1):
        for x in range(x0,x1):
            raw=get(x,y); m=raw&0x3FF
            if m not in cache: cache[m]=metatile_img(pair,m).resize((16*sc,16*sc),Image.NEAREST)
            im.paste(cache[m],((x-x0)*16*sc,(y-y0)*16*sc))
            if ids:
                d.text(((x-x0)*16*sc+1,(y-y0)*16*sc+1),f"{m:03X}",fill=(255,255,0))
                if (raw>>10)&3: d.text(((x-x0)*16*sc+1,(y-y0)*16*sc+11),"#",fill=(255,60,60))
    return im
if __name__=="__main__":
    lid=sys.argv[1]; L=kit.vanilla_layouts()[lid]
    a=sys.argv[2:]
    x0,y0,x1,y1=(map(int,a[:4]) if len(a)>=4 else (0,0,L.W,L.H)); sc=int(a[4]) if len(a)>4 else 2
    im=render_blocks(L.pair,L.W,L.H,lambda x,y:L.raw(x,y),x0,y0,x1,y1,sc,ids=sc>=3)
    out=SCR+f"lay_{lid.replace(':','_')}_{x0}_{y0}.png"; im.save(out); print(out,L.pair,L.W,L.H)
