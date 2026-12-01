"""srender.py MAP [scale] [--grid] -> scratchpad/deoxys/<MAP>_space.png : render with the space recolour on General pals 4/6
(used for previews of vanilla maps; the real SpaceAsteroid uses gTileset_GeneralSpace whose palettes are on disk)."""
import sys; sys.path.insert(0,'lint/crown_v2'); sys.path.insert(0,'.')
import kit, render_maps as R, spacepal
from PIL import Image, ImageDraw
SCR='/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/deoxys/'
orig=R.load_tileset
def lt(g,p):
    t,m,pals,a=orig(g,p)
    if g=='gTileset_General':
        pals=dict(pals)
        for i in (4,6): pals[i]=spacepal.recolour(pals[i],i)
    return t,m,pals,a
R.load_tileset=lt
name=sys.argv[1]; sc=int(sys.argv[2]) if len(sys.argv)>2 else 2
L={l["id"]:l for l in kit.layouts_json()["layouts"] if l}
im=R.render(name,L); im=im.resize((im.width*sc,im.height*sc),Image.NEAREST)
if '--grid' in sys.argv:
    d=ImageDraw.Draw(im); c=16*sc
    for x in range(0,im.width,c): d.line([(x,0),(x,im.height)],fill=(90,90,90))
    for y in range(0,im.height,c): d.line([(0,y),(im.width,y)],fill=(90,90,90))
    for y in range(0,im.height//c,5):
        for x in range(0,im.width//c,5): d.text((x*c+2,y*c+1),f"{x},{y}",fill=(255,255,0))
out=SCR+name+'_space.png'; im.save(out); print(out)
