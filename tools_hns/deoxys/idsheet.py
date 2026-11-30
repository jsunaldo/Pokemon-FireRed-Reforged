"""idsheet.py OUT LAYOUT_ID... -> sheet of all ids used in those vanilla layouts (General + Sevii67 pair), with use count."""
import sys
src=open('sheet.py').read().replace('main()\n','')
exec(src)
from collections import Counter
pair=("gTileset_General","gTileset_SeviiIslands67")
V=kit.vanilla_layouts()
cnt=Counter(); col={}
for lid in sys.argv[2:]:
    for r in V[lid].blocks:
        cnt[r&0x3FF]+=1; col.setdefault(r&0x3FF,set()).add((r>>10)&3)
ids=sorted(cnt)
cols=20; sc=3; cell=16*sc+14
rows=(len(ids)+cols-1)//cols
sh=Image.new("RGB",(cols*(16*sc+4),rows*cell),(60,60,70)); d=ImageDraw.Draw(sh)
for n,m in enumerate(ids):
    x,y=(n%cols)*(16*sc+4),(n//cols)*cell
    sh.paste(metatile_img(pair,m).resize((16*sc,16*sc),Image.NEAREST),(x,y+12))
    d.text((x,y),f"{m:03X}",fill=(255,255,0)); d.text((x+24,y),f"c{''.join(map(str,sorted(col[m])))}",fill=(255,120,120))
sh.save(SCR+sys.argv[1]); print(SCR+sys.argv[1], len(ids))
