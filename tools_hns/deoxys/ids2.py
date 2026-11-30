"""ids2.py OUT hexids... -> contact sheet of given ids with behaviour and vanilla collisions"""
import sys
src=open('sheet.py').read().replace('main()\n','')
exec(src)
pair=("gTileset_General","gTileset_SeviiIslands67")
C=kit.corpus(*pair)
ids=[int(a,16) for a in sys.argv[2:]]
cols=16; sc=3; cell=16*sc+14
rows=(len(ids)+cols-1)//cols
sh=Image.new("RGB",(cols*(16*sc+4),rows*cell),(60,60,70)); d=ImageDraw.Draw(sh)
for n,m in enumerate(ids):
    x,y=(n%cols)*(16*sc+4),(n//cols)*cell
    sh.paste(metatile_img(pair,m).resize((16*sc,16*sc),Image.NEAREST),(x,y+12))
    d.text((x,y),f"{m:03X}",fill=(255,255,0)); d.text((x+22,y),f"c{''.join(map(str,sorted(C.colls[m])))}b{kit.behavior(pair,m):X}",fill=(255,140,140))
sh.save(SCR+sys.argv[1]); print(SCR+sys.argv[1])
