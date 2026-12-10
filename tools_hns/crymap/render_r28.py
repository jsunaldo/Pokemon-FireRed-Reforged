import crylib as C, sys
from PIL import Image, ImageDraw
SP="/private/tmp/claude-501/-Users-jsun-Library-CloudStorage-Dropbox-Claude/8057a47b-98a9-4ded-a7e7-bc7717d74870/scratchpad/crymap/"
im=Image.fromarray(C.our_render('Route28')); im.save(SP+'route28_new_full.png')
z=Image.fromarray(C.our_render('Route28')).resize((im.width*2,im.height*2),Image.NEAREST); d=ImageDraw.Draw(z)
for x in range(0,im.width//16+1): d.line([(x*32,0),(x*32,z.height)],fill=(255,255,255,90) if x%5 else (255,0,0),width=1); 
for y in range(0,im.height//16+1): d.line([(0,y*32),(z.width,y*32)],fill=(255,255,255) if y%5 else (255,0,0),width=1)
for x in range(0,im.width//16,5): d.text((x*32+2,2),str(x),fill=(255,255,0))
for y in range(0,im.height//16,5): d.text((2,y*32+2),str(y),fill=(255,255,0))
z.save(SP+'route28_v2_full_2x.png')
